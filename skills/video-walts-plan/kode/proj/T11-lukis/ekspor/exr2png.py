"""EXR pictures -> PNG through Blender (ffmpeg reads one-channel DWA as black): blender -b --factory-startup -P exr2png.py -- IN OUT [IN OUT...]"""
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]
for i, o in zip(a[::2], a[1::2]):
    m = bpy.data.images.load(i); m.colorspace_settings.name = "Non-Color"; p = np.empty(len(m.pixels), np.float32); m.pixels.foreach_get(p); q = bpy.data.images.new("o", *m.size, alpha=False); q.colorspace_settings.name = "Non-Color"; q.pixels.foreach_set(p if m.channels == 4 else np.dstack([p.reshape(-1, m.channels)[:, :1]] * 3 + [np.ones((len(p) // m.channels, 1), np.float32)]).ravel()); q.filepath_raw = o; q.file_format = "PNG"; q.save(); print("EXR", o, p.reshape(-1, m.channels).mean(0))
