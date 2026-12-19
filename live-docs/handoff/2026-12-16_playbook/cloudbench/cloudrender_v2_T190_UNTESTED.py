# cloudrender.py -- Blender 4.2, CPU-only, one shot per invocation.
#
# FAST=0 /tmp/blender/blender -b /tmp/r/day.blend -t 4 \
#   --python-exit-code 3 -P /tmp/r/cloudrender.py -- \
#   S04:177-312 /tmp/r/c003 1080 1920 BUILD_SHA256
#
# BUILD_SHA256 is a SHA-256 digest of the immutable run manifest,
# including blend/dependencies, driver version and relevant settings.
#
# Output:
#   c003/S04/run.json
#   c003/S04/f0177/beauty.png
#   c003/S04/f0177/masks/...
#   c003/S04/f0177/complete.json
#   c003/S04/range_0177_0312.json
#
# Never concurrently write the same shot directory.

import bpy
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import sys
import time
import zlib

DRIVER = "T190-r1"
SHOT_RE = re.compile(r"^(S[0-9]{2,})_")
COL_RE = re.compile(r"^(CHR|SHC)_(S[0-9]{2,})(?:$|[_.])")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(value, f, sort_keys=True, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check_png(path, expected_size=None):
    """Validate PNG structure, chunk CRCs, dimensions and IEND."""
    with open(path, "rb") as f:
        require(f.read(8) == PNG_MAGIC, f"Bad PNG header: {path}")
        ihdr = False
        idat = False
        size = None
        while True:
            header = f.read(8)
            require(len(header) == 8, f"Truncated PNG: {path}")
            length, kind = struct.unpack(">I4s", header)
            require(length <= 256 * 1024 * 1024,
                    f"Unreasonable PNG chunk: {path}")
            data = f.read(length)
            crc = f.read(4)
            require(len(data) == length and len(crc) == 4,
                    f"Truncated PNG chunk: {path}")
            actual = zlib.crc32(data, zlib.crc32(kind)) & 0xffffffff
            require(actual == struct.unpack(">I", crc)[0],
                    f"PNG CRC failure: {path}")
            if not ihdr:
                require(kind == b"IHDR" and length == 13,
                        f"Missing IHDR: {path}")
                size = struct.unpack(">II", data[:8])
                require(min(size) > 0, f"Empty PNG: {path}")
                if expected_size is not None:
                    require(size == expected_size,
                            f"Wrong PNG dimensions {size}: {path}")
                ihdr = True
            if kind == b"IDAT":
                idat = True
            if kind == b"IEND":
                require(length == 0 and idat and not f.read(1),
                        f"Invalid PNG ending: {path}")
                return size


def layer_collections(root):
    for child in root.children:
        yield child
        yield from layer_collections(child)


def all_nodes(tree, visited=None):
    if tree is None:
        return
    if visited is None:
        visited = set()
    key = tree.as_pointer()
    if key in visited:
        return
    visited.add(key)
    for node in tree.nodes:
        yield node
        if node.type == "GROUP" and node.node_tree:
            yield from all_nodes(node.node_tree, visited)


def has_visibility_animation(obj):
    anim = obj.animation_data
    if not anim:
        return False
    paths = {
        "hide_render", "visible_camera", "visible_shadow",
        "visible_diffuse", "visible_glossy",
        "visible_transmission", "visible_volume_scatter",
    }
    if any(fc.data_path in paths for fc in anim.drivers):
        return True
    if anim.action and any(
        fc.data_path in paths for fc in anim.action.fcurves
    ):
        return True
    # NLA may also control render visibility.
    return bool(anim.nla_tracks)


def file_record(root, path):
    return {
        "path": path.relative_to(root).as_posix(),
        "bytes": path.stat().st_size,
        "sha256": sha256_file(path),
    }


def valid_frame(folder, identity, frame, mask_prefixes, size):
    try:
        record = read_json(folder / "complete.json")
        if (record["identity"] != identity or
                record["frame"] != frame):
            return False
        files = record["files"]
        if not files:
            return False
        names = set()
        for item in files:
            relative = Path(item["path"])
            if relative.is_absolute() or ".." in relative.parts:
                return False
            p = folder / relative
            if (not p.is_file() or p.stat().st_size != item["bytes"]
                    or sha256_file(p) != item["sha256"]):
                return False
            if p.suffix.lower() == ".png":
                check_png(p, size if item["path"] == "beauty.png"
                          else None)
            names.add(item["path"])
        if "beauty.png" not in names:
            return False
        return all(
            any(name.startswith(prefix) for name in names)
            for prefix in mask_prefixes
        )
    except (OSError, ValueError, TypeError, KeyError,
            RuntimeError, struct.error):
        return False


args = sys.argv[sys.argv.index("--") + 1:]
require(len(args) == 5,
        "Expected SHOT:FIRST-LAST OUT W H BUILD_SHA256")
match = re.fullmatch(r"(S[0-9]{2,}):([0-9]+)-([0-9]+)", args[0])
require(match, "Invalid single-shot range")
shot = match.group(1)
first, last = map(int, match.groups()[1:])
width, height = map(int, args[2:4])
build = args[4].lower()
require(0 <= first <= last, "Invalid frame interval")
require(width > 0 and height > 0, "Invalid resolution")
require(re.fullmatch(r"[0-9a-f]{64}", build), "Invalid build digest")
require(os.environ.get("FAST") == "0", "Launch with FAST=0")

out = Path(args[1]).expanduser().resolve()
require(Path("/tmp") in out.parents, "Use local /tmp scratch")
root = out / shot
root.mkdir(parents=True, exist_ok=True)

sc = bpy.context.scene
r = sc.render
require(r.engine == "CYCLES", f"Unexpected engine {r.engine}")
require(abs(r.fps / r.fps_base - 30.0) < 1e-6, "Expected 30 fps")
require(not r.use_multiview, "Multiview needs a separate output contract")
require(not r.use_border, "Render border enabled")
require(not sc.sequence_editor or not r.use_sequencer,
        "Active sequencer can replace the scene output")

camera = sc.objects.get("cam_" + shot)
require(camera and camera.type == "CAMERA",
        f"Missing scene camera cam_{shot}")

sc.cycles.device = "CPU"
r.threads_mode = "FIXED"
r.threads = 4
r.resolution_x = width
r.resolution_y = height
r.resolution_percentage = 100
r.use_persistent_data = True
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGB"
r.use_file_extension = True
r.use_overwrite = True
r.use_placeholder = False

# Explicitly select the CPU compositor when exposed by this build.
if hasattr(r, "compositor_device"):
    r.compositor_device = "CPU"

# Keep the full scene time range and motion-blur settings unchanged.
# Disable only camera bindings in this in-memory render session.
for marker in sc.timeline_markers:
    if marker.camera is not None:
        marker.camera = None
sc.camera = camera

# Apply collection filtering to every enabled render layer, recursively.
# Preserve exclusions authored for the current shot and shared sets.
enabled = [vl for vl in sc.view_layers if vl.use]
require(enabled, "No enabled render layer")
for vl in enabled:
    for lc in layer_collections(vl.layer_collection):
        m = COL_RE.match(lc.collection.name)
        if m and m.group(2) != shot:
            lc.exclude = True

# Exclude foreign objects from every render contribution.
# Preserve all authored current-shot and shared-object visibility.
foreign = []
animated_foreign = []
for obj in sc.objects:
    m = SHOT_RE.match(obj.name)
    if m and m.group(1) != shot:
        if has_visibility_animation(obj):
            animated_foreign.append(obj)
        obj.hide_render = True
        foreign.append(obj)

# Discover active compositor outputs, including nested node trees.
# This version supports ordinary PNG File Output slots.
outputs = []
mask_prefixes = []
if sc.use_nodes and r.use_compositing:
    for node in all_nodes(sc.node_tree):
        if node.type != "OUTPUT_FILE" or node.mute:
            continue
        require(node.format.file_format != "OPEN_EXR_MULTILAYER",
                f"Unsupported multilayer output: {node.name}")
        index = len(outputs)
        slots = []
        for j, slot in enumerate(node.file_slots):
            if j >= len(node.inputs) or not node.inputs[j].is_linked:
                continue
            fmt = node.format if slot.use_node_format else slot.format
            require(fmt.file_format == "PNG",
                    f"Non-PNG output needs explicit handling: "
                    f"{node.name}/{j}")
            # Do not inherit saved absolute or parent-relative paths.
            prefix = f"node{index:02d}_slot{j:02d}_"
            slot.path = prefix + "####"
            slots.append({
                "slot": j,
                "prefix": prefix,
                "input": node.inputs[j].name,
            })
            mask_prefixes.append("masks/" + prefix)
        if slots:
            outputs.append((node, slots))

if os.environ.get("REQUIRE_FG_MASK", "1") == "1":
    require(any(
        n.name == "fg_mask_out" or n.label == "fg_mask_out"
        for n, slots in outputs
    ), "Missing active fg_mask_out; inspect scene or explicitly "
       "set REQUIRE_FG_MASK=0 for an approved mask-free shot")

identity = {
    "driver": DRIVER,
    "build": build,
    "blend_sha256": sha256_file(bpy.data.filepath),
    "scene": sc.name,
    "shot": shot,
    "camera": camera.name,
    "resolution": [width, height],
    "fps": [r.fps, r.fps_base],
    "samples": sc.cycles.samples,
    "motion_blur": r.use_motion_blur,
    "layers": [vl.name for vl in enabled],
    "outputs": [
        {"node": node.name, "label": node.label, "slots": slots}
        for node, slots in outputs
    ],
}

run_file = root / "run.json"
if run_file.exists():
    require(read_json(run_file) == identity,
            "Run identity differs. Use a fresh output directory.")
else:
    require(not any(root.glob("f[0-9]*")),
            "Existing frames have no run identity")
    write_json(run_file, identity)

print("CR_START", json.dumps(identity, sort_keys=True), flush=True)
print(f"CR_FILTER foreign={len(foreign)} "
      f"animated_foreign={len(animated_foreign)}", flush=True)

for frame in range(first, last + 1):
    leaf = f"f{frame:04d}"
    final = root / leaf
    stage = root / ("." + leaf + ".partial")

    if valid_frame(final, identity, frame, mask_prefixes,
                   (width, height)):
        print(f"CR_SKIP {shot} {frame}", flush=True)
        continue

    # Only remove a known temporary directory owned by this run.
    if stage.exists():
        require(stage.is_dir() and not stage.is_symlink(),
                f"Unsafe staging path {stage}")
        shutil.rmtree(stage)

    if final.exists():
        require(final.is_dir() and not final.is_symlink(),
                f"Unsafe existing output {final}")
        quarantine = root / f".{leaf}.invalid.{time.time_ns()}"
        os.replace(final, quarantine)

    stage.mkdir()
    masks = stage / "masks"
    masks.mkdir()
    for node, slots in outputs:
        node.base_path = str(masks) + os.sep

    sc.frame_set(frame, subframe=0.0)
    sc.camera = camera
    for obj in animated_foreign:
        obj.hide_render = True
    bpy.context.view_layer.update()

    require(sc.camera == camera, f"Camera changed at {frame}")
    leaks = [obj.name for obj in foreign if not obj.hide_render]
    require(not leaks, f"Foreign visibility at {frame}: {leaks[:12]}")

    # Animated visibility can be reevaluated at motion-blur subframes.
    # Require exclusion or a separately audited visibility policy.
    if r.use_motion_blur and animated_foreign:
        exposed = [
            obj.name for obj in animated_foreign
            if any(vl.objects.get(obj.name) is not None
                   for vl in enabled)
        ]
        require(not exposed,
                "Animated foreign objects remain in enabled layers "
                f"with motion blur: {exposed[:12]}. "
                "Exclude their shot collections or audit first.")

    beauty = stage / "beauty.png"
    r.filepath = str(beauty)
    t = time.monotonic()
    result = bpy.ops.render.render(write_still=True, scene=sc.name)
    require("FINISHED" in result, f"Render cancelled at {frame}")
    require(sc.camera == camera, f"Camera changed during {frame}")
    check_png(beauty, (width, height))

    files = [beauty]
    for prefix in mask_prefixes:
        candidates = [
            p for p in masks.glob(Path(prefix).name + "*.png")
            if p.is_file()
        ]
        require(len(candidates) == 1,
                f"Expected one output for {prefix} at {frame}, "
                f"got {len(candidates)}")
        check_png(candidates[0])
        files.append(candidates[0])

    write_json(stage / "complete.json", {
        "identity": identity,
        "frame": frame,
        "files": [file_record(stage, p) for p in files],
    })
    os.replace(stage, final)
    print(f"CR_DONE {shot} {frame} "
          f"{time.monotonic() - t:.1f}s", flush=True)

write_json(root / f"range_{first:04d}_{last:04d}.json", {
    "identity": identity,
    "first": first,
    "last": last,
    "count": last - first + 1,
    "status": "complete",
})
print(f"CR_ALL_DONE {shot} {first}-{last}", flush=True)
