"""Data access for the 8-story oil-damper building (Tohoku Institute of Technology, Sendai).

All raw files are read directly from the zip archives committed at the repository root,
so the analysis is reproducible from a clean checkout.

Channel map of the building monitoring system (16 ch, 200 Hz, from the original MATLAB code
B10_CdKd17.m and verified against the recorded amplitudes):
  CH1/CH2   1F  acc NS/EW  [gal]  -> base input (DOF 0)
  CH3/CH4   4F  acc NS/EW  [gal]  -> DOF 2
  CH5/CH6   8F  acc NS/EW  [gal]  -> DOF 6
  CH7/CH8   1F  acc NS/EW  [gal]  (redundant base sensor)
  CH9/CH10  1F  damper force NS/EW [kN]      (damper spanning 1F->3F, DOF 1)
  CH11/CH12 8F  damper force NS/EW [kN]      (damper spanning 8F->RF, DOF 7)
  CH13/CH14 1F  damper displacement NS/EW [mm]  (sign opposite to story drift; flipped on load)
  CH15/CH16 8F  damper displacement NS/EW [mm]
DOF numbering of the 7-DOF model: DOF1 = 3F floor (1F and 2F form one 8-m atrium story),
DOF2 = 4F, ..., DOF6 = 8F, DOF7 = RF.
"""
from __future__ import annotations
import io, zipfile
from dataclasses import dataclass, field
from pathlib import Path
import numpy as np
from scipy import signal

ROOT = Path(__file__).resolve().parents[2]
ZIP_BLDG = ROOT / "Data_Building10.zip"
ZIP_REC = ROOT / "records.zip"
ZIP_ADD = ROOT / "Data_Building10_add.zip"   # 2003-05-26 full record and 2014-2017 post-retrofit records
FS = 200.0
DT = 1.0 / FS

# floor masses [kg] from mass.xlsx (slab + vertical members + stairs), DOF1..DOF7
MASS = np.array([233470.0, 173638.0, 168178.0, 166590.0, 166590.0, 164979.0, 158131.0])

EVENTS = {  # file, date label, magnitude/notes
    "2003-05-26": ("030526.csv", "pre"),
    "2005-08-16": ("050816.csv", "pre"),       # 2005-08-16 Miyagi-oki (MJ 7.2); 050816-01.csv is a small aftershock of 08-17
    "2010-06-13": ("100613-E02.csv", "pre"),
    "2011-03-09": ("110309.csv", "pre"),
    "2011-03-24": ("110324.csv", "post"),
    "2011-04-07": ("110407.csv", "post"),
    "2012-12-07": ("121207.csv", "post"),      # no first-story devices (dampers removed, bearings installed Feb 2013)
    "2015-05-13": ("2015-05-13.csv", "post"),
}


def _read_member(zpath: Path, suffix: str) -> str:
    with zipfile.ZipFile(zpath) as z:
        name = [n for n in z.namelist() if n.endswith(suffix) and "__MACOSX" not in n][0]
        return z.read(name).decode("shift-jis", errors="ignore")


def read_csv_event(fname: str) -> np.ndarray:
    """Return raw (N,16) array in recorded units (gal, kN, mm)."""
    zp = ZIP_ADD if fname.split("/")[-1] in ADD_FILES else ZIP_BLDG
    raw = _read_member(zp, "/" + fname).replace('"', "").splitlines()
    hdr = [k for k, l in enumerate(raw) if "CH1" in l or l.startswith("1,2,3") or l.startswith(" s,1,2,3")][0]
    out = []
    for l in raw[hdr + 1:]:
        p = [v for v in l.split(",") if v.strip() != ""]
        if len(p) >= 16 and p[0].lstrip()[:1] in "-0123456789":
            out.append([float(v) for v in p[-16:]])
    out = np.asarray(out)
    if fname == "050816.csv":   # isolated glitches (<30 ms) on both 8F accelerometers at 46.5, 49.26 and 50.6 s
        out = despike(out, cols=(4, 5))
    if fname == "130804.csv":   # single-sample glitch at 33.34 s on the 1F accelerometers
        out = despike(out, cols=(0, 1, 6, 7), thr=30.0)
    return out


def despike(a, cols, thr=60.0, k=9, pad=2):
    """Replace samples deviating from a running median by more than thr (recorded units) by linear interpolation."""
    a = a.copy()
    for c in cols:
        x = a[:, c]; r = x - signal.medfilt(x, k)
        bad = np.abs(r) > thr
        bad = np.convolve(bad, np.ones(2 * pad + 1), "same") > 0
        i = np.arange(len(x)); a[bad, c] = np.interp(i[bad], i[~bad], x[~bad])
    return a


# long-term records. 2011-07: 16-ch system, 100 Hz, 1F damper channels flat, 8F damper channels working.
# post-repair records (2014-2017): accelerations only, damper channels not functional
# 2014-2015: same 16-ch system, decimated to 100 Hz, floors 1F/4F/8F (CH1-6)
# 2016-2017: new 12-ch system (1F/3F/6F/8F x NS/EW/UD, 100 Hz, ASCII per channel)
LONGTERM = {
    "2011-07-25": "110725.csv", "2011-07-31": "110731.csv",
    "2012-12-07": "121207.csv", "2013-08-04": "130804.csv",
    "2014-02-06": "140206.csv", "2014-02-08a": "140208a.csv", "2014-02-08b": "140208b.csv",
    "2014-06-09": "140609.csv", "2014-06-15": "140615.csv", "2014-06-16": "140616.csv",
    "2014-11-20": "141120.csv", "2015-05-13": "2015-05-13.csv",
    "2016-11-12": "161112/", "2016-11-22": "161122/", "2016-12-28": "161228/",
    "2016-12-31": "161231/", "2017-02-28": "170228/",
}
ADD_FILES = {"030526.csv", "050816.csv"} | {v for v in LONGTERM.values() if v.endswith(".csv") and v != "2015-05-13.csv"}


def load_accel(name: str) -> tuple[dict, float]:
    """Floor absolute accelerations of a long-term record: {floor: {"NS": a, "EW": a}} [m/s2], fs [Hz]."""
    f = LONGTERM[name]
    out = {}
    if f.endswith(".csv"):
        raw = read_csv_event(f)
        fs = 100.0 if len(raw) < 40000 else FS
        raw = raw - raw[: int(5 * fs)].mean(0)
        for fl, (ins, iew) in {"1F": (0, 1), "4F": (2, 3), "8F": (4, 5)}.items():
            out[fl] = {"NS": raw[:, ins] / 100, "EW": raw[:, iew] / 100}
        return out, fs
    with zipfile.ZipFile(ZIP_ADD) as z:
        names = sorted(n for n in z.namelist() if f"/{f}ch" in n and n.endswith(".asc"))
        for n in names:
            L = z.read(n).decode("ascii", errors="ignore").splitlines()
            hdr = {l[:20].strip(): l[20:].strip() for l in L[:8]}
            fs = float(hdr["Sampling Freq(Hz)"])
            fl, comp = hdr["Channel Name"].split("_")
            x = np.array([float(v) for v in L[8:] if v.strip()])
            x -= x[: int(5 * fs)].mean()
            out.setdefault(fl, {})[comp] = x / 100
    return out, fs


def read_mainshock(component: str = "EW") -> tuple[np.ndarray, float]:
    """1F acceleration of the building during the 2011-03-11 mainshock [m/s^2], dt=0.01 s."""
    txt = _read_member(ZIP_REC, f"110311-1F{component}.txt")
    a = np.array([float(v) for v in txt.split()]) / 100.0
    a -= a[:500].mean()
    return a, 0.01


def bandpass(x, lo=0.1, hi=20.0, fs=FS, order=4):
    sos = signal.butter(order, [lo, hi], btype="band", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x, axis=-1)


@dataclass
class Event:
    name: str
    status: str
    t: np.ndarray
    a0: np.ndarray       # base (1F EW) absolute acceleration [m/s2]
    a4: np.ndarray       # 4F EW absolute acceleration [m/s2]
    a8: np.ndarray       # 8F EW absolute acceleration [m/s2]
    u1: np.ndarray       # 1F damper deformation [m]
    f1: np.ndarray       # 1F damper force [N]
    u7: np.ndarray       # 8F damper deformation [m]
    f7: np.ndarray       # 8F damper force [N]
    offsets: dict = field(default_factory=dict)  # static (pre-event) channel offsets
    peaks: dict = field(default_factory=dict)


DECIMATED = {"2015-05-13", "2012-12-07"}  # file header: decimation ON, 30001 samples over 300 s -> dt = 0.01 s


# channel indices (0-based) and signs per direction: (a0, a4, a8, F1, F7, u1, u7) and signs of (u1, F1, u7, F7)
CH = {"EW": ((1, 3, 5, 9, 11, 13, 15), (-1, 1, 1, 1)),
      "NS": ((0, 2, 4, 8, 10, 12, 14), (1, 1, -1, 1))}   # verified against double-integrated floor motion


def load_event(name: str, t0: float = 10.0, t1: float = 80.0, lo=0.1, hi=20.0, direction="EW") -> Event:
    fname, status = EVENTS[name]
    raw = read_csv_event(fname)
    if name in DECIMATED:  # resample to 200 Hz so that all events share one time base
        raw = signal.resample_poly(raw, 2, 1, axis=0)
    pre = raw[: int(5 * FS)].mean(0)
    i0, i1 = int(t0 * FS), min(int(t1 * FS), len(raw))
    seg = raw[i0:i1] - pre
    bp = lambda x: bandpass(x, lo, hi)
    (ia0, ia4, ia8, if1, if7, iu1, iu7), (su1, sf1, su7, sf7) = CH[direction]
    ev = Event(
        name=name, status=status, t=np.arange(i1 - i0) * DT,
        a0=bp(seg[:, ia0] / 100), a4=bp(seg[:, ia4] / 100), a8=bp(seg[:, ia8] / 100),
        u1=bp(su1 * seg[:, iu1] / 1000), f1=bp(sf1 * seg[:, if1] * 1000),  # EW CH14 positive = negative drift (corr=-0.99)
        u7=bp(su7 * seg[:, iu7] / 1000), f7=bp(sf7 * seg[:, if7] * 1000),
        offsets={"F1_kN": pre[if1], "u1_mm": pre[iu1], "F7_kN": pre[if7], "u7_mm": pre[iu7]},
    )
    ev.peaks = {"a0_gal": 100 * np.abs(ev.a0).max(), "a4_gal": 100 * np.abs(ev.a4).max(),
                "a8_gal": 100 * np.abs(ev.a8).max(), "u1_mm": 1000 * np.abs(ev.u1).max(),
                "F1_kN": np.abs(ev.f1).max() / 1000, "u7_mm": 1000 * np.abs(ev.u7).max(),
                "F7_kN": np.abs(ev.f7).max() / 1000}
    return ev


def velocity(u, fs=FS, hi=10.0):
    """Velocity from displacement by central differences followed by a zero-phase low-pass."""
    v = np.gradient(u, 1.0 / fs)
    sos = signal.butter(4, hi, btype="low", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, v)
