import json,glob,re
W=re.compile(r'\w+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()]
p=glob.glob('/input/*')[0]
a,o,h,s=json.load(open(p)).values()
g={w.lower()for w in W(s)if w[2:]}
b=[l[6:]for l in h if l[0]>'c'and{*map(str.lower,W(l[6:]))}&g]
t=f"{a}, {'yay hug nap safe vent hype friend game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(o)]}! "+' '.join(sum(map(N,b),[]))
c=[l[11:]for l in h if l[0]<'u']
if c and W(t.lower())==W(c[-1].lower()):t+=' again'
open(f'/output/{p[7:-3]}.out','w').write(json.dumps({'reply':t,'remember':N(s)}))
