"""Compute alternate XY paths on the same frame windows for the offline reader."""
import json
from tune import np, letters, tune, get, XY, e, sfix, n, sc, x, xfix
methods=[tune(),tune(1,.7,0),tune(.95,.8,.4),tune(1.12,1.2,.34)]
def fixed(rows):
    return lambda k:np.stack(rows)[:,k]
methods.extend(fixed(rows) for rows in [get(650),get(800),get(950),XY(1030,500)])
groups=[]
for line,word in enumerate(letters):
    for index,segments in enumerate(word):
        a,b=segments[0][0],segments[-1][1]
        samples=[]
        for fr in range(a,b+1):
            samples.append([round(np.degrees(np.arctan(sfix[fr])),2),round(e[3,fr],3),int(n[fr]),round(float(x[fr]),2),float(sfix[fr])])
        paths=[]
        for method in methods:
            curves=[]
            for lo,hi in segments:
                p,q=method(np.arange(lo,hi+1))
                curves.append([[i,round(float(u),3),round(float(-v),3)] for i,u,v in zip(range(lo,hi+1),p,q)])
            paths.append(curves)
        groups.append(dict(line=line+1,index=index+1,letter=['tensor','geomety'][line][index]+('?' if line==0 and index==3 else ''),lo=a,hi=b,readings=samples,paths=paths))
with open('replay.json','w') as file:
    json.dump(groups,file,separators=(',',':'),allow_nan=False)
