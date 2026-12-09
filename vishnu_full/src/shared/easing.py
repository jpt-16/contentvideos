import math
def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def lerp(a, b, t): return a + (b - a) * t
def prog(t, a, b): return clamp((t - a) / (b - a)) if b != a else (1.0 if t >= a else 0.0)
def ease_out(x): return 1 - (1 - x) ** 3
def ease_in(x): return x ** 3
def ease_io(x): return 0.5 - 0.5 * math.cos(math.pi * clamp(x))
def back_out(x, s=1.9):          # overshoot and settle
    x = clamp(x) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2
def pop(t, a, dur=0.25):         # squash-and-stretch pop: 0 -> overshoot -> 1
    return back_out(prog(t, a, a + dur), 2.6)
def pulse(t, a, dur):            # 0 -> 1 -> 0
    x = prog(t, a, a + dur); return math.sin(math.pi * x)
def vlerp(p, q, t): return tuple(lerp(a, b, t) for a, b in zip(p, q))
def keyed(t, keys, ease=ease_io):
    """keys [(t, value)...] with scalars or tuples; eased between keys"""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease(prog(t, t0, t1))
            return vlerp(v0, v1, u) if isinstance(v0, tuple) else lerp(v0, v1, u)
    return keys[-1][1]
