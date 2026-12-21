"""seamcheck: render-pass gate for unlit black seams, bands and slabs on set stills (owner Dec 20: black band on the
shop sign, black lines where white pillars meet, black balcony sides). Ink outlines and dark-painted iron are style,
not faults, so the check does not look at the beauty image. It renders Cycles passes and flags pixels whose
material is light (diffuse albedo luma > ALB) but which receive almost no light (diffuse direct+indirect luma <
REL x the 9x9-block median around them) AND that look black in the beauty render (< BLACK/255): light paint in an unlit crack. Groups covering >= MINFRAC of the frame fail.

  blender stage:  python -c "import bpy; bpy.ops.wm.open_mainfile(filepath=B)" ... or
                  /tmp/bpy311/bin/python seamcheck.py render BLEND CAM[,CAM..]|ALL FRAME OUTDIR [PCT]
  analysis stage: python3 seamcheck.py check OUTDIR/<cam>_f<frame>   (needs numpy, scipy, PIL)
B (assembly) runs both on each shot's key frames before handing a blend to R. Exit 1 on FAIL;
<prefix>_seams.png marks every failing group in magenta."""
import sys, os
ALB, REL, MINFRAC, BLACK = 0.25, 0.12, 0.0002, 26   # BLACK: beauty 8-bit luma below ~10 %   # a failing group covers >= 0.02 % of the frame (~400 px at 1080x1920)

def render(blend, cam, frame, outdir, pct=50):
    import bpy
    bpy.ops.wm.open_mainfile(filepath=blend)
    sc = bpy.context.scene; vl = bpy.context.view_layer
    cams = [c.name for c in bpy.data.objects if c.type == 'CAMERA' and c.name.startswith(('CAM_', 'cam_'))] if cam == 'ALL' else cam.split(',')
    sc.frame_set(int(frame)); sc.render.resolution_percentage = int(pct)
    sc.cycles.samples = 16; sc.cycles.device = 'CPU'
    vl.use_pass_diffuse_direct = vl.use_pass_diffuse_indirect = vl.use_pass_diffuse_color = True
    sc.use_nodes = True; nt = sc.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)   # passes only: the ink compositor is not wanted here (file is not saved)
    rl = nt.nodes.new('CompositorNodeRLayers'); fo = nt.nodes.new('CompositorNodeOutputFile')
    comp = nt.nodes.new('CompositorNodeComposite'); nt.links.new(rl.outputs['Image'], comp.inputs[0])
    fo.base_path = outdir; fo.format.file_format = 'OPEN_EXR'; fo.format.color_depth = '16'
    for cam in cams:
        sc.camera = bpy.data.objects[cam]; pre = f'{cam}_f{int(frame)}'
        fo.file_slots.clear()
        for p in ('DiffDir', 'DiffInd', 'DiffCol'):
            fo.file_slots.new(f'{pre}_{p}_'); nt.links.new(rl.outputs[p], fo.inputs[-1])
        sc.render.filepath = os.path.join(outdir, pre + '_beauty.png'); bpy.ops.render.render(write_still=True)
        print('SEAMCHECK_RENDERED', os.path.join(outdir, pre), flush=True)

def _exr(prefix, p):
    import glob, numpy as np
    f = sorted(glob.glob(f'{prefix}_{p}_*.exr'))[-1]
    try:
        import OpenEXR, Imath
        e = OpenEXR.InputFile(f); dw = e.header()['dataWindow']; w, h = dw.max.x + 1, dw.max.y + 1
        ch = [np.frombuffer(e.channel(c, Imath.PixelType(Imath.PixelType.FLOAT)), np.float32).reshape(h, w) for c in 'RGB']
    except ImportError:
        import imageio.v3 as iio; a = iio.imread(f); ch = [a[..., i] for i in range(3)]
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2]

def check(prefix):
    import numpy as np
    from scipy import ndimage as ndi
    from PIL import Image, ImageDraw
    A = _exr(prefix, 'DiffCol'); Lt = _exr(prefix, 'DiffDir') + _exr(prefix, 'DiffInd')
    h, w = A.shape; b = 9; H, W = h // b * b, w // b * b
    blk = np.median(Lt[:H, :W].reshape(H // b, b, W // b, b).transpose(0, 2, 1, 3).reshape(H // b, W // b, -1), axis=2)
    ref = ndi.maximum_filter(blk, size=3)   # brightest neighbouring block: the lit surface around a crack
    ref = np.kron(ref, np.ones((b, b)))
    ref = np.pad(ref, ((0, h - H), (0, w - W)), mode='edge')
    cand = (A > ALB) & (Lt < REL * ref) & (ref > 0.05)
    beauty = prefix + '_beauty.png'
    if os.path.exists(beauty):   # and it must actually LOOK black in the frame (shade under a lit shelf is not a glitch)
        Bi = np.asarray(Image.open(beauty).convert('L'), dtype=np.uint8)
        if Bi.shape == cand.shape: cand &= Bi < BLACK
    lab, n = ndi.label(cand, structure=np.ones((3, 3)))
    bad = []
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        if sl is None: continue
        area = int((lab[sl] == i).sum())
        if area >= MINFRAC * h * w: bad.append((sl[1].start, sl[0].start, sl[1].stop - sl[1].start, sl[0].stop - sl[0].start, area))
    if bad and os.path.exists(beauty):
        o = Image.open(beauty).convert('RGB'); d = ImageDraw.Draw(o)
        for x, y, ww, hh, _ in bad: d.rectangle([x - 3, y - 3, x + ww + 3, y + hh + 3], outline=(255, 0, 255), width=3)
        o.save(prefix + '_seams.png')
    print('SEAMCHECK', prefix, 'FAIL' if bad else 'PASS', len(bad), sorted(bad, key=lambda t: -t[4])[:10], flush=True)
    return bad

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if a[0] == 'render': render(*a[1:])
    else: sys.exit(1 if any([check(p) for p in a[1:]]) else 0)
