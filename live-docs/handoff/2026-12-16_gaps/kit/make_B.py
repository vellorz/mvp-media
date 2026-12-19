import bpy,sys
sys.path.insert(0,'/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-15-rick-sets/kit')
import os; os.environ['PH_CACHE']='/home/user/kitcache'
import detailpass as DP
# 1) no ink on sets (owner card Dec 14 / 650-657): hide ink shells of set meshes (W_ L_ Y_ r100 prefixes), never character ink
hid=0
for o in bpy.data.objects:
    if o.name.endswith('_ink') and o.name[:2] in ('W_','L_','Y_'):
        o.hide_render=True; hid+=1
print('INK_HIDDEN',hid)
# 2) detail pass on S04/S06/S08 harbour blocks
DP.run([("W_quay","concrete_pavers",(.30,.29,.27),1.5),("W_edge","concrete_floor_worn_001",(.25,.24,.22),1.0),
        ("W_hutroof","rusty_metal_02",(.08,.08,.09),0.8),("W_hut","white_planks_clean",(.42,.03,.02),0.7),
        ("W_bar","painted_concrete",(.55,.55,.52),0.5),("W_awning","weathered_planks",(.20,.12,.06),0.8),
        ("W_icetable","weathered_planks",(.15,.09,.05),0.8),("W_stallpost","dark_wooden_planks",(.08,.05,.03),0.6)])
bpy.ops.wm.save_as_mainfile(filepath='/tmp/day_B.blend')
