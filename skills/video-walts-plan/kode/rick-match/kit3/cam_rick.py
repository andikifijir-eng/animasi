"""Rick-style camera path. Framing unit = figure heights: H = how many figure heights fit in the picture (H 1.7 -> the figure fills 59 %).
key = (u 0..1, H, az deg, el deg, dx, dz): az 0 = straight in front, + = camera to the right; el + = camera above; dx, dz = aim offset in figure heights.
Lens 36 on a 36 mm vertical sensor: picture height at the subject = distance, so H needs no lens maths. numpy only; apply(cam, ...) needs Blender."""
import math, numpy as np


def ease(x, first, last):
    """already moving at the cut, settling at the end without stopping. Rick, 300 shots: speed in the last fifth = 0.60 x the shot's mean"""
    s = x * x * (3 - 2 * x); lin = .40 if first and not last else .22; q = 1 - (1 - x) ** 1.7; return lin * x + (1 - lin) * (.45 * s + .55 * q if last else s)


def path(keys, dur, fps=30):
    K = np.array(keys, float); n = max(2, int(round(dur * fps))); out = []
    for u in np.linspace(0, 1, n):
        i = min(len(K) - 2, int(np.searchsorted(K[:, 0], u, "right") - 1)); a, b = K[i], K[i + 1]; w = ease((u - a[0]) / (b[0] - a[0]), i == 0, i == len(K) - 2)
        v = a + (b - a) * w; v[1] = math.exp(math.log(a[1]) + (math.log(b[1]) - math.log(a[1])) * w); out.append(v[1:])
    return np.array(out)


def place(v, h, subj):
    """camera position and aim point. h = figure height in metres, subj = aim point of the figure (chest)"""
    H, az, el, dx, dz = v; d = H * h; a, e = math.radians(az), math.radians(el); at = np.array(subj, float) + [dx * h * math.cos(a), dx * h * math.sin(a), dz * h]
    return at + d * np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)]), at


def stats(P, dur):
    # same measure as ricksclips24/scripts/camera_moves.py: picture widths per second at the subject + half the zoom rate (orbit round the subject is not in it)
    n = len(P); dt = dur / (n - 1); z = np.abs(np.diff(np.log(P[:, 0]))) / dt; pan = np.hypot(np.diff(P[:, 3]), np.diff(P[:, 4])) / P[1:, 0] / dt * 1.78
    e = z * .5 + pan; q = max(1, n // 5); return dict(zoom=P[0, 0] / P[-1, 0], edge=float(np.median(e)), start=float(e[:2].mean() / e.mean()), last=float(e[-q:].mean() / e.mean()), rest=float((e < .012).mean()))


def apply(cam, keys, dur, h, subj, f0=1, fps=30, follow=None):
    """keyframe a Blender camera. follow(t) -> (x, y, z) moves the whole path with a walking figure"""
    from mathutils import Vector as V
    cam.data.lens = 36; cam.rotation_mode = "QUATERNION"; last = None
    for i, v in enumerate(path(keys, dur, fps)):
        s = np.array(subj, float) + (np.array(follow(i / fps)) if follow else 0); p, at = place(v, h, s); q = (V(at) - V(p)).to_track_quat("-Z", "Y")
        if last and last.dot(q) < 0: q.negate()
        last = q.copy(); cam.location = p; cam.rotation_quaternion = q; cam.keyframe_insert("location", frame=f0 + i); cam.keyframe_insert("rotation_quaternion", frame=f0 + i)
