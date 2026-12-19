import bpy,sys,os,runpy
sys.path.insert(0,'/mnt/project-files/modern-vista-social/research/rick-style-spec/new-analysis-15-rick-sets/kit'); os.environ['PH_CACHE']='/home/user/kitcache'
import detailpass as DP
DP.run([("W_quay","concrete_pavers",(.30,.29,.27),1.5),("W_edge","concrete_floor_worn_001",(.25,.24,.22),1.0),
        ("W_hutroof","rusty_metal_02",(.08,.08,.09),0.8),("W_awning","weathered_planks",(.20,.12,.06),0.8),
        ("W_icetable","weathered_planks",(.15,.09,.05),0.8),("W_stallpost","dark_wooden_planks",(.08,.05,.03),0.6)],bevel=False)
