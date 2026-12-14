"""Build a local driving signal. The default requires no soundtrack."""
from pathlib import Path
import subprocess
import numpy as np
from scipy.ndimage import gaussian_filter1d

SR = 22050
HOP = 110
N = 2048
DURATION = 12741 / 60
SAMPLES = round(SR * DURATION)


def demo():
    t = np.arange(SAMPLES // HOP + 1) * HOP / SR
    beat = (t - 0.218) * (130/60)
    pulse = np.exp(-6 * (beat % 1))
    off = np.exp(-9 * ((beat + .5) % 1))
    return np.array([t, pulse + .25*off, .28 + .7*pulse,
                     .47 + .18*np.sin(.7*t), .25 + .47*off, .46 + .21*pulse])


def norm(x, sigma=3):
    y = gaussian_filter1d(x, sigma)
    return np.clip(y / max(np.percentile(y, 97), 1e-7), 0., 1.45)


def analyze(audio):
    data = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-i", str(audio),
        "-map", "0:a:0", "-t", str(DURATION), "-f", "f32le",
        "-ac", "1", "-ar", str(SR), "-",
    ])
    a = np.frombuffer(data, dtype="<f4")
    if not a.size:
        raise ValueError("No audio decoded")
    if len(a) < SAMPLES:
        a = np.pad(a, (0, SAMPLES - len(a)))
    frames = np.lib.stride_tricks.sliding_window_view(np.pad(a, N//2), N)[::HOP]
    window = np.hanning(N)
    # Keep the FFT working set small even on the full track.
    prev = None
    slices = []
    for offset in range(0, len(frames), 512):
        sg = np.abs(np.fft.rfft(frames[offset:offset+512] * window, axis=-1)).astype("f")
        root = np.sqrt(sg)
        delta = np.diff(root, axis=0, prepend=root[:1] if prev is None else prev)
        prev = root[-1:]
        flux = np.maximum(0, delta).mean(axis=1)
        bands = [np.linalg.norm(b, axis=1) for b in (sg[:, :14], sg[:, 14:150], sg[:, 260:], sg)]
        slices.append(np.array([flux, *bands]))
    d, low, mid, hi, vol = np.concatenate(slices, axis=1)
    return np.array([np.arange(len(d))*HOP/SR, norm(d, 2.5), norm(low), norm(mid, 5),
                     norm(hi), norm(vol, 10)])


def prepare(audio=None):
    Path("tmp").mkdir(exist_ok=True)
    np.save("tmp/features.npy", analyze(audio) if audio is not None else demo())


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--audio", type=Path)
    prepare(p.parse_args().audio)
