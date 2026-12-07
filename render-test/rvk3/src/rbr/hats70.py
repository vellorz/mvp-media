# ===== G70 hat cards (gap thread 09:27Z/11:18Z, owner 08:49Z: our hats sat too low/cheap, copy Rick's hats exactly) =====
# Kinds with cast.json 'hatcard' draw no traced headwear (cast.py); a Rick hat card (gap-audit/kit/hatkit, recoloured per kind in
# /root/cc/tex/hatcards/hat_<kind>.png) rides the head pivot: width 0.82*w_D*HW, centre z 0.2535*HS + cy_D*HW (kit walk66/seq_walk.py),
# 2.5 cm in front of the head card. v1 is rigid on hp (the 2 f drag / +8 deg walk tilt of secondary.py is the next step).
import json as _j
_HM = _j.load(open('/root/cc/tex/hatcards/hats_meta.json'))
_CJ = _j.load(open('/root/cc/src/cast.json')); _CJ = _CJ.get('chars', _CJ)
_OVR = {'porkpie': dict(w=1.25, cy=0.40)}   # by hat card (out70: the customs officer moved to a police-cut captain cap): brim width in HW (absolute), card centre cy_D
_nh = 0; SEAT130 = 0.07
for ch in ALL:
    hc = _CJ.get(ch['kind'], {}).get('hatcard')
    if not hc: continue
    m = dict(_HM[hc]); HWm = L.HEADW * 0.82
    if hc in _OVR:   # the porkpie card stands in for Rick's boater (#05 t10.2): brim ~1.25 HW, sitting low on the brows
        o_ = _OVR[hc]; k_ = o_['w'] / (m['w_D'] * 0.82); m['w_D'] *= k_; m['h_D'] *= k_; m['cy_D'] = o_['cy']
    if hc not in _OVR: m['cy_D'] += SEAT130   # G130 (10 Rick heads): fitted hats' band 0.25-0.40 D under the head top, brim 0.10-0.15 D above the brows (rvk6s had 0.44 / 0.045 D)
    w = m['w_D'] * HWm; h = m['h_D'] * HWm
    img = f"/root/cc/tex/hatcards/hat_{ch['kind']}.png"
    hat = L.plane(ch['inst'] + '_hat70', (0, 0, 0), w, h, L.card_mat('hat70_' + ch['kind'], img, emit=L.HEAD_EMIT, base=L.HEAD_BASE, tint=False), coll=L.chr_coll(ch['shot']))
    hat.parent = ch['hp']; hat.location = (m['cx_D'] * HWm, -0.025, 0.2535 * L.HS + m['cy_D'] * HWm)
    hat['chr'] = ch['inst']; vis(hat, [tuple(ch['rng'])]); _nh += 1
print('HATS70', _nh)
