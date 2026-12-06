import sys, os; sys.path.insert(0,'/root/cc/src'); os.chdir('/root/cc/src')
import cast
B={'angry_squint','squint','happy','open_smile','shock','wink_grin','side_eye','whistle'}
n_=0
for n,c in cast.C.items():
    for fk in c['faces']:
        if fk.split('@')[0] in B:
            cast.head(n,fk).save(f'{cast.T}{n}_h_{fk}.png'); n_+=1
print('REGEN',n_)
