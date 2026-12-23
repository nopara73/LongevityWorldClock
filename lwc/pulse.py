"""Short resting intervals from three simultaneous leads.

The pulse detector uses neither vital status nor age. Window, artifact checks and
spectral choices are common to both sexes. The lab's full-day Holter summaries
use another protocol and never supply a missing short recording.
"""

import numpy as np
from scipy.ndimage import median_filter, uniform_filter1d
from scipy.signal import butter, find_peaks, sosfiltfilt, welch


def signals(root, name, start, duration, leads):
    """Read a window, verifying the WFDB record layout before interpreting bytes."""
    header = (root / (name + ".hea")).read_text(encoding="latin1").splitlines()
    _, n, fs, length, *_ = header[0].split()
    n, fs, length = map(int, (n, fs, length))
    fields = [row.split() for row in header[1 : 1 + n]]
    if any(row[1] not in ("16+0", "16") or row[0] != name + ".dat" for row in fields):
        raise ValueError("Unexpected ECG sample encoding")
    path = root / (name + ".dat")
    size = path.stat().st_size
    if length * n * 2 != size:
        # Twenty MUSIC 1.0.1 headers declare 797,333 complete samples
        # per lead although the file has space for 1,196,000. Restrict
        # reading strictly to the declared recording. This keeps 5–10 min
        # eligible but never uses 10–15 min for the repeat check.
        if not (name.endswith("_H") and (n, fs, length, size) == (3, 1000, 797333, 7176000)):
            raise ValueError("ECG length mismatch")
    if length < (start + duration) * fs:
        return None, fs
    x = np.fromfile(path, dtype="<i2", count=duration * n * fs, offset=start * n * fs * 2)
    return x.reshape(-1, n)[:, leads].astype(float), fs


def complexes(signal, hz):
    """Locate fast QRS energy bursts, align to a dominant shape across leads.

    All durations here are in seconds. Use coarse downsampling only after
    band-limiting. Interpolate the template maximum to reduce rounding error
    in successive interval differences. Return times and morphology agreement.
    """
    step = max(1, int(hz // 250))
    if not np.isfinite(signal).all() or len(signal) < hz * 3:
        return None
    filt = butter(3, [6, 32], btype="bandpass", fs=hz, output="sos")
    y = sosfiltfilt(filt, signal, axis=0)[::step]
    fs = hz / step
    width = round(0.090 * fs)
    # Sharp, near-synchronous deflections dominate the energy in this band.
    eng = uniform_filter1d(np.sum(y * y, axis=1), width)
    span = int(fs * 5)
    maxima = eng[: len(eng) // span * span].reshape(-1, span).max(axis=1)
    if not maxima.size or np.median(maxima) <= 0:
        return None
    threshold = (
        np.interp(
            np.arange(len(eng)),
            (np.arange(len(maxima)) + 0.5) * span,
            median_filter(maxima, size=5, mode="nearest"),
        )
        * 0.135
    )
    found = find_peaks(eng, height=threshold, distance=round(0.29 * fs))[0]
    h = round(0.095 * fs)
    found = found[(found >= 2 * h) & (found < len(eng) - 2 * h)]
    if len(found) < 5:
        return None
    offsets = np.arange(-h, h + 1)
    span = y[found[:, None] + offsets]
    strength = np.linalg.norm(span, axis=(1, 2))
    scaled = span / np.maximum(strength[:, None, None], 1.0e-10)
    template = np.median(scaled, axis=0)
    if np.linalg.norm(template) < 0.2:
        return None
    template /= np.linalg.norm(template)
    shifts = np.arange(-h + 1, h)
    xy = sum(np.correlate(y[:, j], template[:, j], mode="same") for j in range(y.shape[1]))
    norm = uniform_filter1d(np.sum(y * y, axis=1), len(template)) * len(template)
    grid = found[:, None] + shifts
    sim = xy[grid] / np.sqrt(np.maximum(norm[grid], 1.0e-15))
    index = np.argmax(sim, axis=1)
    peak = found + shifts[index]
    corr = sim[np.arange(len(peak)), index]
    prev, top, after = xy[peak - 1], xy[peak], xy[peak + 1]
    frac = np.clip(0.5 * (after - prev) / np.maximum(2 * top - prev - after, 1.0e-12), -0.5, 0.5)
    times = np.where(corr >= 0.72, peak + frac, found) / fs
    strong = (strength >= 0.4 * np.median(strength)) & (strength <= 2.5 * np.median(strength))
    return times, (corr >= 0.85) & strong


def intervals(times, good):
    """Reject locally aberrant or morphologically discordant beats and both sides of a gap."""
    rr = 1000 * np.diff(times)
    local = median_filter(rr, size=11, mode="nearest")
    ok = good[1:] & good[:-1] & (rr >= 300) & (rr <= 2000) & (np.abs(rr - local) <= 0.20 * local)
    return rr, ok


def features(detected, duration=300):
    if detected is None:
        return None
    times, good = detected
    rr, ok = intervals(times, good)
    if times[0] > 2.5 or times[-1] < duration - 2.5 or len(rr) < 2 or ok.sum() < 2:
        return None
    # A missing beat can occupy two normal intervals. Check elapsed time
    # as well as beat count. Never create a pair across a rejected interval.
    if ok.mean() < 0.95 or rr[ok].sum() < 0.95 * rr.sum():
        return None
    use = rr[ok]
    adjacent = ok[:-1] & ok[1:]
    delta = np.diff(rr)[adjacent]
    if not len(delta):
        return None
    out = {
        718: float(use.mean()),
        13: float(use.std(ddof=1)),
        6462: float(np.sqrt(np.mean(delta**2))),
        6463: float(100.0 * np.mean(np.abs(delta) > 50)),
    }
    # Interpolation is used only for the spectral estimate. Do not bridge
    # a long interruption. Use the same spectrum for both absolute powers.
    at = times[1:][ok]
    if np.diff(at).max() <= 3.0:
        t = np.arange(at[0], at[-1], 0.25)
        interp = np.interp(t, at, use)
        freq, density = welch(
            interp, fs=4, window="hann", nperseg=480, noverlap=240, detrend="linear"
        )

        def power(a, b):
            # Integrate the linear interpolant up to the exact band boundaries.
            # The 0.04 Hz lower edge need not coincide with a frequency bin.
            grid = np.r_[a, freq[(freq > a) & (freq < b)], b]
            return float(np.trapezoid(np.interp(grid, freq, density), grid))

        out[6465] = power(0.15, 0.40)
        out[6466] = power(0.04, 0.15)
        if out[6465] > 0:
            out[7113] = out[6466] / out[6465]
    return out


def window(root, code, start=300):
    x, hz = signals(root, code + "_H", start, 300, (0, 1, 2))
    if x is None:
        return None
    return features(complexes(x, hz))
