import sys,json
a=json.load(open(sys.argv[1]+'.json'))
for i in map(int,sys.argv[2:]):print(i,a[i])
