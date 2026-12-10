import numpy as np
fn = "well.hess.v006.xyz"    # whatever orca_pltvib wrote
TARGET = 0.08                # desired RMS displacement in Å (my guess, adjustable)

L = open(fn).read().splitlines()
n = int(L[0]); step = n + 2
fr = [L[k*step+2 : k*step+2+n] for k in range(len(L)//step)]
sym = [l.split()[0] for l in fr[0]]
X = [np.array([[float(x) for x in l.split()[1:4]] for l in f]) for f in fr]
ref = X[0]                   # first frame = undisplaced geometry
D = [x - ref for x in X]
rms = [np.sqrt((d**2).sum(1).mean()) for d in D]
a = int(np.argmax(rms))
b = int(np.argmin([(d*D[a]).sum() for d in D]))   # most opposite direction

for tag, k in (("A", a), ("B", b)):
    new = ref + D[k] * (TARGET / rms[k])
    with open(f"displaced_{tag}.xyz", "w") as f:
        f.write(f"{n}\ndisplaced along mode 6, frame {k+1}\n")
        for s, r in zip(sym, new):
            f.write(f"{s:2s} {r[0]:.10f} {r[1]:.10f} {r[2]:.10f}\n")
    print(tag, "frame", k+1, "original RMS", round(rms[k], 3))
