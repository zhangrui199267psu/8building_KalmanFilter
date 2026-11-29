"""Non-parametric modal analysis: transfer functions and peak picking."""
import numpy as np
from scipy import signal


def transfer(x, y, fs, nperseg=4096):
    f, Pxy = signal.csd(x, y, fs=fs, nperseg=nperseg)
    _, Pxx = signal.welch(x, fs=fs, nperseg=nperseg)
    _, Cxy = signal.coherence(x, y, fs=fs, nperseg=nperseg)
    return f, Pxy / Pxx, Cxy


def peak(f, H, band=(0.4, 2.0)):
    """Fundamental frequency and half-power damping estimate of |H| in band."""
    s = (f >= band[0]) & (f <= band[1])
    fs, A = f[s], np.abs(H[s])
    i = int(np.argmax(A))
    # parabolic interpolation
    if 0 < i < len(A) - 1:
        y0, y1, y2 = np.log(A[i - 1:i + 2])
        d = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
        fp = fs[i] + d * (fs[1] - fs[0])
    else:
        fp = fs[i]
    hp = A[i] / np.sqrt(2)
    lo = i
    while lo > 0 and A[lo] > hp:
        lo -= 1
    hi = i
    while hi < len(A) - 1 and A[hi] > hp:
        hi += 1
    zeta = (fs[hi] - fs[lo]) / (2 * fp)
    return fp, zeta, A[i]
