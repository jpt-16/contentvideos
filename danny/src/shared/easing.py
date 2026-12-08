"""Keyframe + easing helpers. Blender's default Bezier (auto-clamped) interpolation gives ease-in/ease-out on every key;
linear is only used for clock hands. Everything is deterministic (no physics, no clocks)."""
import math, bpy, contextlib

FPS = 30

def sec(t):
    """seconds -> frame number (frame 1 == t 0.0)"""
    return int(round(t * FPS)) + 1

def key(obj, prop, frame, value, index=-1):
    setattr(obj, prop, value)
    obj.keyframe_insert(prop, frame=frame, index=index)

def key_rot(obj, frame, deg):
    key(obj, 'rotation_euler', frame, tuple(math.radians(a) for a in deg))

@contextlib.contextmanager
def linear():
    """new keyframes are LINEAR inside this block (used for clock hands only)"""
    ed = bpy.context.preferences.edit
    old = ed.keyframe_new_interpolation_type
    ed.keyframe_new_interpolation_type = 'LINEAR'
    try:
        yield
    finally:
        ed.keyframe_new_interpolation_type = old

def pop_in(obj, frame, dur=8, base=(1, 1, 1), start=0.85, overshoot=1.07):
    """ease-out-back style pop: appears at `frame`, scale start -> overshoot -> 1 over `dur` frames"""
    obj.hide_render = True; obj.keyframe_insert('hide_render', frame=max(1, frame - 1))
    obj.hide_render = False; obj.keyframe_insert('hide_render', frame=frame)
    for f, k in ((frame, start), (frame + int(dur * 0.65), overshoot), (frame + dur, 1.0)):
        key(obj, 'scale', f, tuple(b * k for b in base))

def hide_until(obj, frame):
    obj.hide_render = True; obj.keyframe_insert('hide_render', frame=1)
    obj.hide_render = False; obj.keyframe_insert('hide_render', frame=frame)

def key_node(mat, node, input_name, frame, value):
    sock = mat.node_tree.nodes[node].inputs[input_name]
    sock.default_value = value
    sock.keyframe_insert('default_value', frame=frame)

def damped_shake(shake_obj, frame, amp, n=8):
    """3 px-ish damped camera shake over n frames (deterministic pattern)"""
    pat = [(1, -0.6), (-0.9, 0.8), (0.7, -0.5), (-0.5, 0.4), (0.3, -0.25), (-0.2, 0.15), (0.1, -0.08), (0, 0)]
    for i in range(n):
        x, z = pat[i]
        shake_obj.location = (x * amp, 0, z * amp)
        shake_obj.keyframe_insert('location', frame=frame + i)
