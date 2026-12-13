const $=id=>document.getElementById(id);
const groups=DATA_HERE;
let current=4, frame=265, timer=null, playback=null;
const audio=$('wave'), slider=$('scrub');
function setup(){
  for(let i of [1,2]){
    const row=document.createElement('div');
    const label=document.createElement('span');label.textContent='Line '+i;row.appendChild(label)
    groups.forEach((g,j)=>{
      if(g.line!==i)return;
      const b=document.createElement('button');b.textContent=g.letter;
      b.setAttribute('aria-label','Line '+i+', gesture '+g.index+', '+g.letter);
      b.onclick=()=>{halt();current=j;frame=g.hi;draw()};row.appendChild(b)
    });$('choices').appendChild(row)
  }
}
function halt(){
  clearInterval(timer);timer=null;$('run').textContent='Replay at ⅕ speed';
  clearInterval(playback);playback=null;audio.pause();$('listen').textContent='Hear this gesture'
}
function line(points,colour,width){
  return points.length>1?'<polyline points="'+points.map(d=>d.join(',')).join(' ')+'" fill="none" stroke="'+colour+'" stroke-width="'+width+'" stroke-linejoin="round" stroke-linecap="round"/>':'';
}
function draw(){
 const g=groups[current],a=g.lo,b=g.hi;
 document.querySelectorAll('#choices button').forEach((el,i)=>el.setAttribute('aria-pressed',String(i===current)))
 slider.min=a;slider.max=b;slider.value=frame;
 $('prev').disabled=frame===a;$('next').disabled=frame===b;
 $('limits').textContent='Line '+g.line+'  ·  '+g.letter+'  ·  frames '+a+'–'+b;
 const curves=g.paths[$('model').selectedIndex],pts=curves.flat();
 const xs=pts.map(p=>p[1]),ys=pts.map(p=>p[2]);
 const mid=v=>(Math.max(...v)+Math.min(...v))/2;
 const size=v=>Math.max(...v)-Math.min(...v);
 const scale=Math.min(273/size(xs),174/size(ys));
 const map=p=>[165+scale*(p[1]-mid(xs)),113+scale*(p[2]-mid(ys))];
 let svg='';
 for(const segment of curves){
   svg+=line(segment.map(map),'#d6dfdc',4)
   svg+=line(segment.filter(p=>p[0]<=frame).map(map),'#096f66',4)
   for(const p of segment){
     const [x,y]=map(p)
     svg+='<circle cx="'+x+'" cy="'+y+'" r="'+(p[0]===frame?6.3:1.9)+'" fill="'+(p[0]===frame?'#cb4a28':'#548e8b')+'"/>';
   }
 }
 $('path').innerHTML=svg;
 const [deg,amp,n,x,s]=g.readings[frame-a];
 const ruler=$('ruler');
 ruler.setAttribute('x1',x-470*s);ruler.setAttribute('y1',0);
 ruler.setAttribute('x2',x+260*s);ruler.setAttribute('y2',730);
 $('crossing').setAttribute('cx',x);
 $('stats').textContent='Tilt '+deg.toFixed(1)+'°  ·  Scratch '+amp.toFixed(2)+'  ·  '+n+' stripe samples';
 $('progress').textContent='Frame '+frame+'  ·  '+(frame/30).toFixed(2)+' s'+(pts.some(p=>p[0]===frame)?'':'  ·  gap');
}

$('model').onchange=draw;
slider.oninput=()=>{halt();frame=Number(slider.value);draw()};
$('prev').onclick=()=>{halt();frame=Math.max(frame-1,groups[current].lo);draw()};
$('next').onclick=()=>{halt();frame=Math.min(frame+1,groups[current].hi);draw()};
$('run').onclick=()=>{
 const running=timer!==null;halt();if(running)return;
 frame=groups[current].lo;draw();$('run').textContent='Pause';
 timer=setInterval(()=>{if(frame<groups[current].hi){frame++;draw()}else halt()},1000/6)
};
$('listen').onclick=()=>{
 const listening=playback!==null;halt();if(listening)return;
 const g=groups[current],from=Math.max(0,g.lo/30-.1),to=(g.hi+1)/30+.1;
 audio.currentTime=from;audio.play().catch(()=>{halt();$('listen').textContent='Audio unavailable'});
 $('listen').textContent='Stop audio';playback=setInterval(()=>{if(audio.currentTime>=to||audio.ended)halt()},10)
};
setup();draw();
