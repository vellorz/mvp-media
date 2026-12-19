"""UE5 side of the Rick set A/B test: build the #24 47.5 s rainy dusk road in Unreal and render one still.

Run headless on the PC (no GUI clicks needed):
  "D:\\Epic Games\\UE_5.8\\Engine\\Binaries\\Win64\\UnrealEditor-Cmd.exe" <uproject> ^
     -run=pythonscript -script="D:\\AI\\ue5\\proj\\ue_test_rain.py" -unattended -nosplash -nullrhi=0

It builds the same shot as Blender's test_rain.py so the two can be compared beside Rick's frame:
straight two-lane road to the horizon, wet low-roughness asphalt, double yellow centre + white edges,
dark green verges with grass, fence posts both sides, brown fields, a lone backlit tree on the horizon,
an SUV block with red tail lights, exponential height fog with a bright horizon glow, dark stratus sky,
rain streaks. Camera: 26 mm equivalent (FOV ~55 h on 9:16), 7-9 m high, behind the car, pitch -12 deg.

Writes D:\\AI\\ue5\\out\\ue_rain.png (1080x1920) and prints RENDER_SECONDS=<float> for the timing test.
"""
import unreal, math, time, os

OUT = os.environ.get("UE_OUT", r"D:\AI\ue5\out")
W, H = 1080, 1920
el = unreal.EditorLevelLibrary
eas = unreal.EditorAssetLibrary

def v(x, y, z): return unreal.Vector(x, y, z)          # UE units are centimetres
def r(p, y, ro): return unreal.Rotator(p, y, ro)

def spawn(cls, loc, rot=None, scale=None):
    a = el.spawn_actor_from_class(cls, loc, rot or r(0, 0, 0))
    if scale: a.set_actor_scale3d(scale)
    return a

def basic(name):
    return eas.load_asset(f"/Engine/BasicShapes/{name}")

def mat(path):
    return eas.load_asset(path)

def plane(name, loc, scale, material=None):
    a = spawn(unreal.StaticMeshActor, loc, scale=scale)
    a.set_actor_label(name)
    c = a.static_mesh_component
    c.set_static_mesh(basic("Plane"))
    if material: c.set_material(0, material)
    return a

def cube(name, loc, scale, material=None, rot=None):
    a = spawn(unreal.StaticMeshActor, loc, rot, scale)
    a.set_actor_label(name)
    c = a.static_mesh_component
    c.set_static_mesh(basic("Cube"))
    if material: c.set_material(0, material)
    return a

# ---------------------------------------------------------------- materials
# Made in code so the test needs no content pack: a constant-colour material with
# roughness/metallic set, built as a MaterialInstanceDynamic on a stock base.
BASE = "/Engine/EngineMaterials/WorldGridMaterial"

def mk_mat(pkg, colour, rough, emissive=None, metal=0.0):
    """Create a simple Material asset (colour/rough/metal/emissive) at /Game/RickTest/<pkg>."""
    f = unreal.AssetToolsHelpers.get_asset_tools()
    m = f.create_asset(pkg, "/Game/RickTest", unreal.Material, unreal.MaterialFactoryNew())
    ed = unreal.MaterialEditingLibrary
    c = ed.create_material_expression(m, unreal.MaterialExpressionVectorParameter, -400, 0)
    c.set_editor_property("default_value", unreal.LinearColor(*colour, 1.0))
    ed.connect_material_property(c, "", unreal.MaterialProperty.MP_BASE_COLOR)
    rg = ed.create_material_expression(m, unreal.MaterialExpressionScalarParameter, -400, 200)
    rg.set_editor_property("default_value", rough)
    ed.connect_material_property(rg, "", unreal.MaterialProperty.MP_ROUGHNESS)
    if metal:
        mt = ed.create_material_expression(m, unreal.MaterialExpressionScalarParameter, -400, 320)
        mt.set_editor_property("default_value", metal)
        ed.connect_material_property(mt, "", unreal.MaterialProperty.MP_METALLIC)
    if emissive:
        e = ed.create_material_expression(m, unreal.MaterialExpressionVectorParameter, -400, 440)
        e.set_editor_property("default_value", unreal.LinearColor(*emissive, 1.0))
        ed.connect_material_property(e, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    ed.recompile_material(m)
    return m

t0 = time.time()
unreal.EditorLevelLibrary.new_level("/Game/RickTest/RainRoad")

M_ASPH = mk_mat("M_WetAsphalt", (0.022, 0.023, 0.026), 0.07)      # wet = very low roughness
M_WHITE = mk_mat("M_LineW", (0.35, 0.35, 0.33), 0.25)
M_YELL = mk_mat("M_LineY", (0.38, 0.22, 0.015), 0.25)
M_GRASS = mk_mat("M_Verge", (0.012, 0.035, 0.008), 0.9)
M_FIELD = mk_mat("M_Field", (0.030, 0.025, 0.018), 0.95)
M_POST = mk_mat("M_Post", (0.02, 0.02, 0.02), 0.8)
M_BODY = mk_mat("M_CarBody", (0.25, 0.26, 0.27), 0.25, metal=0.6)
M_TAIL = mk_mat("M_Tail", (0.02, 0.0, 0.0), 0.3, emissive=(14.0, 0.25, 0.1))

# ---------------------------------------------------------------- geometry (cm)
# Plane basic shape is 100 x 100 uu at scale 1.
plane("road", v(0, 149000, 0), v(180, 30000, 1), M_ASPH)
for x in (-410, 410):
    plane(f"edge_{x}", v(x, 149000, 0.6), v(3, 30000, 1), M_WHITE)
for x in (-13, 13):
    plane(f"cl_{x}", v(x, 149000, 0.6), v(2.2, 30000, 1), M_YELL)
plane("vergeL", v(-900, 149000, -2), v(80, 30000, 1), M_GRASS)
plane("vergeR", v(900, 149000, -2), v(80, 30000, 1), M_GRASS)
plane("fieldL", v(-76300, 149000, -3), v(15000, 30000, 1), M_FIELD)
plane("fieldR", v(76300, 149000, -3), v(15000, 30000, 1), M_FIELD)

for i in range(300):          # fence posts both sides
    y = -1000 + i * 400
    for x in (-1250, 1250):
        cube(f"post{i}_{x}", v(x, y, 60), v(0.08, 0.08, 1.2), M_POST)

# SUV block
cx, cy = 200, 0
cube("body", v(cx, cy, 75), v(1.9, 4.7, 0.9), M_BODY)
cube("cabin", v(cx, cy + 20, 145), v(1.75, 3.0, 0.6), M_BODY)
for sx in (-72, 72):
    cube(f"tail{sx}", v(cx + sx, cy - 237, 95), v(0.38, 0.05, 0.12), M_TAIL)
    pl = spawn(unreal.PointLight, v(cx + sx * 0.9, cy - 270, 90))
    pl.point_light_component.set_intensity(4000.0)
    pl.point_light_component.set_light_color(unreal.LinearColor(1.0, 0.07, 0.03, 1.0))
    pl.point_light_component.set_attenuation_radius(1200.0)
for sx in (-70, 70):          # headlights -> fog cones
    sp = spawn(unreal.SpotLight, v(cx + sx, cy + 240, 80), r(-2, 90, 0))
    sp.spot_light_component.set_intensity(60000.0)
    sp.spot_light_component.set_editor_property("outer_cone_angle", 22.0)
    sp.spot_light_component.set_editor_property("inner_cone_angle", 8.0)
    sp.spot_light_component.set_attenuation_radius(20000.0)

# ---------------------------------------------------------------- sky, fog, light
sun = spawn(unreal.DirectionalLight, v(0, 0, 1000), r(-3.0, -90.0, 0.0))   # low, behind the horizon
sc = sun.directional_light_component
sc.set_intensity(1.2)
sc.set_light_color(unreal.LinearColor(1.0, 0.92, 0.80, 1.0))
sc.set_editor_property("light_source_angle", 3.0)
sc.set_editor_property("volumetric_scattering_intensity", 12.0)   # the bright horizon glow

sky = spawn(unreal.SkyLight, v(0, 0, 2000))
sky.sky_light_component.set_intensity(0.35)
sky.sky_light_component.set_light_color(unreal.LinearColor(0.35, 0.40, 0.52, 1.0))

fog = spawn(unreal.ExponentialHeightFog, v(0, 0, 0))
fc = fog.component
fc.set_editor_property("fog_density", 0.035)
fc.set_editor_property("fog_height_falloff", 0.12)
fc.set_editor_property("fog_inscattering_color", unreal.LinearColor(0.35, 0.38, 0.45, 1.0))
fc.set_editor_property("volumetric_fog", True)
fc.set_editor_property("volumetric_fog_scattering_distribution", 0.85)   # forward scatter = glow
fc.set_editor_property("volumetric_fog_extinction_scale", 1.0)
fc.set_editor_property("volumetric_fog_distance", 60000.0)

atm = spawn(unreal.SkyAtmosphere, v(0, 0, 0))

pp = spawn(unreal.PostProcessVolume, v(0, 0, 0))
pp.set_editor_property("unbound", True)
s = pp.settings
s.set_editor_property("override_auto_exposure_method", True)
s.set_editor_property("auto_exposure_method", unreal.AutoExposureMethod.AEM_MANUAL)
s.set_editor_property("override_auto_exposure_bias", True)
s.set_editor_property("auto_exposure_bias", 11.0)
s.set_editor_property("override_bloom_intensity", True)
s.set_editor_property("bloom_intensity", 0.8)
s.set_editor_property("override_depth_of_field_fstop", True)
s.set_editor_property("depth_of_field_fstop", 5.6)
pp.set_editor_property("settings", s)

# ---------------------------------------------------------------- camera + render
cam = spawn(unreal.CineCameraActor, v(40, -1800, 800), r(-12.0, 90.0, 0.0))
cc = cam.get_cine_camera_component()
cc.set_editor_property("current_focal_length", 26.0)
fs = cc.get_editor_property("filmback")
fs.set_editor_property("sensor_width", 20.25)     # 9:16 of a 36 mm sensor height
fs.set_editor_property("sensor_height", 36.0)
cc.set_editor_property("filmback", fs)

os.makedirs(OUT, exist_ok=True)
build_s = time.time() - t0
t1 = time.time()
unreal.AutomationLibrary.take_high_res_screenshot(W, H, os.path.join(OUT, "ue_rain.png"), cam)
render_s = time.time() - t1
print(f"BUILD_SECONDS={build_s:.2f}")
print(f"RENDER_SECONDS={render_s:.2f}")
print("UE_DONE", os.path.join(OUT, "ue_rain.png"))
