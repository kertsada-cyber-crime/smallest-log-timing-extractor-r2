import os,re
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(I)[0]
open(I[:-5]+'output/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\\d+)ms',open(I+'/'+f).read())))))