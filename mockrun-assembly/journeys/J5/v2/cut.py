import bpy,sys; sys.path.insert(0,'/home/user/w/08p9yu/rick-set-look'); import rick_props as P
bpy.ops.wm.open_mainfile(filepath='t20s.blend'); O=bpy.data.objects
lk=[O[n] for n in('BOX_lock_face','S2_ironbox_padlock','BOX_shackle')]; key=[O[n] for n in('BOX_key_m','BOX_key_m_bow','BOX_key_m_bit')]
fx=[o for o in O if o.name in('S2_vault_table','BOX_front2','BOX_lid2','BOX_hasp_leaf','BOX_corner1')]
r=P.cuts(key,lk+fx,range(1435,1452)); print('CUT key',{f:sorted(set(b for a,b in v)) for f,v in r.items()}); r=P.cuts(lk,fx,range(1426,1452)); print('CUT lock',{f:sorted(set(v)) for f,v in r.items()})
