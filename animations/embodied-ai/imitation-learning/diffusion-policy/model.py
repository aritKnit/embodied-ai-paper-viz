"""The maths behind the film. Everything that moves on screen is computed here.

No network is trained. For a small set of demonstrations the ideal denoiser has
a closed form, so we use that: E[x0 | xk] is a weighted average of the demos.
"""
import numpy as np

K = 100


def _f(k):
    return np.cos((k / K + 0.008) / 1.008 * np.pi / 2) ** 2


BETA = np.array([0.0] + [min(1 - _f(k) / _f(k - 1), 0.999) for k in range(1, K + 1)])
ABAR = np.cumprod(1 - BETA)  # ABAR[0] = 1, ABAR[K] is almost 0


def clean_guess(xk, k, demos):
    """E[x0 | xk] when x0 is one of `demos`, shape (M, D). xk has shape (N, D)."""
    s2 = max(1 - ABAR[k], 1e-9)
    d2 = ((xk[:, None, :] - np.sqrt(ABAR[k]) * demos[None]) ** 2).sum(-1)
    w = np.exp(-(d2 - d2.min(1, keepdims=True)) / (2 * s2))
    return (w / w.sum(1, keepdims=True)) @ demos


def ddpm(x, demos, rng):
    """All K steps with fresh noise. Returns the whole history, shape (K+1, N, D)."""
    out = [x]
    for k in range(K, 0, -1):
        x0 = clean_guess(x, k, demos)
        a, ab, prev = 1 - BETA[k], ABAR[k], ABAR[k - 1]
        x = np.sqrt(prev) * BETA[k] / (1 - ab) * x0 + np.sqrt(a) * (1 - prev) / (1 - ab) * x
        if k > 1:
            x = x + np.sqrt(BETA[k] * (1 - prev) / (1 - ab)) * rng.normal(size=x.shape)
        out.append(x)
    return np.array(out)


def ddim(x, demos, steps=10):
    """Deterministic sampler that visits only `steps` levels."""
    levels = np.linspace(K, 0, steps + 1).round().astype(int)
    out = [x]
    for k, j in zip(levels[:-1], levels[1:]):
        x0 = clean_guess(x, k, demos)
        eps = (x - np.sqrt(ABAR[k]) * x0) / np.sqrt(1 - ABAR[k])
        x = np.sqrt(ABAR[j]) * x0 + np.sqrt(1 - ABAR[j]) * eps
        out.append(x)
    return np.array(out), levels


H = 16  # waypoints in one action sequence


def demo_paths(n, rng, wobble=0.07):
    """n demonstrations in world units: start (0,-1), goal (0,1), passing at x = -1 or +1."""
    t = np.linspace(0, 1, H)
    side = np.where(np.arange(n) % 2 == 0, -1.0, 1.0)
    amp = side * (1 + rng.normal(0, wobble, n))
    skew = rng.normal(0, wobble, n)
    x = amp[:, None] * np.sin(np.pi * t) + skew[:, None] * np.sin(2 * np.pi * t)
    y = np.repeat((-1 + 2 * t)[None], n, 0)
    return np.stack([x, y], -1)  # (n, H, 2)


def score_2d(p, modes, s):
    """Gradient of log density for equal Gaussians of width s at `modes`."""
    d = modes - p
    w = np.exp(-(d ** 2).sum(1) / (2 * s * s))
    return (w[:, None] * d).sum(0) / (w.sum() + 1e-12) / (s * s)
