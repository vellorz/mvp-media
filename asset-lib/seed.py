import json
W='raw wood';P='painted wood';PM='painted metal';BM='bare metal';G='glass';F='foliage';T='tree trunk'
S={ # id: (rick class, default material class, {material: class})
'barrel_03':('barrel',PM,{}),'wine_barrel_01':('barrel',W,{}),
'wooden_crate_01':('crate',W,{}),'wooden_crate_02':('crate',W,{}),'old_military_crate':('crate',P,{}),
'treasure_chest':('chest',W,{}),'vintage_suitcase':('chest','leather',{}),'wooden_bucket_01':('washtub',W,{}),
'wicker_basket_01':('basket',W,{}),'wooden_ladder':('ladder',W,{}),'wooden_lantern_01':('lantern',W,{'wooden_lantern_01_glass':G}),
'vintage_oil_lamp':('lantern',BM,{'vintage_oil_lamp_glass':G,'vintage_oil_lamp_flame':G}),
'street_lamp_01':('lamp post',PM,{'street_lamp_01_glass':G,'street_lamp_01_bulb':G}),'street_lamp_02':('lamp post',PM,{'street_lamp_02_glass':G,'street_lamp_02_bulb':G}),
'fire_hydrant':('street prop',PM,{}),'tool_cart':('tool rack',PM,{}),'metal_tool_chest':('chest',PM,{}),'hand_truck':('cart',PM,{}),
'wooden_axe':('tool',W,{}),'jug_01':('jar','plastic',{}),'brass_pot_01':('pot',BM,{}),'wine_bottles_01':('bottle',G,{}),
'mantel_clock_01':('clock',P,{'mantel_clock_01_glass':G}),'vintage_radio_transceiver':('radio',PM,{}),
'painted_wooden_chair_01':('chair',P,{}),'dining_chair_02':('chair','leather',{}),'painted_wooden_table':('table',P,{}),
'round_wooden_table_01':('table',W,{}),'metal_office_desk':('desk',PM,{}),'painted_wooden_bench':('bench',P,{}),
'painted_wooden_cabinet':('cabinet',P,{}),'painted_wooden_sofa':('sofa',P,{}),'wooden_stool_01':('stool',W,{}),
'old_bed_frame':('bed',PM,{}),'wooden_bookshelf_worn':('shelf',W,{}),'vintage_grandfather_clock_01':('clock',P,{'vintage_grandfather_clock_01_glass':G}),
'large_castle_door':('door',W,{}),
'jacaranda_tree':('tree',T,{'jacaranda_tree_leaves':F}),'island_tree_02':('tree',T,{'island_tree_02_leaves':F}),
'fir_tree_01':('tree',T,{'fir_tree_01_twig':F}),'pine_tree_01':('tree',T,{'pine_tree_01_twig':F}),'tree_small_02':('tree',T,{'tree_small_02_leaves':F}),
}
S.update({'cement_bag':('sack','fabric',{}),'rusted_spade_01':('tool',PM,{}),'large_iron_gate':('gate',PM,{}),
'potted_plant_01':('potted plant','plastic',{'potted_plant_01_leaves':F}),'potted_plant_02':('potted plant','plastic',{'potted_plant_02_leaves':F}),
'planter_pot_clay':('pot','plastic',{}),'television_02':('monitor','plastic',{}),'brass_candleholders':('candle',BM,{'brass_candleholders_flame':G,'brass_candleholders_candles':'paper'}),
'book_encyclopedia_set_01':('books','leather',{'book_encyclopedia_set_01_paper':'paper'}),'cannon_01':('cannon',PM,{}),
'kite_shield':('armor stand',P,{'kite_shield_clamps_and_trim':BM}),'tree_stump_01':('tree',T,{}),'boulder_01':('rock','stone',{}),
'wooden_military_crate':('crate',P,{}),'metal_jerrycan':('jar',PM,{}),'metal_trash_can':('street prop',PM,{}),'old_tyre':('tire','rubber',{}),
'lifebuoy':('harbour prop','plastic',{}),'ocean_buoy':('harbour prop',PM,{}),'wooden_ladder_02':('ladder',W,{}),'horse_statue_01':('statue','bare metal',{'horse_statue_01_base':'stone'}),
'plastic_crate_01':('crate','plastic',{}),'wooden_bucket_02':('washtub',W,{}),'wicker_basket_02':('basket',W,{}),
'lantern_chandelier_01':('lantern',BM,{'lantern_chandelier_01_glass':G,'lantern_chandelier_01_lamp':G}),
'vintage_telephone_wall_clock':('phone',P,{'vintage_telephone_wall_clock_glass':G}),'hanging_industrial_lamp':('lantern',PM,{'hanging_industrial_lamp_glass':G}),
'wooden_candlestick':('candle',W,{}),'small_oil_can_01':('jar',PM,{})})
OWN={'handcart':('cart',W,{'ob_iron':'iron'}),'ridge_tent':('tent','canvas',{'ob_trim':'trim','ob_bamboo':'trim','ob_dark':'trim','ob_rope':'trim'}),'banner_hanging':('banner','fabric',{'ob_gold':'trim','ob_iron':'iron','ob_cream':'trim'}),'minecart':('minecart','red paint',{'ob_iron':'iron','ob_wood_dark':'trim'}),'rail_track_4m':('rail track',W,{'ob_rail':'iron','ob_tie':W})}
S.update({k:v+('own-built',) for k,v in OWN.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
