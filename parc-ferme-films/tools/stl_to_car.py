"""Convert the downloaded F1 STL into a painted, Three.js-ready data file.

python tools/stl_to_car.py <in.stl> <out.js>

STL axes: +Y = front, -Z = up, X = width.  Three axes: +X = front, +Y = up, Z = width.
Faces are classified into material groups by geometry (no UVs in an STL):
  0 paint (gloss black)  1 silver  2 teal  3 carbon (matte)  4 rubber  5 rim metal  6 gold ring
Output: window.__PFF_CAR = { scale, groups:[{mat, count, pos(b64 uint16), nrm(b64 int8)}], bbox }
"""
import sys, json, base64
import numpy as np
import trimesh

SRC, OUT = sys.argv[1], sys.argv[2]
S = 4.83            # 1.16 STL units -> ~5.6 m car
YC = 0.02           # centre of wheelbase in STL Y

m = trimesh.load(SRC)
m.merge_vertices()
Vs = np.asarray(m.vertices, dtype=np.float64)
# to Three coords (right-handed): x = Ys, y = -Zs, z = -Xs
V = np.c_[(Vs[:, 1] - YC) * S, -Vs[:, 2] * S, -Vs[:, 0] * S]
V[:, 1] -= V[:, 1].min()
F = np.asarray(m.faces)
FN = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
area = np.linalg.norm(FN, axis=1) + 1e-12
FN = FN / area[:, None]
C = V[F].mean(1)

# ---- wheels: find each wheel's centre, radius, and x/z span from outboard vertices
wheels = []
for xs in (1, -1):              # front (+x), rear (-x)
    for zs in (1, -1):
        sel = (np.sign(V[:, 0]) == xs) & (np.abs(V[:, 0]) > 0.9) & (np.abs(V[:, 0]) < 2.4) \
              & (np.sign(V[:, 2]) == zs) & (np.abs(V[:, 2]) > 0.78) & (V[:, 1] < 0.85)
        q = V[sel]
        cx = (q[:, 0].min() + q[:, 0].max()) / 2
        R = q[:, 1].max() / 2
        cy = R
        r = np.hypot(q[:, 0] - cx, q[:, 1] - cy)
        tread = q[r > 0.9 * R]
        zin, zout = np.abs(tread[:, 2]).min(), np.abs(tread[:, 2]).max()
        wheels.append(dict(cx=cx, cy=cy, R=R, zin=zin, zout=zout, zs=zs))
        print(f"wheel x{xs:+d} z{zs:+d}: cx={cx:.3f} R={R:.3f} z {zin:.3f}..{zout:.3f}")

mat = np.zeros(len(F), dtype=np.int8)
for w in wheels:
    az = np.abs(C[:, 2])
    inslab = (np.sign(C[:, 2]) == w["zs"]) & (az > w["zin"] - 0.03) & (az < w["zout"] + 0.01)
    r = np.hypot(C[:, 0] - w["cx"], C[:, 1] - w["cy"])
    inwheel = inslab & (r < w["R"] * 1.04)
    mat[inwheel & (r >= 0.66 * w["R"])] = 4
    mat[inwheel & (r < 0.66 * w["R"])] = 5
    # (gold sidewall ring is drawn as a smooth torus in Three.js, not painted here)

body = mat == 0
x, y, z = C[:, 0], C[:, 1], C[:, 2]
nx, ny, nz = FN[:, 0], FN[:, 1], FN[:, 2]
# carbon: floor, underside, wing elements, suspension arms
carbon = body & ((y < 0.14) | (ny < -0.55))
carbon |= body & (x > 2.15) & (y < 0.45)                          # front wing
carbon |= body & (x < -1.85) & (y > 0.45)                         # rear wing
carbon |= body & (np.abs(z) > 0.62) & (y < 0.75) & (np.abs(x) > 1.0)  # suspension/brake ducts
mat[carbon] = 3
body = mat == 0
# silver: nose and front chassis top
silver = body & (x > 0.75) & (np.abs(z) < 0.32) & (ny > -0.2)
mat[silver] = 1
# teal accents: wing endplates (outer faces) + engine-cover spine + sidepod top lip
teal = ((mat == 3) & (x > 2.15) & (np.abs(z) > 0.78) & (np.abs(nz) > 0.7))
teal |= ((mat == 3) & (x < -2.05) & (y > 0.6) & (np.abs(z) > 0.42) & (np.abs(z) < 0.62))   # whole rear-wing endplates
mat[teal] = 2
print("material counts", np.bincount(mat, minlength=7))

# ---- crease-aware normals (40 deg)
cos_t = np.cos(np.radians(40))
nv = len(V)
vf = [[] for _ in range(nv)]
for fi, f in enumerate(F):
    for v in f:
        vf[v].append(fi)
vf = [np.array(l) for l in vf]
CN = np.zeros((len(F), 3, 3))
wn = FN * area[:, None]
for fi, f in enumerate(F):
    n0 = FN[fi]
    for k, v in enumerate(f):
        adj = vf[v]
        ok = adj[(FN[adj] @ n0) > cos_t]
        s = wn[ok].sum(0)
        CN[fi, k] = s / (np.linalg.norm(s) + 1e-12)

lo, hi = V.min(0), V.max(0)
groups = []
for mid in range(7):
    idx = np.where(mat == mid)[0]
    if not len(idx):
        continue
    P = V[F[idx]].reshape(-1, 3)
    q = np.round((P - lo) / (hi - lo) * 65535).astype(np.uint16)
    n = np.round(CN[idx].reshape(-1, 3) * 127).astype(np.int8)
    groups.append(dict(mat=mid, count=len(P),
                       pos=base64.b64encode(q.tobytes()).decode(),
                       nrm=base64.b64encode(n.tobytes()).decode()))
data = dict(lo=lo.round(5).tolist(), hi=hi.round(5).tolist(), groups=groups,
            wheels=[{k: round(float(v), 4) for k, v in w.items()} for w in wheels])
with open(OUT, "w") as fh:
    fh.write("window.__PFF_CAR=" + json.dumps(data, separators=(",", ":")) + ";\n")
print("bbox", lo.round(3), hi.round(3), "->", OUT)
