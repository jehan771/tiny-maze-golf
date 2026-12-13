import glob;n,=glob.glob('/input/*');q=open('/output'+n[6:-2]+'out','w');t=iter(open(n).read().split()[1:])
for R in t:
 w=int(next(t))+1;g='#'.join(map(next,[t]*int(R)))+'#'*w;s,e=map(g.find,'SE');v=f={s};d=0
 while f and{e}-f:d+=1;f={p+x for p in f for x in(1,w,-1,-w)if g[p+x]>'#'}-v;v|=f
 print(f and d or-1,file=q)