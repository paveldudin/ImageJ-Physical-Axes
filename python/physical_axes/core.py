"""Plane coordinate calibration for ordered image corners, Python 3.6+."""
import math

def solve(a, b):
    n = len(b)
    a = [list(map(float, row)) + [float(b[i])] for i, row in enumerate(a)]
    for i in range(n):
        pivot = max(range(i, n), key=lambda k: abs(a[k][i]))
        if abs(a[pivot][i]) < 1e-11:
            raise ValueError('Degenerate corner geometry')
        a[i], a[pivot] = a[pivot], a[i]
        v = a[i][i]
        for j in range(i, n + 1):
            a[i][j] /= v
        for k in range(n):
            if k != i:
                fac = a[k][i]
                for j in range(i, n + 1):
                    a[k][j] -= fac * a[i][j]
    return [row[n] for row in a]

def homography(src, dst):
    if len(src) != 4 or len(dst) != 4:
        raise ValueError('Four correspondences required')
    a, b = [], []
    for (x, y), (u, v) in zip(src, dst):
        a.extend([[x, y, 1, 0, 0, 0, -u*x, -u*y],
                  [0, 0, 0, x, y, 1, -v*x, -v*y]])
        b.extend([u, v])
    return solve(a, b) + [1.0]

def transform(h, x, y):
    d = h[6]*x + h[7]*y + h[8]
    if abs(d) < 1e-12:
        raise ValueError('Point mapped to infinity')
    return ((h[0]*x + h[1]*y + h[2])/d,
            (h[3]*x + h[4]*y + h[5])/d)

def rectangle_calibration(corners, width, height, centre_st, centre_sz,
                          st_offset=0.0, sz_offset=0.0, plate_sz_offset=0.0,
                          st_positive_right=True, sz_positive_up=True):
    """Image->physical and physical->image. Corner order UL, UR, LR, LL.
    Pixel X rightwards, Y downwards. Directions refer to these image directions."""
    if width <= 0 or height <= 0:
        raise ValueError('Plate dimensions must be positive')
    sx = 1 if st_positive_right else -1
    sy = 1 if sz_positive_up else -1
    cx, cy = centre_st + st_offset, centre_sz + sz_offset + plate_sz_offset
    hw, hh = width/2.0, height/2.0
    dst = [(cx-sx*hw, cy+sy*hh), (cx+sx*hw, cy+sy*hh),
           (cx+sx*hw, cy-sy*hh), (cx-sx*hw, cy-sy*hh)]
    return homography(corners, dst), homography(dst, corners)

def max_roundtrip_error(forward, inverse, points):
    error = 0.0
    for x, y in points:
        u, v = transform(forward, x, y)
        xx, yy = transform(inverse, u, v)
        error = max(error, math.hypot(x-xx, y-yy))
    return error

def refine_edges(image, corners, search=8):
    """Strongest-gradient local-edge refinement; requires numpy and Pillow."""
    import numpy as np
    arr = np.asarray(image.convert('L'), dtype=np.float64)
    hh, ww = arr.shape
    lines = []
    for i in range(4):
        p = np.array(corners[i], dtype=float)
        q = np.array(corners[(i+1)%4], dtype=float)
        d = q-p
        ln = np.linalg.norm(d)
        if ln < 15:
            raise ValueError('Edge too short')
        tang = d/ln
        normal = np.array([-tang[1], tang[0]])
        pts = []
        for t in np.linspace(.1, .9, max(12, int(ln/5))):
            centre = p+t*d
            samples = []
            for k in range(-search-1, search+2):
                x,y = np.rint(centre+k*normal).astype(int)
                if 0 <= x < ww and 0 <= y < hh:
                    samples.append((k, arr[y,x]))
            if len(samples) < 2*search:
                continue
            diffs = [(abs(samples[j+1][1]-samples[j][1]),
                      (samples[j][0]+samples[j+1][0])/2)
                     for j in range(len(samples)-1)
                     if abs(samples[j+1][0]-samples[j][0]) == 1]
            if diffs:
                pts.append(centre+max(diffs)[1]*normal)
        if len(pts) < 8:
            raise ValueError('Insufficient edge evidence')
        pts = np.array(pts)
        midpoint = np.median(pts,axis=0)
        _,_,vt = np.linalg.svd(pts-midpoint, full_matrices=False)
        direction = vt[0]
        residual = np.abs(np.cross(direction, pts-midpoint))
        pts = pts[residual <= max(2.0, 2.5*np.median(residual))]
        if len(pts) < 6:
            raise ValueError('Inconsistent edge')
        midpoint = pts.mean(axis=0)
        _,_,vt = np.linalg.svd(pts-midpoint, full_matrices=False)
        direction = vt[0]
        normal = np.array([-direction[1],direction[0]])
        lines.append((normal, float(np.dot(normal,midpoint))))
    vertices = []
    for i in range(4):
        a,b = lines[i-1], lines[i]
        matrix = np.array([a[0], b[0]])
        if abs(np.linalg.det(matrix)) < .03:
            raise ValueError('Adjacent edges nearly parallel')
        vertices.append(tuple(np.linalg.solve(matrix,[a[1],b[1]])))
    return vertices
