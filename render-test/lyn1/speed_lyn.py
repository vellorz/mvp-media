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

def shot_only(f0, f1):
    """GPU memory (PC test Dec 3: 9.8 GB on the 8 GB 3070): drop every object hidden for the whole frame range, then purge orphan
    meshes/materials/images, so Cycles only uploads this shot's cards and textures. Run in a fresh Blender per shot (never save)."""
    rm = []
    for o in bpy.data.objects:
        ad = o.animation_data; fc = None
        if ad and ad.action: fc = next((c for c in ad.action.fcurves if c.data_path == 'hide_render'), None)
        if fc is None:
            if o.hide_render: rm.append(o)
            continue
        if all(fc.evaluate(f) > 0.5 for f in range(f0, f1 + 1)): rm.append(o)
    import time; t = time.time(); rm = [o for o in rm if o.type != 'CAMERA']
    bpy.data.batch_remove(rm); print('SHOT_ONLY batch_remove', round(time.time() - t, 1), flush=True)
    bpy.data.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    print('SHOT_ONLY removed', len(rm), 'objects; images left', len(bpy.data.images), flush=True)
