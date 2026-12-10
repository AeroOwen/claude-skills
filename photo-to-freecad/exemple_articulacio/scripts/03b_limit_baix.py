exec(open('@@WORK@@/03_lib.py').read())
dn=first(-1,maxa=60,step=2); print("dir- limit",round(dn,2))
i,c,m=summ(check(dn-0.5)); print("hit at",i)
setang(0)
