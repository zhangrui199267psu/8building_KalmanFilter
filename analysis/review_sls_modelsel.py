"""Review check: repeat the Stage-3 model-class selection with SLS dampers instead of the equivalent
Kelvin law (first-story law from the amplitude-matched pre-earthquake record, upper-story law from the
eighth-story damper of the same record). The 1F efficiency eta scales the number of 1F devices.
    DIR=EW|NS python review_sls_modelsel.py -> results/review_sls_modelsel[_NS].json"""
import json, os, sys, time
import numpy as np
from multiprocessing import Pool
from bldg.io import load_event, MASS
from bldg import damperlaw as DL
from bldg.batch import NonlinearModel, frame_damping
from bldg.modelsel import Problem, run_class, CLASSES, FSd, prep

DIR = os.environ.get("DIR", "EW"); SUF = "" if DIR == "EW" else "_NS"
R = json.load(open("results/results.json"))
if DIR == "EW":
    K_REF = np.array(R["ident"]["2011-03-09"]["k_story"])
else:
    K_REF = np.array(json.load(open("results/item9_ns.json"))["k_ref"])
REF1F = {"2010-06-13": "2010-06-13", "2011-03-09": "2011-03-09", "2011-03-24": "2010-06-13", "2011-04-07": "2011-03-09"}
X8 = {**DL.X0, "c": 1.5e5, "kb": 2e6, "ke": 3e5}
SL = slice(int(10 * 200), int(60 * 200))


class SLSProblem(Problem):
    def __init__(self, ev, k_ref, s1, s7, nd=4):
        super().__init__(ev, k_ref, 0.0, 0.0, 0.0, 0.0)
        self.c = np.r_[s1["c"], [s7["c"]] * 6]; self.kb = np.r_[s1["kb"], [s7["kb"]] * 6]
        self.ke = np.r_[s1["ke"], [s7["ke"]] * 6]; self.nd = nd
        self.idx = [{"acc": None, "drift": None}]

    def simulate(self, eta, sL, sU, z):
        B = len(eta)
        k = np.tile(self.k_ref, (B, 1)); k[:, :2] *= sL[:, None]; k[:, 2:] *= sU[:, None]
        cf = frame_damping(MASS, k, z)
        nd = np.full((B, 7), float(self.nd)); nd[:, 0] *= eta
        m = NonlinearModel(MASS, k + nd * self.ke, cf, np.tile(self.c, (B, 1)), np.tile(self.kb, (B, 1)),
                           np.ones((B, 7)), np.zeros((B, 7)), nd, np.full((B, 7), 1e3), np.full((B, 7), 1e12))
        o = m.run(self.ag, 1 / FSd, sub=2, record_every=1)["rec"]
        out = np.stack([o[kind][:, :, j].T for kind, j in self.rows], 1)     # (B, n_ch, N)
        n = len(self.ag)
        if out.shape[2] < n:
            out = np.concatenate([out, np.zeros((B, out.shape[1], n - out.shape[2]))], 2)
        return out


def sls_law(u, f, x0=None):
    return DL.fit("SLS", [(u[SL], f[SL])], x0)["params"]


def one(name):
    t0 = time.time()
    e = load_event(name, direction=DIR); er = load_event(REF1F[name], direction=DIR)
    P = SLSProblem(e, K_REF, sls_law(er.u1, er.f1), sls_law(e.u7, e.f7, X8))
    pilot = run_class(P, "C4 eta, sk", n=200, seed=1); pp = pilot["post"]
    P.calibrate_neff(pp["eta"]["mean"], pp["sk"]["mean"], pp["sk"]["mean"], pp["z"]["mean"])
    out = {"event": name, "classes": {}}
    for cls in CLASSES:
        r = run_class(P, cls, n=300, seed=2); r.pop("samples", None); out["classes"][cls] = r
    out["time_s"] = time.time() - t0
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "time":
        e = load_event("2011-03-24", direction=DIR); er = load_event("2010-06-13", direction=DIR)
        P = SLSProblem(e, K_REF, sls_law(er.u1, er.f1), sls_law(e.u7, e.f7, X8))
        t = time.time(); Y = P.simulate(np.ones(300), np.ones(300), np.ones(300), np.full(300, 0.02)); print("300 sims", time.time() - t, Y.shape, P.y.shape)
        sys.exit()
    ev = ["2010-06-13", "2011-03-09", "2011-03-24", "2011-04-07"]
    with Pool(4) as pool:
        res = pool.map(one, ev)
    json.dump({r["event"]: r for r in res}, open(f"results/review_sls_modelsel{SUF}.json", "w"), indent=1)
    for r in res:
        lz = {c: v["logZ"] for c, v in r["classes"].items()}; b = max(lz, key=lz.get)
        print(r["event"], "best", b, {c.split()[0]: round(v - lz[b], 1) for c, v in lz.items()},
              {k: round(x["mean"], 3) for k, x in r["classes"]["C5 eta, sL, sU"]["post"].items()}, "%.0f s" % r["time_s"])
