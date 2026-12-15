"""carfinish.py ID  -- apply Rick car Principled table (cars/rick_car_materials.json) after the calibration rounds.
Per material class: roughness (car paint .33 / coat .3 / coat rough .23 = mean of table paints; own hue kept), bare metal -> alloy_bright
(metal .9 / rough .26), plastic -> black_trim rough .48, rubber -> tyre rough .68, fabric -> upholstery rough .72, glass -> transmission .8 rough .09 ior 1.45.
Re-stylises with rough overrides, writes rick/<id>/ and rick/<id>__deep/ and patches glTF extensions (clearcoat / transmission)."""
import os,sys,json
W=os.environ['ALIB_WORK']; sys.path.insert(0,W+'/tools'); import stylise
T=json.load(open(os.environ.get('CAR_TABLE',W+'/cars_table.json')))
pa=[v for k,v in T['paint'].items() if k not in ('black_trim','tyre','alloy_dark','alloy_bright','chrome','antique_gold_wheel','upholstery','dashboard')]
mean=lambda k:sum(x[k] for x in pa)/len(pa)
PAINT=dict(rough=round(mean('roughness'),3),coat=round(mean('coat_weight'),3),coatr=round(mean('coat_roughness'),3))
CLS={'car paint':dict(rough=PAINT['rough'],coat=PAINT['coat'],coatr=PAINT['coatr']),
 'bare metal':dict(rough=T['paint']['alloy_bright']['roughness'],metal=T['paint']['alloy_bright']['metallic']),
 'plastic':dict(rough=T['paint']['black_trim']['roughness']),'rubber':dict(rough=T['paint']['tyre']['roughness']),
 'fabric':dict(rough=T['paint']['upholstery']['roughness']),
 'glass':dict(rough=T['glass']['front_side']['roughness'],trans=T['glass']['front_side']['transmission'],ior=T['glass']['front_side']['ior'])}
def patch(d,params):
    f=f'{d}/{os.path.basename(d).split("__")[0]}.gltf'; G=json.load(open(f)); ext=set(G.get('extensionsUsed',[]))
    for m in G['materials']:
        c=CLS.get(params['materials'].get(m['name'],{}).get('cls',params['default']['cls']));
        if not c: continue
        e=m.setdefault('extensions',{})
        if 'coat' in c: e['KHR_materials_clearcoat']={'clearcoatFactor':c['coat'],'clearcoatRoughnessFactor':c['coatr']}; ext.add('KHR_materials_clearcoat')
        if 'trans' in c:
            e['KHR_materials_transmission']={'transmissionFactor':c['trans']}; e['KHR_materials_ior']={'ior':c['ior']}; ext|={'KHR_materials_transmission','KHR_materials_ior'}
            m.get('pbrMetallicRoughness',{})['roughnessFactor']=c['rough']
        if 'metal' in c and 'metallicRoughnessTexture' not in m.get('pbrMetallicRoughness',{}): m.setdefault('pbrMetallicRoughness',{})['metallicFactor']=c['metal']
    G['extensionsUsed']=sorted(ext); json.dump(G,open(f,'w'))
def run(aid):
    pf=f'{W}/params/{aid}.json'; P=json.load(open(pf))
    for m,v in P['materials'].items():
        c=CLS.get(v.get('cls'))
        if c and v.get('cls')!='glass': v['rough']=c['rough']
    P['car_table']=PAINT; json.dump(P,open(pf,'w'),indent=1)
    d=stylise.run(aid,P); patch(d,P)
    d2=stylise.run(aid,P,variant='deep'); patch(d2,P)
    print('finished',aid,d,d2)
if __name__=='__main__': run(sys.argv[1])
