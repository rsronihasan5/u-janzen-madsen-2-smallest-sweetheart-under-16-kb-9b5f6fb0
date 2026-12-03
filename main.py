import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
w=re.compile(r'\w+').findall
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f,'rb'))
m=d['message']
g={x.lower()for x in w(m)if len(x)>2}
r=[]
for h in d['history']:
 if h[0]=='u'and any(x.lower()in g for x in w(h[6:])if len(x)>2):r+=[x for x in n(h[6:])if x not in r]
s=d['name']+', '+M[d['mood']]+'! '+('i recall '+' and '.join(r)+' 'if r else'')+'i am here'
os.makedirs('/output',0o777,1)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':[*dict.fromkeys(n(m))]}))
