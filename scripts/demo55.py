# Demonstrations for article 4.07 (experimental electronic music). Runs in well under a minute plus OpenAlex requests.
# 1. An original 48-second generative piece made only from code (numpy): Euclidean rhythms whose density and rotation are
#    automated, a Markov melody whose transition matrix drifts from stepwise to leaping, FM percussion and a granular layer.
#    Written to issues/4/articles/07/images/piece.wav (and piece.mp3 if lame is present). Statistics go to demo55_out.json.
# 2. Publication counts were planned but every source refused or failed on the day (see the end of this file).
import os, sys, json, math, time, wave, shutil, subprocess, urllib.request, urllib.parse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
IMG = f'{ROOT}/issues/4/articles/07/images'; os.makedirs(IMG, exist_ok=True)
OUT = {}
rng = np.random.default_rng(55)
SR = 22050; BPM = 100; STEP = 60 / BPM / 4  # sixteenth notes
BARS = 20; N = BARS * 16; LEN = int(SR * (N * STEP + 2.0))
mix = np.zeros(LEN)

def euclid(k, n=16, rot=0):
    # Bjorklund-equivalent: onset at step i when floor(i*k/n) changes (Toussaint's Euclidean rhythms)
    pat = [1 if (i * k) % n < k else 0 for i in range(n)]
    return pat[-rot % n:] + pat[:-rot % n] if rot else pat

def env(n, a=0.002, d=0.15):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def fm(f, n, idx, ratio, d):
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t + idx * np.exp(-t / (d * 0.5)) * np.sin(2 * np.pi * f * ratio * t)) * env(n, d=d)

def put(sig, step, gain=1.0, swing=0.0):
    s = int(SR * (step * STEP + (swing * STEP if step % 2 else 0)))
    e = min(LEN, s + len(sig)); mix[s:e] += gain * sig[:e - s]

# --- automation curves over the 20 bars (one value per bar) ---
bars = np.arange(BARS)
k_kick = [3, 3, 3, 3, 5, 5, 5, 5, 7, 7, 7, 7, 9, 9, 7, 7, 5, 5, 3, 3]      # Euclidean density of the low layer
k_hat = [11] * BARS
drift = np.clip((bars - 2) / 14, 0, 1)                                       # 0 = stepwise melody, 1 = leaping melody
swing = 0.12 * np.sin(np.pi * bars / BARS)                                   # swing rises and falls
grain_density = np.linspace(2, 40, BARS)                                     # grains per bar

events = {'low': 0, 'hat': 0, 'melody': 0, 'grains': 0}
patterns = []
for b in range(BARS):
    rot = b // 2  # rotate the low pattern one step every two bars
    lowp = euclid(k_kick[b], 16, rot); hatp = euclid(k_hat[b], 16, b % 4)
    patterns.append(''.join('x' if v else '.' for v in lowp))
    for i in range(16):
        st = b * 16 + i
        if lowp[i]:
            n = int(SR * 0.35)
            t = np.arange(n) / SR
            f = 52 * np.exp(-t * 9) + 40
            put(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, d=0.18), st, 0.9, swing[b]); events['low'] += 1
        if hatp[i] and rng.random() > 0.25 * drift[b]:
            n = int(SR * 0.05)
            put(rng.standard_normal(n) * env(n, a=0.0005, d=0.012) * (0.5 + 0.5 * rng.random()), st, 0.18, swing[b]); events['hat'] += 1

# --- Markov melody: transition matrix interpolates between a stepwise and a leaping matrix ---
scale = np.array([0, 1, 3, 5, 7, 8, 10]); base = 146.83  # D phrygian
K = len(scale)
step_m = np.array([[np.exp(-abs(i - j) ** 2 / 0.8) if i != j else 0.3 for j in range(K)] for i in range(K)])
leap_m = np.array([[1.0 if abs(i - j) >= 3 else 0.05 for j in range(K)] for i in range(K)])
step_m /= step_m.sum(1, keepdims=True); leap_m /= leap_m.sum(1, keepdims=True)
def H_rate(P):  # entropy rate (bits per note) of the chain at its stationary distribution
    w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmin(abs(w - 1))]); pi = pi / pi.sum()
    return float(-(pi[:, None] * P * np.log2(np.where(P > 0, P, 1))).sum())
state = 0; mel = []
for b in range(BARS):
    P = (1 - drift[b]) * step_m + drift[b] * leap_m
    mp = euclid(5 + (b % 3), 16, (3 * b) % 16)
    for i in range(16):
        if mp[i] and b >= 2:
            state = rng.choice(K, p=P[state]); mel.append(int(state))
            f = base * 2 ** (scale[state] / 12) * (2 if rng.random() < 0.2 * drift[b] else 1)
            put(fm(f, int(SR * 0.4), 2.5 + 3 * drift[b], 1.5 + drift[b], 0.25) * 0.28, b * 16 + i, 1, swing[b]); events['melody'] += 1
OUT['entropy_rate_bits'] = {'stepwise': round(H_rate(step_m), 2), 'leaping': round(H_rate(leap_m), 2), 'uniform': round(math.log2(K), 2)}
mel = np.array(mel); iv = np.abs(np.diff(mel))
half = len(iv) // 2
OUT['mean_interval_scale_steps'] = {'first_half': round(float(iv[:half].mean()), 2), 'second_half': round(float(iv[half:].mean()), 2)}

# --- granular layer: grains cut from a 2-second FM drone, density automated ---
dn = int(SR * 2); t = np.arange(dn) / SR
drone = np.sin(2 * np.pi * 73.4 * t + 4 * np.sin(2 * np.pi * 110.1 * t) * np.sin(2 * np.pi * 0.3 * t))
for b in range(BARS):
    for _ in range(int(grain_density[b])):
        g = int(SR * rng.uniform(0.02, 0.09)); p = rng.integers(0, dn - g)
        grain = drone[p:p + g] * np.hanning(g) * (2.0 ** rng.choice([0, 0, 1, -1]))
        s = int(SR * (b * 16 * STEP + rng.uniform(0, 16 * STEP))); e = min(LEN, s + g)
        mix[s:e] += 0.08 * grain[:e - s]; events['grains'] += 1

mix = np.tanh(1.4 * mix); mix *= 0.89 / np.max(np.abs(mix))
pcm = (mix * 32767).astype('<i2')
with wave.open(f'{IMG}/piece.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
if shutil.which('lame'):
    subprocess.run(['lame', '--quiet', '-b', '96', f'{IMG}/piece.wav', f'{IMG}/piece.mp3'], check=True)
OUT['piece'] = {'seconds': round(LEN / SR, 1), 'sample_rate': SR, 'bpm': BPM, 'bars': BARS, 'events': events,
                'low_patterns_by_bar': patterns, 'k_low': k_kick, 'mp3_bytes': os.path.getsize(f'{IMG}/piece.mp3') if os.path.exists(f'{IMG}/piece.mp3') else None}

# ---------- 2. publication counts: not available ----------
# Planned: works per year for research phrases. On December 15, 2026 the OpenAlex anonymous budget for this network was
# exhausted (HTTP 429, "Insufficient budget"), the arXiv API returned HTTP 500 and error feeds, and dblp served a bot check,
# so no counts were collected and none are reported.
OUT['counts'] = None
json.dump(OUT, open(f'{HERE}/demo55_out.json', 'w'), indent=1)
print(json.dumps(OUT, indent=1))
