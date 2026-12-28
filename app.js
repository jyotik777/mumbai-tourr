const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,ease=t=>t*t*(3-2*t);

$('#a1').innerHTML=scene1();$('#a2').innerHTML=scene2();$('#a4').innerHTML=scene4();$('#a5').innerHTML=scene5();
$('#h1').innerHTML=heroSit;$('#h2').innerHTML=heroFly;$('#h4').innerHTML=heroBack('#8fb7ff');$('#h5').innerHTML=heroBack('#ff9a5c');
$('#strips').innerHTML=PLACES.map((p,i)=>`<button class="strip" type="button" data-i="${i}" aria-label="Open ${p.n}"><span class="in">${P[p.k]('s')}</span><b>${p.n}</b></button>`).join('');

/* traffic: two lanes in the street, a jam at the end */
const kinds=[[taxi,255],[bus,460],[auto,195]],lane=(ys,scale,order)=>{let x=0;return order.map(k=>{const o={x,y:ys-(k===1?258:k===0?122:126)*scale,k,s:scale};x+=kinds[k][1]*scale+70;return o})};
const L1=lane(850,.86,[0,2,1,0,0,2,1,0]),L2=lane(975,1.18,[1,0,2,0,1,0]);
const total=l=>{const e=l[l.length-1];return e.x+kinds[e.k][1]*e.s+70},W1=total(L1),W2=total(L2);
$('#cars').innerHTML=[...L1,...L2].map(c=>`<g>${kinds[c.k][0]}</g>`).join('');const carEls=[...$('#cars').children];
$('#papers').innerHTML=rep(16,i=>`<path d="M0 0l34-9 9 26-34 10z" fill="${i%4?PAPER:YEL}" stroke="${INK}" stroke-width="5"/>`);const paperEls=[...$('#papers').children];
$('#jam').innerHTML=[[772,.62,9],[858,.84,8],[985,1.15,6]].map(([y,s,n],r)=>{let x=-80-r*60;return rep(n+2,i=>{const k=[0,2,1,0,0,2][(i+r*2)%6],h=k===1?258:k===0?122:126,g=`<g class="jamcar" data-i="${i+r}" transform="translate(${x} ${y-h*s}) scale(${s})">${kinds[k][0]}</g>`;x+=kinds[k][1]*s+16;return g})}).join('');

/* time: everything in the city runs on T. Kaalman runs on R. */
let T=0,R=0,speed=1,held=false,last=0;
const birds=$$('.bird'),glows=$$('.glow'),flaps=$$('.flap'),wins=$$('#a4 .w').map(e=>[e,+e.dataset.r]),caps=$$('.t4 .cap').map(e=>[e,...e.dataset.at.split(',').map(Number)]),jam=$$('.jamcar').map(e=>[e,e.getAttribute('transform'),+e.dataset.i]);
const scenes=$$('.scene').map(e=>({e,id:e.id,par:[...e.querySelectorAll('[data-p]')].map(g=>[g,+g.dataset.p])}));
const xpar=$$('[data-x]').map(g=>[g,+g.dataset.x]),links=$$('nav a');
const progress=e=>{const r=e.getBoundingClientRect();return{p:clamp(-r.top/Math.max(1,r.height-innerHeight)),on:r.bottom>0&&r.top<innerHeight}};
const portrait=()=>innerWidth<=760||innerWidth<innerHeight;

const rain=$('#rain'),rc=rain.getContext('2d'),drops=Array.from({length:portrait()?110:220},()=>({x:Math.random(),y:Math.random(),l:.5+Math.random()}));
const fit=()=>{rain.width=innerWidth;rain.height=innerHeight};addEventListener('resize',fit);fit();
let mx=0,my=0;addEventListener('pointermove',e=>{if(e.pointerType==='mouse'){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5}});

function draw(){
  const breathe=Math.sin(R*1.7),lit=.65+.35*Math.sin(R*3)+(held?.4:0);
  for(const g of glows)g.style.opacity=clamp(lit,.35,1);
  for(const s of scenes){const{p,on}=progress(s.e);if(!on)continue;
    for(const[g,k]of s.par)g.setAttribute('transform',`translate(${(-mx*k*130).toFixed(1)} ${(p*k*340-my*k*50).toFixed(1)})`);
    if(s.id==='s1'){
      birds.forEach((b,i)=>{const x=(i*210+T*(46+i*5))%1900-120,y=150+i*53%300+Math.sin(T*1.3+i)*16;b.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${1+i%3*.3} ${(1+i%3*.3)*(.55+.45*Math.sin(T*9+i*2))})`)});
      $('#rays').setAttribute('transform',`rotate(${(T*1.6).toFixed(2)} 1130 430)`);
      $('#h1').style.transform=`translate(${mx*-14}px,${breathe*3-p*90}px)`;
    }
    if(s.id==='s2'){
      [...L1,...L2].forEach((c,i)=>{const a=i<L1.length,W=a?W1:W2,v=a?-150:210;let x=((c.x+T*v)%W+W)%W-(a?300:560);const bob=Math.sin(T*22+i)*1.6;carEls[i].setAttribute('transform',a?`translate(${(x+kinds[c.k][1]*c.s).toFixed(1)} ${(c.y+bob).toFixed(1)}) scale(${-c.s} ${c.s})`:`translate(${x.toFixed(1)} ${(c.y+bob).toFixed(1)}) scale(${c.s})`)});
      paperEls.forEach((e,i)=>{const x=1750-(i*157+T*(150+i*11))%1950,y=260+i*71%470+Math.sin(T*2+i)*44;e.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(T*120+i*40)%360|0}) scale(${1+i%3*.35})`)});
      for(const[g,k]of xpar)g.setAttribute('transform',`translate(${(-p*k*1900).toFixed(1)} 0)`);
      const w=portrait(),q=ease(p),x=mix(-62,w?64:88,q),y=mix(w?34:44,w?40:26,q)+Math.sin(p*Math.PI)*(w?8:6);
      $('#h2').style.transform=`translate(${x}vw,${y}vh) rotate(${mix(16,-12,q)+breathe*1.2}deg)`;
    }
    if(s.id==='s4'){
      for(const[e,r]of wins)e.style.opacity=p>.3&&(p-.3)/.6>r?.07:1;
      for(const[e,a,b]of caps)e.classList.toggle('on',p>=a&&p<b);
      $('#h4').style.transform=`translateY(${mix(34,0,ease(clamp(p*2.4)))}vh)`;
      rc.clearRect(0,0,rain.width,rain.height);rc.strokeStyle='#a9c8ff';rc.lineWidth=2;rc.globalAlpha=.55;rc.beginPath();
      const amt=clamp(p*5,.25,1);for(let i=0;i<drops.length*amt;i++){const d=drops[i],y=((d.y+T*(.75+d.l*.5))%1.15-.1)*rain.height,x=((d.x-T*.07*d.l+9)%1)*rain.width,l=speed<.1?5:22*d.l+10;rc.moveTo(x,y);rc.lineTo(x-l*.16,y+l)}rc.stroke();
    }
    if(s.id==='s5')for(const[e,t,i]of jam)e.setAttribute('transform',t.replace('translate(',`translate(${(Math.sin(T*.7+i)*5).toFixed(1)} ${(Math.sin(T*26+i*2)*1.1).toFixed(1)}) translate(`));
  }
  const fl=`skewY(${(Math.sin(R*5)*3).toFixed(2)}deg) scaleX(${(1+Math.sin(R*3.3)*.04).toFixed(3)})`;for(const f of flaps)f.style.transform=fl;
  $('#hands').setAttribute('transform',`rotate(${(T*60)%360|0} 50 50)`);
}
flaps.forEach(f=>{f.style.transformBox='fill-box';f.style.transformOrigin=f.closest('#h2')?'100% 60%':'0 50%'});
function loop(n){requestAnimationFrame(loop);const dt=Math.min((n-last)/1000,.05);last=n;speed+=((held?0:1)-speed)*Math.min(1,dt*16);if(held&&speed<.02)speed=0;if(!document.hidden){if(!calm){T+=dt*speed;R+=dt}draw()}}
requestAnimationFrame(n=>{last=n;loop(n)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.hash==='#'+e.target.id))}),{rootMargin:'-50% 0px -50% 0px'});$$('main>section').forEach(s=>io.observe(s));

/* sound, made in code */
let ac,hum,low;
function audio(){ac=new AudioContext();const b=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate),d=b.getChannelData(0);let v=0;for(let i=0;i<d.length;i++){v=v*.985+(Math.random()*2-1)*.1;d[i]=v}
  const s=ac.createBufferSource();s.buffer=b;s.loop=true;low=ac.createBiquadFilter();low.type='lowpass';low.frequency.value=1400;hum=ac.createGain();hum.gain.value=.22;s.connect(low).connect(hum).connect(ac.destination);s.start();
  setInterval(()=>{if(!held&&hum.gain.value>.1&&!document.hidden)tone([392,494],.13,.035,'square')},3100)}
function tone(fs,len,vol,type='sine',to){if(!ac||hum.gain.value<.01)return;const t=ac.currentTime;fs.forEach(f=>{const o=ac.createOscillator(),g=ac.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(to)o.frequency.exponentialRampToValueAtTime(to,t+len);g.gain.setValueAtTime(vol,t);g.gain.exponentialRampToValueAtTime(.0001,t+len);o.connect(g).connect(ac.destination);o.start();o.stop(t+len)})}
let soundOn=false;$('#sound').onclick=()=>{soundOn=!soundOn;if(!ac)audio();ac.resume();hum.gain.value=soundOn?.22:0;$('#sound').textContent=soundOn?'Sound on':'Sound off';$('#sound').setAttribute('aria-pressed',soundOn)};

/* hold to stop time; a quick tap stops it for two seconds */
const stop=$('#stop'),sfx=$('#sfx');let t0=0,timer;
function freeze(){if(held)return;clearTimeout(timer);held=true;t0=performance.now();document.body.classList.add('frozen','used');sfx.classList.remove('boom');sfx.textContent='थांब!';if(low)low.frequency.value=130;tone([180],.5,.3,'sine',38)}
function release(){if(!held)return;const go=()=>{held=false;document.body.classList.remove('frozen');sfx.textContent='धूम!';sfx.classList.add('boom');timer=setTimeout(()=>sfx.classList.remove('boom'),420);if(low)low.frequency.value=1400;tone([90],.6,.5,'triangle',30)};clearTimeout(timer);if(performance.now()-t0<260)timer=setTimeout(go,2000);else go()}
stop.addEventListener('pointerdown',e=>{stop.setPointerCapture(e.pointerId);freeze()});['pointerup','pointercancel'].forEach(k=>stop.addEventListener(k,release));stop.addEventListener('contextmenu',e=>e.preventDefault());
stop.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')){e.preventDefault();if(!e.repeat)freeze()}});stop.addEventListener('keyup',e=>{if(e.key===' '||e.key==='Enter')release()});addEventListener('blur',release);

/* places */
const dlg=$('#panel');let cur=0;
function show(i){cur=(i+PLACES.length)%PLACES.length;const p=PLACES[cur];$('#pbig').innerHTML=P[p.k]('b');$('#pt').textContent=p.n;$('#pd').textContent=p.d;$('#pn').textContent=p.a;if(!dlg.open)dlg.showModal()}
$('#strips').onclick=e=>{const b=e.target.closest('.strip');if(b)show(+b.dataset.i)};$('#next').onclick=()=>show(cur+1);$('#prev').onclick=()=>show(cur-1);$('#close').onclick=()=>dlg.close();dlg.onclick=e=>{if(e.target===dlg)dlg.close()};
dlg.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
$('#again').onclick=()=>scrollTo({top:0,behavior:calm?'auto':'smooth'});
