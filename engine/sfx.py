"""Original synthesized sound effects (numpy)."""
import numpy as np
sr = 44100
def _env(n, a=0.01, d=3.0): t = np.arange(n) / sr; return np.minimum(1, t / a) * np.exp(-t * d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def whoosh(dur=0.9, seed=0, up=True):
    n = int(dur * sr); rs = np.random.RandomState(seed); x = rs.randn(n); t = np.arange(n) / sr
    sweep = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    y = lp(x, 40) * 3 * sweep + lp(x, 6) * 0.35 * sweep; return y * 0.5
def boom(dur=1.6, seed=1):
    n = int(dur * sr); t = np.arange(n) / sr; rs = np.random.RandomState(seed)
    y = np.sin(2 * np.pi * (28 + 90 * np.exp(-t * 6)) * t) * np.exp(-t * 2.4) + lp(rs.randn(n), 30) * 2.2 * np.exp(-t * 4) + rs.randn(n) * 0.35 * np.exp(-t * 22)
    return y * 0.9
def riser(dur=2.0, seed=2):
    n = int(dur * sr); t = np.arange(n) / sr; rs = np.random.RandomState(seed); p = t / dur
    y = np.sin(2 * np.pi * np.cumsum(200 + 1400 * p ** 2) / sr) * 0.35 * p + lp(rs.randn(n), 8) * 1.4 * p ** 2
    return y * np.minimum(1, (dur - t) / 0.05) * 0.55
def shimmer(dur=1.4, seed=3):
    n = int(dur * sr); t = np.arange(n) / sr; rs = np.random.RandomState(seed); y = np.zeros(n)
    for f in (1320, 1760, 2093, 2637, 3136):
        d = rs.uniform(0, 0.25); m = t > d; y += np.sin(2 * np.pi * f * t) * _env(n, 0.005, 3.0) * 0.12 * m
    return y
def rumble(dur=3.0, seed=4):
    n = int(dur * sr); rs = np.random.RandomState(seed); t = np.arange(n) / sr; y = lp(rs.randn(n), 120) * 6 * np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.8)
    return y * 0.6
def heartbeat(seed=5):
    n = int(0.9 * sr); t = np.arange(n) / sr; y = np.zeros(n)
    for s0, a in ((0.0, 1.0), (0.22, 0.7)):
        m = t >= s0; tt = np.clip(t - s0, 0, None); y += np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 14) * a * m
    return y * 0.8
def clap(seed=6):
    n = int(0.25 * sr); rs = np.random.RandomState(seed); return lp(rs.randn(n), 3) * np.exp(-np.arange(n) / sr * 40) * 0.9
def crack(seed=7):
    n = int(0.5 * sr); rs = np.random.RandomState(seed); t = np.arange(n) / sr; return rs.randn(n) * np.exp(-t * 30) * 0.7 + lp(rs.randn(n), 12) * np.exp(-t * 9) * 0.9
def place(buf, snd, t0, gain=1.0):
    i = int(t0 * sr)
    if i < 0: snd = snd[-i:]; i = 0
    j = min(len(buf), i + len(snd))
    if i < len(buf) and j > i: buf[i:j] += snd[:j - i] * gain
