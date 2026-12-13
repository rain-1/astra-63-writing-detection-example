from tune import *
import matplotlib as mpl
mpl.rcParams.update({'font.family':'DejaVu Sans','text.color':'#252137','axes.facecolor':'#FFFEFA','figure.facecolor':'#FFFEFA'})
letters[0][3]=[(225,244)]
letters[0][5]=[(282,306)]
fig=plt.figure(figsize=(13,7.35),dpi=155)
fig.text(.055,.912,'Reading the pen movement',size=21,weight='bold')
fig.text(.055,.86,'The tip is out of view during writing. The letters below are my guesses from the motion and sound.',size=12,color='#635F70')
fig.text(.055,.80,'━   Angle of the barrel from vertical',size=11,color='#702974',weight='bold')
fig.text(.407,.80,'▥   Scratching sound',size=11,color='#10746C',weight='bold')
fig.text(.915,.80,'Time in seconds',size=10,color='#635F70',ha='right')
for j,(line,labels) in enumerate(zip(letters,['tensor','geomety'])):
 ax=fig.add_axes([.066,.52-.34*j,.867,.255])
 lo,hi=[(121,313),(325,582)][j]
 ax.set_xlim(lo/30,hi/30);ax.set_ylim(-1.4,1.95)
 for let,letter in zip(line,labels):
  a,b=let[0][0],let[-1][-1]
  cy='#F0EBF4' if letter in 'eo' else '#F4F2EC'
  ax.axvspan((a-.3)/30,(b+.8)/30,ymin=.05,ymax=.74,facecolor=cy,edgecolor='none')
  ax.text((a+b)/60,1.48,letter+('?' if letter=='s' else ''),ha='center',va='center',weight='bold',size=16,color='#302640')
 k=np.arange(lo,min(hi,573))
 s0=np.rad2deg(np.arctan(sfix))
 ax.plot(k/30,(s0[k]-20)/12,color='#702974',lw=2.15,solid_capstyle='round')
 k=np.arange(lo,hi)
 v=np.clip((np.maximum(0,e[3,k]-.16))**.6/2.7,0,1)
 ax.bar(k/30,v,bottom=-1.23,color='#209186',width=.028)
 for w in [20,26,32]:
  ax.text(lo/30-.035,(w-20)/12,str(w)+'°',size=9,ha='right',va='center',color='#635F70')
  ax.axhline((w-20)/12,color='#E3DDE4',lw=.6,zorder=.35)
 ax.axhline(-1.23,color='#C5C1BE',lw=.65)
 for sp in ax.spines.values():sp.set_visible(False)
 ax.set_yticks([])
 ax.set_xticks(np.arange(np.ceil(lo/30),np.ceil(hi/30)))
 ax.tick_params(axis='x',length=0,labelsize=10,colors='#635F70')
fig.text(.055,.062,'The two e loops on the second line resemble the first one. I couldn’t identify a separate r before the final y.',size=11,color='#534F61')
plt.savefig('motion.png')
