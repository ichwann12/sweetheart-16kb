import json,os,re
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
M={'hap':'yay','sad':'sorry','tir':'rest','anx':'breathe','ang':'vent','exc':'thrilling','lon':'company','bor':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
n,m,h,s=json.load(open(I+'/'+f,'rb')).values()
w={x.lower()for x in W(s)if len(x)>2}
r=[]
for x in h:
 if x[0]=='u'and{x.lower()for x in W(x[6:])if len(x)>2}&w:r+=N(x[6:])
p=f"{n}, {M[m[:3]]}! "+(f"{', '.join(r)} here."if r else"I'm here.")
c=[x[11:]for x in h if x[0]=='c']
if c and W(p.lower())==W(c[-1].lower()):p+=' again'
e=list(dict.fromkeys(N(s)))[:10]
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e})+'\n')
