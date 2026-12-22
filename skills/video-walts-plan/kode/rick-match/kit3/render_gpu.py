"""render device for every scene of the kit"""
import bpy, sys


def gpu(scene):
    """graphics card (RTX 3050, OptiX): tree hill 9 s a frame against 2.5-3 min on the processor, same picture (mean difference 0.23 of 255). Stops if the card is missing
    instead of quietly falling back to the slow processor; pass --cpu 1 to render there on purpose"""
    if "--cpu" in sys.argv: scene.cycles.device = "CPU"; return
    pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); on = 0
    for d in pr.devices: d.use = d.type == "OPTIX"; on += d.use
    assert on, "no OptiX graphics card found"
    scene.cycles.device = "GPU"; scene.cycles.denoising_use_gpu = True; scene.render.use_persistent_data = True
