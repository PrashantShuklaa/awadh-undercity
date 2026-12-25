"""Voices and music of the Christmas film, all made here: the Kokoro speech model (Apache 2.0, Hindi male voice, pitched down to a giant)
and an organ with a choir singing the melody of Silent Night (F. X. Gruber, 1818, public domain).
    python3 sound.py <folder with tts.py, see src/sound/CREDITS.md> <out folder>"""
import sys, numpy as np, subprocess, os
from scipy.signal import butter, sosfilt, resample, fftconvolve
from scipy.io import wavfile
D, OUT = sys.argv[1], sys.argv[2]; SR = 44100; rng = np.random.default_rng(4)
bp = lambda x, a, b=None, o=2, k='band': sosfilt(butter(o, [a, b] if k == 'band' else a, k, fs=SR, output='sos'), x)
def hall(x, T=2.4, wet=.3, lo=200, hi=4500):
    n = int(SR * T); ir = rng.standard_normal(n) * np.exp(-6.9 * np.arange(n) / n); ir = bp(ir, lo, hi); ir /= np.sqrt((ir ** 2).sum()); y = fftconvolve(np.concatenate([x, np.zeros(n)]), ir)[:len(x) + n]; return np.concatenate([x, np.zeros(n)]) + wet * y
def save(x, name, g=.9, br='72k'):
    x = x / np.abs(x).max() * g; wavfile.write('/tmp/_x.wav', SR, (x * 32767).astype(np.int16)); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_x.wav', '-ac', '1', '-b:a', br, f'{OUT}/{name}.mp3'], check=True); print(name, round(len(x) / SR, 2), os.path.getsize(f'{OUT}/{name}.mp3'))
sys.path.insert(0, D); import tts
def say(t, speed=1.0, pitch=.72, grit=.0):
    x, _ = tts.say(t, 34, speed / pitch * .92); x = resample(x, int(len(x) * SR / 24000 / pitch)); e = np.abs(x) > .01; x = x[np.argmax(e):len(x) - np.argmax(e[::-1])]
    sub = resample(np.array(x), len(x)); low = bp(x, 60, 240) * .8; x = bp(x, 70, k='high') + low
    if grit: x = np.tanh(x * (1 + 6 * grit)) * (1 + .35 * grit * np.sin(2 * np.pi * 31 * np.arange(len(x)) / SR))
    return x / np.abs(x).max()
gap = lambda s: np.zeros(int(SR * s))
save(hall(np.concatenate([say('होह, होह, होह!', .8, .80), gap(.3), say('हैप्पी क्रिसमस!', .85, .82), gap(.25), say('मेरी क्रिसमस, लखनऊ!', .85, .82)]), 2.4, .2), 'santa_happy')
save(hall(say('अरे, छोड़ो मुझे! छोड़ो!', .9, .84, .06), 2.0, .2), 'santa_chhodo'); save(hall(np.concatenate([say('बहुत हो गया!', .82, .80, .12), gap(.25), say('अब मेरी बारी है!', .82, .79, .15)]), 2.2, .2), 'santa_baari')
# organ and choir
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}; hz = lambda s: 440 * 2 ** ((N[s[0]] + (1 if '#' in s else 0) + 12 * (int(s[-1]) + 1) - 69) / 12)
mel = [('G4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3), ('G4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3), ('D5', 2), ('D5', 1), ('B4', 3), ('C5', 2), ('C5', 1), ('G4', 3)]; ch = [('C3', 'E4', 'G3', 12), ('G2', 'D4', 'B3', 6), ('C3', 'E4', 'G3', 6)]; B = 60 / 88; L = int((24 * B + 3) * SR); T = np.arange(L) / SR; o = np.zeros(L); c = np.zeros(L)
def env(n, a, r): e = np.ones(n); a, r = int(a * SR), int(r * SR); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e
def organ(f, t0, d, g):
    i, n = int(t0 * SR), int(d * SR); t = np.arange(n) / SR; x = sum(a * np.sin(2 * np.pi * f * k * t + k) for k, a in ((.5, .35), (1, 1), (2, .55), (3, .22), (4, .3), (6, .1), (8, .08))); o[i:i + n] += (g * x * env(n, .05, .12))[:len(o) - i]
def choir(f, t0, d, g):
    i, n = int(t0 * SR), int((d + .25) * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for v_ in range(5): ph = 2 * np.pi * f * (1 + rng.uniform(-.004, .004)) * t + .035 * f / 60 * np.sin(2 * np.pi * rng.uniform(4.6, 5.8) * t + rng.uniform(0, 6)); x += sum(np.sin(k * ph) / k ** .9 for k in range(1, int(5000 / f)))
    x = bp(x, 650, 900) * 1.6 + bp(x, 1050, 1300) + bp(x, 2500, 3000) * .35 + x * .05; c[i:i + n] += (g * x * env(n, .14, .3))[:len(c) - i]
t = 0
for n, d in mel: organ(hz(n), t * B, d * B, .5); choir(hz(n), t * B, d * B, .8); choir(hz(n) / 2, t * B, d * B, .5); t += d
t = 0
for a, b, e, d in ch:
    for q in (a, b, e): organ(hz(q), t * B, d * B, .28)
    choir(hz(b), t * B, d * B, .35); t += d
save(hall(o / np.abs(o).max() * .7 + c / np.abs(c).max() * .8, 3.4, .5), 'carol', .85, '80k')
# one big church bell
n = int(4.5 * SR); t = np.arange(n) / SR; x = sum(a * np.exp(-t * d) * np.sin(2 * np.pi * 220 * r * t) for r, a, d in ((.5, .6, .5), (1, 1, .8), (1.19, .7, 1.1), (1.5, .4, 1.5), (2, .8, 1.6), (2.51, .35, 2.6), (3.0, .25, 3.2), (4.1, .16, 5))); save(hall(x, 2.5, .3), 'bell', .8, '64k')
# Geerate: the same voice twice, very low and a fifth above it, breath on top and an echo that comes before the words
def demon(t, speed=.8, p=.60, breath=.5, wet=.55):
    a = say(t, speed, p, .35); b = say(t, speed, p * 1.12, .2); n = max(len(a), len(b)); x = np.zeros(n); x[:len(a)] += a; x[:len(b)] += .45 * b
    e = np.convolve(np.abs(x), np.ones(900) / 900, 'same'); x += breath * bp(rng.standard_normal(n), 1400, 5200) * e * 1.6; y = hall(x, 2.6, wet, 120, 3800)
    r = hall(x[::-1], 1.4, 1.0, 200, 3000)[::-1]; m = len(r) - n; o = np.zeros(m + len(y)); o[:len(r)] += r * np.linspace(.0, .5, len(r)) * .5; o[m:] += y; return o[int(m * .35):]
def whisper(t):
    x = say(t, .8, .8); n = len(x); y = np.zeros(n); w = rng.standard_normal(n)
    for a, b in ((250, 500), (500, 900), (900, 1500), (1500, 2400), (2400, 3600), (3600, 6000)): e = np.convolve(np.abs(bp(x, a, b)), np.ones(500) / 500, 'same'); y += bp(w, a, b) * e * (1 if a < 900 else 1.7)
    return hall(y / np.abs(y).max(), 1.6, .35, 300, 6000)
save(demon('अब, कोई नहीं बचेगा!', .72, .60), 'geerate_aaya', .95); save(whisper('पीछे देखो'), 'geerate_piche', .8); save(demon('हा, हा, हा, हा, हा!', .95, .58, .7), 'geerate_hasi', .9); save(demon('नहीं! नहीं!', .75, .62, .8, .8), 'geerate_ant', .95)
