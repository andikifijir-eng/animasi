"""final picture grade toward Rick's range: never-black shadows, calmer colour, soft bright glow; same numbers for every frame of a shot.
from grade import grade; out = grade(bgr_uint8, gain=1.0, sat=.9, lift=8, bloom=.10)      CLI: python grade.py in.png out.png [gain sat lift bloom]"""
import cv2, numpy as np, sys


def grade(im, gain=1.0, sat=.9, lift=8.0, bloom=.10, vig=0.0):
    a = im[..., :3].astype(np.float32) / 255; h = a.shape[0]
    a = 1 - (1 - np.clip(a, 0, 1)) ** gain                      # gain > 1 brightens the middle and cannot clip the whites
    y = (a @ np.array([.0722, .7152, .2126], np.float32))[..., None]; a = y + (a - y) * sat
    if bloom: g = cv2.GaussianBlur(np.clip(a - .72, 0, 1), (0, 0), h * .012); a = a + g * bloom * (1 - a) * 3
    if vig: w = a.shape[1]; yy, xx = np.mgrid[:h, :w].astype(np.float32); d = np.hypot(xx / w * 2 - 1, yy / h * 2 - 1) / 1.2; a = a * (1 - vig * np.clip((d - .45) / .75, 0, 1) ** 1.5)[..., None]      # gentle darker rim
    return (np.clip(lift / 255 + a * (1 - lift / 255), 0, 1) * 255 + .5).astype(np.uint8)


if __name__ == "__main__": cv2.imwrite(sys.argv[2], grade(cv2.imread(sys.argv[1]), *map(float, sys.argv[3:])))
