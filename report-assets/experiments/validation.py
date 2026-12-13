"""After-the-fact notebook comparison. All paths come from the earlier tune.py."""
from pathlib import Path
import sys
import numpy as np
import matplotlib.pyplot as plt
import cv2
from tune import letters,tune
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D

paper='#fffcf6'
text='#211e30'
mute='#605e6b'
teal='#056e68'
purple='#93245f'
def ink_regions(photo):
    b,g,r=cv2.split(cv2.imread(str(photo)).astype(np.int16))
    n, ids, info, ctrs=cv2.connectedComponentsWithStats(np.uint8((b-g>15)&(r-g>23)))
    selected=[i for i in range(1,n) if info[i,4]>250]
    # The line break is visible in the photo. Sort each line left to right.
    out=[]
    for line in (0,1):
        ix=sorted([i for i in selected if int(info[i,1]>=1870)==line],key=lambda i:info[i,0])
        print('Line',line+1, 'islands',len(ix))
        out.append([])
        for i in ix:
            x,y,w,h,area=info[i]
            v,u=np.nonzero(ids[y:y+h,x:x+w]==i)
            out[-1].append((u,-v))
    return out

def draw(photo):
    ink=ink_regions(photo)
    plt.rcParams.update({'font.family':'DejaVu Sans','text.color':text})
    fig=plt.figure(figsize=(12,7.25),dpi=152,facecolor=paper)
    fig.text(.04,.929,'Thirteen gestures beside thirteen marks',size=20,weight='bold')
    fig.text(.04,.873,'The first row in each pair uses the original motion estimate. The second plots the purple ink in the later photo.',size=11.6,color=mute)
    ax=fig.add_axes([.015,.072,.97,.77])
    ax.set_xlim(0,1200);ax.set_ylim(0,580);ax.set_aspect('equal',adjustable='box');ax.axis('off')
    estimate=tune()
    for j,(word,label) in enumerate(zip(letters,['tensor','geomety'])):
        yy=574-j*290
        ax.text(15,yy-15,f'LINE {j+1}',va='center',color=mute,size=10.3,weight='bold')
        ax.text(15,yy-86,'Motion',va='center',color=teal,weight='bold',size=13)
        ax.text(15,yy-207,'Ink',va='center',color=purple,weight='bold',size=13)
        assert len(word)==len(ink[j])
        for l,(segments,char,(p,q)) in enumerate(zip(word,label,ink[j])):
            cx=199+l*149
            caption=char+('?' if char=='s' else '')
            ax.text(cx,yy-15,caption,va='center',ha='center',fontsize=15,weight='bold')
            ax.plot([cx-75,cx-75],[yy-257,yy-4],c='#e0dbd7',lw=.8)
            paths=[estimate(np.arange(lo,hi+1)) for lo,hi in segments]
            u,v=np.hstack(paths)
            def centre(z):return (np.max(z)+np.min(z))/2
            m=min(112/max(np.ptp(u),1),93/max(np.ptp(v),1))
            for X,Y in paths:
                xx=cx+(X-centre(u))*m
                zz=yy-86+(Y-centre(v))*m
                ax.plot(xx,zz,c=teal,lw=2.4,solid_capstyle='round',solid_joinstyle='round')
                ax.scatter(xx[0],zz[0],c='#cf5639',s=18,zorder=10)
            sc=min(112/np.ptp(p),93/np.ptp(q))
            ax.scatter(cx+(p-centre(p))*sc,yy-207+(q-centre(q))*sc,color=purple,marker='o',s=max(.95,sc**2*1.45),linewidths=0)
        ax.plot([10,1180],[yy-145]*2,c='#e0dbd7',lw=.75)
        if j==0:ax.plot([10,1180],[yy-271]*2,c='#c0baba',lw=1)
    fig.text(.04,.04,'Each shape is centred and scaled to fit. Dots mark estimated starts. The s was uncertain in the original reading.',size=10.9,color=mute)
    fig.savefig('motion-and-ink.png')
if __name__=='__main__':
    draw(Path(sys.argv[1]) if len(sys.argv)>1 else Path('../notebook.jpg'))
