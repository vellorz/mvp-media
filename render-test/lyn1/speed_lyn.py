# PC speed settings (London N-015, Dec 2): same pixels, GPU does the work. FAST=0 keeps the blend's old CPU denoise/compositor.
import bpy, os
def gpu_only():
    pr = bpy.context.preferences.addons['cycles'].preferences
    for dev in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = dev; pr.get_devices()
            if any(d.type == dev for d in pr.devices): break
        except Exception: pass
    for d in pr.devices: d.use = (d.type == pr.compute_device_type)   # never all devices: the i7 as a render device throttles the 3070
    bpy.context.scene.cycles.device = 'GPU'
    return pr
def speed(fast=None):
    sc = bpy.context.scene; fast = (os.environ.get('FAST', '1') == '1') if fast is None else fast
    sc.render.use_persistent_data = fast
    try: sc.cycles.denoising_use_gpu = fast
    except Exception as e: print('DENOISEGPU not set', e, flush=True)
    try: sc.render.compositor_device = 'GPU' if fast else 'CPU'; sc.render.compositor_precision = 'FULL' if fast else 'AUTO'
    except Exception as e: print('COMPDEV not set', e, flush=True)
    print('SPEED fast', fast, 'persist', sc.render.use_persistent_data, 'denoise_gpu', getattr(sc.cycles, 'denoising_use_gpu', '?'),
          'compdev', getattr(sc.render, 'compositor_device', '?'), flush=True)
