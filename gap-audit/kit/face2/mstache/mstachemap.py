"""mstachemap (faces thread, Dec 14 2026, Reykjavik v8 S12 f870 note): on moustache wearers, wide-mouth keys run INTO the moustache
(grin, wink_grin, beam_open, manic_grin, talk_D, cry_laugh: mouth line merges with the handlebar = muddle). Rick keeps the mouth
clearly BELOW the moustache (#23 t45 top-hat man). Until fh16 places these, the card files of those keys are replaced by the
nearest approved clean key (same angle suffix), so every build picks the clean drawing automatically.
    python3 mstachemap.py CARDDIR [kinds=guestM]"""
import os, sys, glob, shutil
MAP = {'grin': 'smile', 'wink_grin': 'wink', 'beam_open': 'laugh', 'manic_grin': 'cheesy_grin', 'talk_D': 'talk_o', 'cry_laugh': 'laugh'}

def apply(d, kinds=('guestM',)):
    n = 0
    for k in kinds:
        for src_key, dst_key in MAP.items():
            for f in glob.glob(os.path.join(d, f'{k}_h_{src_key}*.png')):
                suf = os.path.basename(f)[len(f'{k}_h_{src_key}'):]
                if not (suf == '.png' or suf.startswith('@') or suf.startswith('~')): continue   # exact key only (not 'grin_closed_teeth')
                g = os.path.join(d, f'{k}_h_{dst_key}{suf}')
                if os.path.exists(g): shutil.copyfile(g, f); n += 1
    print('MSTACHEMAP', n); return n

if __name__ == '__main__':
    apply(sys.argv[1], tuple(sys.argv[2].split(',')) if len(sys.argv) > 2 else ('guestM',))
