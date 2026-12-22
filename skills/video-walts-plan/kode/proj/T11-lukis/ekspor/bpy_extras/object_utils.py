import numpy as np
from mathutils import Vector
def world_to_camera_view(sc, cam, co): m = np.linalg.inv(cam.np()); p = m[:3, :3] @ np.array(list(co)) + m[:3, 3]; z = -p[2]; t = 18 / cam.data.lens; q = z if abs(z) > 1e-9 else 1e-9; return Vector((.5 + p[0] / q / (2 * t * 9 / 16), .5 + p[1] / q / (2 * t), z))
