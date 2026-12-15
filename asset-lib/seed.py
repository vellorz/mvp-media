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
# batch 2 (Dec 14 ~22:45Z): furniture, harbour, interiors, plants, street
S.update({'wooden_barrels_01':('barrel',W,{}),'Barrel_01':('barrel',W,{}),'Barrel_02':('barrel',W,{}),'cardboard_box_01':('crate','paper',{}),
'wooden_picnic_table':('table',W,{}),'WoodenChair_01':('chair',W,{}),'WoodenTable_01':('table',W,{}),'ArmChair_01':('armchair','fabric',{}),
'Sofa_01':('sofa','fabric',{}),'Rockingchair_01':('chair',W,{}),'CoffeeTable_01':('table',W,{}),'Shelf_01':('shelf',W,{}),
'vintage_cabinet_01':('cabinet',W,{'vintage_cabinet_01_glass':G}),'painted_wooden_shelves':('shelf',P,{}),'painted_wooden_chair_02':('chair',P,{}),
'painted_wooden_cabinet_02':('cabinet',P,{}),'wooden_display_shelves_01':('shelf',W,{}),
'standing_chalkboard_01':('sign board',W,{'standing_chalkboard_01_board':'trim'}),'modular_wooden_pier':('pier',W,{}),
'life_jacket':('harbour prop','fabric',{}),'lateral_sea_marker':('harbour prop',PM,{}),'Television_01':('monitor',P,{}),
'CashRegister_01':('shop counter prop',PM,{'CashRegister_01_glass':G}),'wall_clock':('clock',P,{'wall_clock_glass':G}),
'Lantern_01':('lantern',BM,{'Lantern_01_glass':G}),'tea_set_01':('dishes','plastic',{}),'potted_plant_04':('potted plant',F,{}),
'planter_box_01':('planter',W,{}),'shrub_01':('shrub',F,{}),'shrub_02':('shrub',F,{}),
'fir_sapling_medium':('tree',T,{'fir_sapling_medium_twigs':F}),'island_tree_01':('tree',T,{'island_tree_01_leaves':F}),
'tree_stump_02':('tree',T,{}),'wooden_broom':('tool',W,{'wooden_broom_bristles':'trim'}),'watering_can_metal_01':('jar',PM,{}),
'Chandelier_01':('lantern',BM,{'lamps_classic_chandelier_1':G}),
'hanging_picture_frame_01':('wall frame',P,{'hanging_picture_frame_01_glass':G,'hanging_picture_frame_01_artwork':'trim'}),
'rubber_boots':('boots','rubber',{}),'metal_jerrycan_green':('jar',PM,{}),'propane_tank':('street prop',PM,{}),
'utility_box_01':('street prop',PM,{}),'wooden_bowl_01':('dishes',W,{}),'rock_moss_set_01':('rock','stone',{}),
'sofa_02':('sofa','fabric',{}),'side_table_01':('table',W,{}),'rollershutter_door':('door',PM,{'rollershutter_door_graffiti':'trim'}),
'modular_street_seating':('bench',W,{'modular_street_seating_supports':PM,'modular_street_seating_connectors':PM,'modular_street_seating_armrests':PM})})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# batch 2 fixes after first pass: black/white painted furniture is painted, not raw wood; potted plant one mixed material -> untouched
S.update({'CoffeeTable_01':('table',P,{}),'Shelf_01':('shelf',P,{}),'potted_plant_04':('potted plant','trim',{}),
'modular_wooden_pier':('pier',W,{'modular_wooden_pier_poles.001':T})})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# shrub_01/02 dropped: scattered multi-plant sets (unmeasurable at look-dev scale), shrub_02 = dry twigs, not Rick foliage
for k in ('shrub_01','shrub_02'): S.pop(k,None)
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# own-built batch 2 (Dec 14 ~23:45Z): fences, market stall, signpost, sack, hay
OWN2={'picket_fence_2m':('fence',W,{}),'rail_fence_3m':('fence',W,{}),'market_stall':('market stall',W,{'ob_stripe_red':'red paint','ob_cream':'trim'}),
'signpost':('sign board',W,{'ob_signpaint':'paper'}),'grain_sack':('sack','canvas',{'ob_rope':'trim'}),'hay_bale':('hay','raw wood',{'ob_rope':'trim'})}
S.update({k:v+('own-built',) for k,v in OWN2.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
S.update({'Barrel_02':('barrel','plastic',{})})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
S.update({'Barrel_01':('barrel',PM,{})})   # red oil drum, NOT wood (hue pull had turned it ochre; sets harbour blind Dec 15)
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# class check on raw renders (Dec 15): fixes
S.update({'Television_01':('monitor','plastic',{}),'wall_clock':('clock','plastic',{'wall_clock_glass':G}),'watering_can_metal_01':('jar',BM,{}),'sofa_02':('sofa','leather',{})})
S.pop('wooden_barrels_01',None)   # scattered set, unmeasurable
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
S.update({'horse_statue_01':('statue','stone',{'horse_statue_01_base':'stone'}),'cement_bag':('sack','paper',{})})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# batch 3 (Dec 15 ~02Z): living room / print shop interior props, classes checked on raw renders first
S.update({'ClassicNightstand_01':('cabinet',P,{}),'GreenChair_01':('armchair','leather',{}),'Ottoman_01':('stool','leather',{}),
'coffee_table_round_01':('table',PM,{}),'painted_wooden_nightstand':('cabinet',P,{}),'vintage_wooden_drawer_01':('cabinet',W,{}),
'painted_wooden_stool':('stool',P,{}),'fancy_picture_frame_01':('wall frame',BM,{'fancy_picture_frame_01_canvas':'trim'}),
'standing_picture_frame_01':('wall frame',P,{'standing_picture_frame_01_glass':G,'standing_picture_frame_01_artwork':'trim'}),
'ornate_mirror_01':('wall frame',BM,{}),'ceramic_vase_01':('vase','plastic',{}),'ceramic_vase_03':('vase','plastic',{}),
'antique_ceramic_vase_01':('vase','plastic',{}),'brass_vase_01':('vase',BM,{}),'throw_pillows_01':('cushion','fabric',{}),
'alarm_clock_01':('clock',PM,{'alarm_clock_01_Glass':G}),'desk_lamp_arm_01':('lamp',PM,{'desk_lamp_arm_01_light':G}),
'pot_enamel_01':('pot',PM,{}),'wooden_cutting_board':('dishes',W,{}),'clipboard':('paper prop',W,{}),'vintage_stapler':('office prop',PM,{}),
'food_apple_01':('food','plastic',{}),'carved_wooden_plate':('dishes',W,{}),'wooden_bowl_02':('dishes',W,{}),
'chess_set':('game',P,{'chess_set_pieces_white':'plastic','chess_set_pieces_black':'plastic'}),'spinning_wheel_01':('tool',W,{})})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)

# Fab cars from the PC job (mvp-media 9cab35fb), classes set on the PC
S.update({'fab_taxi': ['car', 'car paint', {'Car_detail': 'bare metal', 'Car_number': 'plastic', 'Car_LightForward': 'glass', 'Car_backLight': 'glass', 'Car_stopLight': 'glass', 'Car_Turnlight_L': 'glass', 'Car_Turnlight_R': 'glass', 'Glass': 'glass', 'Car_base_color': 'car paint', 'Car_taxi': 'car paint'}], 'fab_police': ['car', 'car paint', {'Car_detail': 'bare metal', 'Car_number': 'plastic', 'Car_LightForward': 'glass', 'Car_backLight': 'glass', 'Car_stopLight': 'glass', 'Car_Turnlight_L': 'glass', 'Car_Turnlight_R': 'glass', 'Glass': 'glass', 'Car_police': 'car paint', 'Police_light_blue': 'glass', 'Police_light_red': 'glass', 'Police_light_Deteail': 'plastic', 'Police_searchLight': 'glass'}], 'fab_classic': ['car', 'car paint', {'Car_detail': 'bare metal', 'Car_number': 'plastic', 'Car_LightForward': 'glass', 'Car_backLight': 'glass', 'Car_stopLight': 'glass', 'Car_Turnlight_L': 'glass', 'Car_Turnlight_R': 'glass', 'Glass': 'glass', 'Car_base_color': 'car paint'}], 'fab_overland': ['car', 'car paint', {'body_paint': 'car paint', 'body_primary': 'car paint', 'glass': 'glass', 'Int_display': 'glass', 'interior': 'fabric', 'lights': 'glass', 'wheel_mat_3': 'bare metal'}], 'fab_police_ew': ['car', 'car paint', {}], 'fab_aligned': ['car', 'car paint', {'sedan_car_body_1': 'car paint', 'sedan_car_body_2': 'car paint', 'sedan_car_body_3': 'car paint', 'sedan_car_wheel_lb_1': 'rubber', 'sedan_car_wheel_lb_2': 'bare metal', 'sedan_car_wheel_lf_1': 'rubber', 'sedan_car_wheel_lf_2': 'bare metal', 'sedan_car_wheel_rb_1': 'rubber', 'sedan_car_wheel_rb_2': 'bare metal', 'sedan_car_wheel_rf_1': 'rubber', 'sedan_car_wheel_rf_2': 'bare metal'}], 'fab_coupe': ['car', 'car paint', {'black-metal': 'plastic', 'car-body': 'car paint', 'front-grille-texture': 'plastic', 'Glass_-_Clear': 'glass', 'Glass_-_Clear_-_Bumps': 'glass', 'Glass_-_Clear_-_Ridged': 'glass', 'Glass_-_Clear_-_Ridged_-_UV': 'glass', 'Glass_-_Red': 'glass', 'Glass_-_Red_-_Rough': 'glass', 'Glass_ext': 'glass', 'Glass_ext-tinted': 'glass', 'interior': 'fabric', 'mechanics': 'bare metal', 'media': 'glass', 'mirror': 'bare metal', 'Rubber_-_Black': 'rubber', 'tire-low.001': 'rubber', 'wheel-brake-disc': 'bare metal', 'wipers': 'rubber'}]})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# own-built batch 3 (Dec 15 ~04Z, INFERRED designs for pilot print shop S09/S10 + street/postman S11)
OWN3={'type_case':('cabinet',W,{'ob_wood_dark':'trim','ob_gold':'trim'}),'paper_reams':('paper prop','paper',{'ob_rope':'trim','ob_ink':'trim','ob_ream':'paper'}),
'ink_tins':('jar','bare metal',{'ob_wood':W,'ob_lid_red':'red paint','ob_lid_blue':'trim','ob_lid_black':'trim'}),
'post_box':('street prop','red paint',{'ob_base_black':'trim','ob_gold':'trim'}),
'newspaper_stand':('shelf',W,{'ob_paper':'paper','ob_ink':'trim','ob_signpaint':'paper'}),
'city_bicycle':('street prop',PM,{'ob_base_black':'trim','ob_iron':'trim'})}
S.update({k:v+('own-built',) for k,v in OWN3.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# own-built batch 4 (Dec 15 ~04:30Z): varied book spines (sets tell "uniform book spines"), INFERRED palette
OWN4={'book_row':('books','fabric',{'ob_titleband':'trim'}),'book_row_b':('books','fabric',{'ob_titleband':'trim'}),'book_stack':('books','fabric',{'ob_titleband':'trim'})}
S.update({k:v+('own-built',) for k,v in OWN4.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# own-built batch 5 (Dec 15 ~21Z): Rick ships from AG T135 census (banded hulls, cream matte sails, sparse thick stays)
OWN5={'rick_galleon':('ship','painted wood',{'ob_hull_charcoal':'trim','ob_hull_terracotta':'painted wood','ob_trim_gold':'trim','ob_wood':W,'ob_wood_dark':'trim','ob_sail_cream':'canvas','ob_rope':'trim'}),
'rick_rowboat':('boat','painted wood',{'ob_hull_charcoal':'trim','ob_hull_terracotta':'painted wood','ob_trim_white':'trim','ob_wood':W})}
S.update({k:v+('own-built',) for k,v in OWN5.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
# own-built batch 6 (Dec 15 ~21Z): bold HELD props for generator keyframes (grip_* empties = hand contact points)
OWN6={'letter_bundle':('paper prop','paper',{'ob_envelope':'paper','ob_string_red':'red paint','ob_stamp_blue':'trim'}),
'folded_newspaper':('paper prop','paper',{'ob_newsprint':'paper','ob_ink':'trim','ob_photo_grey':'trim'}),
'held_book_open':('books','fabric',{'ob_ream':'paper','ob_ink':'trim'}),'hand_lantern':('lantern','dark metal',{'ob_glow':'trim','ob_iron_black':'trim'}),
'candelabra_bold':('candle','bare metal',{'ob_candle':'trim','ob_flame':'trim','ob_gold':'trim'}),
'catalogue_booklet':('paper prop','paper',{'ob_cover_cream':'paper','ob_red':'red paint','ob_stamp_blue':'trim','ob_ink':'trim'}),
'catalogue_open':('paper prop','paper',{'ob_cover_cream':'paper','ob_red':'red paint','ob_ink':'trim'}),
'printed_sheet':('paper prop','paper',{'ob_newsprint':'paper','ob_ink':'trim','ob_red':'red paint'})}
S.update({k:v+('own-built',) for k,v in OWN6.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
OWN7={'rick_galleon_v2':('ship','painted wood',{'ob_hull_charcoal_pl':'trim','ob_hull_terracotta_pl':'painted wood','ob_trim_gold':'trim','ob_wood_pl':W,'ob_wood_dark':'trim','ob_sail_cream_seam':'canvas','ob_sail_reef':'trim','ob_rope':'trim','ob_window_dark':'trim','ob_lantern_glow':'trim'})}
S.update({k:v+('own-built',) for k,v in OWN7.items()})
json.dump(S,open('/home/user/alib/seed_classes.json','w'),indent=0)
