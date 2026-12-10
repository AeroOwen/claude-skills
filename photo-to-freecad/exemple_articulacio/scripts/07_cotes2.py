exec(open('@@WORK@@/06_cotes.py').read().split("R=[]")[0])
cnt[0]=6
R=[dim(p1,top,"DistanceX",(21.19,21,10.3),(-6.81,21,10.3),"%.1f (der.)"),
   dim(p1,top,"DistanceX",(-29.1,-6.23,21.6),(-19.6,-6.23,21.6),"m %.1f DIN 935"),
   dim(p1,top,"DistanceX",(18,-6.23,21.6),(23.3,-6.23,21.6),"k %.1f DIN 933")]
doc.recompute(); print([r.Name if r else None for r in R])

doc.removeObject("Cota9"); doc.recompute()
