# grid.sh BLEND PREFIX PCT COLS FRAMES.. : prev.sh, then the strip is folded into rows
cd /home/user/j78; C=$4; B=$1; P=$2; Z=$3; shift 4; bash code/prev.sh $B $P $Z "$@" 2>/dev/null
python3 -c "
from PIL import Image;import math
n=$#;c=$C;m=Image.open('$P.jpg');w=m.width//n;o=Image.new('RGB',(w*c,m.height*math.ceil(n/c)))
for i in range(n): o.paste(m.crop((i*w,0,i*w+w,m.height)),((i%c)*w,(i//c)*m.height))
o.save('$P.jpg')"
