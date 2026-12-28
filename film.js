// Two camera set-ups, rendered in layers with real depth. This shader moves the camera through them
// and adds everything alive: mist, rain, wet floor, coat, lightning, film grain.
const $=s=>document.querySelector(s),cv=$('#c'),gl=cv.getContext('webgl2',{antialias:false,powerPreference:'high-performance'});
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,small=Math.min(innerWidth,innerHeight)<620;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
const FS=`#version 300 es
precision highp float;out vec4 o;
uniform sampler2D A,B,D,H,I;uniform vec2 R,F,plate,piv;uniform vec3 cam;uniform float T,W,zoom,night,rain,fog,froz,seed,hd,flash,fade,close,L,ledge,place;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}
vec2 move(vec2 u,float d){return u-cam.xy*d-(u-vec2(.52,.5))*cam.z*d;}
float streaks(vec2 p,float k,float sp,float len){p.x+=p.y*.13;vec2 g=vec2(p.x*k,p.y*k*.055);float c=floor(g.x),r=h1(vec2(c,k));g.y-=0.;float y=g.y-T*sp*(.8+.5*r)*k*.055+r*17.;y=-y;float q=fract(y),n=h1(vec2(c,floor(y)));
 float x=abs(fract(g.x)-.5-(n-.5)*.6);return step(.42,n)*smoothstep(.055,.0,x)*smoothstep(0.,len*.15,q)*smoothstep(len,len*.5,q);}
void main(){
 vec2 s=gl_FragCoord.xy/R;s.y=1.-s.y;float ra=R.x/R.y,pa=plate.x/plate.y;vec2 sc=ra>pa?vec2(1.,pa/ra):vec2(ra/pa,1.);
 vec2 c=clamp(F,sc*.5/zoom+.012,1.-sc*.5/zoom-.012),u=c+(s-.5)*sc/zoom;
 float d=.1;vec2 v=u;for(int i=0;i<7;i++){d=texture(D,v).r;v=move(u,d);}
 float floorM=smoothstep(.2,.27,d)*smoothstep(ledge+.09,ledge+.15,v.y)*(1.-close)*(1.-place);
 vec2 w=v;if(floorM>.01){vec2 q=v*vec2(90.,260.)/(.4+d);w+=floorM*(vec2(ns(q+T*3.),ns(q.yx-T*2.6))-.5)*(.003+.006*rain);}
 vec3 col=mix(texture(A,w).rgb,texture(B,w).rgb,night);
 float far=smoothstep(.05,.0,d);
 float m=fb(vec2(u.x*3.2-T*.018,u.y*7.+T*.004)),m2=fb(vec2(u.x*6.+T*.03,u.y*13.));
 vec3 mist=mix(vec3(.74,.63,.58),vec3(.17,.18,.21),night);
 float band=smoothstep(.12,.46,u.y)*smoothstep(.80,.5,u.y);
 col=mix(col,mist,clamp(far*band*(m*.8-.22)*(.5+.8*rain)*(1.-place*.7),0.,.6));
 float sky=smoothstep(.0035,.0,d)*smoothstep(.55,.1,u.y);
 col+=flash*vec3(.42,.5,.72)*(sky*(.35+1.3*m)+.12);
 // hero, on his own plane; the coat keeps moving even when time does not
 vec2 a=move(u,hd),pv=piv;
 float k=smoothstep(0.,1.,(a.y-pv.y)/L)*(.55+smoothstep(-.02,.12,a.x-pv.x)*1.2);
 a.x+=k*k*(sin(W*2.1+a.y*22.)*.0052+sin(W*3.7-a.x*40.)*.0022)*(close>.5?2.1:1.);a.y+=k*k*sin(W*2.7+a.x*46.)*.0032*(close>.5?1.8:1.);
 vec4 h=mix(texture(H,a),texture(I,a),night)*(1.-place);h.rgb+=h.a*flash*vec3(.06,.08,.13);
 // fog that drifts in front of the city but behind him
 float veil=fog*smoothstep(.15,.95,m*.8+m2*.55);col=mix(col,mist*1.05,clamp(veil,0.,1.));
 float r1=0.;vec2 p=(s-.5)*vec2(ra,1.);float len=mix(.55,.09,froz);
 if(rain>.01){float back=streaks(p,46.,5.5,len)*.35+streaks(p+3.1,30.,6.5,len)*.5;col+=back*rain*vec3(.42,.48,.58)*(.5+froz*.9);}
 col=col*(1.-h.a)+h.rgb;
 if(rain>.01){float fr=streaks(p+7.7,17.,8.,len*.9)*.5+streaks(p-5.3,9.,10.,len)*.38;col+=fr*rain*vec3(.5,.56,.66)*(.42+froz*.9);
  float sp=step(.985,h1(floor(v*vec2(420.,300.))+floor(T*9.)));col+=sp*floorM*rain*.16;}
 col=mix(col,vec3(dot(col,vec3(.3,.59,.11)))*vec3(.82,.95,1.2),froz*.72*(1.-h.a));
 // grade
 col=mix(col,col*col*(3.-2.*col),.28);col*=1.-.42*pow(length((s-.5)*vec2(1.05,1.)),2.2)*1.6;
 col+=(h1(s*R*.73+seed)-.5)*.04;o=vec4(col*fade,1.);}`;
const VS=`#version 300 es
void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(p*2.-1.,0,1);}`;
let U={},prog;
function shader(t,s){const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(x);return x}
function setup(){prog=gl.createProgram();gl.attachShader(prog,shader(gl.VERTEX_SHADER,VS));gl.attachShader(prog,shader(gl.FRAGMENT_SHADER,FS));gl.linkProgram(prog);gl.useProgram(prog);gl.bindVertexArray(gl.createVertexArray());
 for(const n of 'A B D H I R F plate piv cam T W zoom night rain fog froz seed hd flash fade close L ledge place'.split(' '))U[n]=gl.getUniformLocation(prog,n);'ABDHI'.split('').forEach((n,i)=>gl.uniform1i(U[n],i))}
const names=['wide-dusk','wide-night','wide-depth','wide-hero-dusk','wide-hero-night','close-night','close-depth','close-hero'],places=['bridge','curved','glass'],tex={},dim={};let done=0;
const tall=innerWidth<innerHeight,set=tall?'t':small?'s':'l',plate=tall?[1242,2208]:[2208,1242]; // framing is chosen once, on load
// measured from the renders: waist, hem and ledge of the hero in each framing
const G=tall?{wide:{piv:[.452,.546],L:.18,hd:.25,ledge:.738},close:{piv:[.543,.482],L:.36,hd:.58,ledge:.866}}:{wide:{piv:[.546,.555],L:.18,hd:.26,ledge:.745},close:{piv:[.532,.474],L:.41,hd:.63,ledge:.92}};
async function load(n){const r=await fetch(places.includes(n)?`assets/p/${n}${small?'-s':''}.webp`:`assets/${set}/${n}.webp`);if(!r.ok)throw n;const b=await createImageBitmap(await r.blob(),{premultiplyAlpha:'premultiply',colorSpaceConversion:'none'});
 const t=gl.createTexture();gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,b);dim[n]=[b.width,b.height];b.close();
 for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);tex[n]=t;if(names.includes(n))$('#pc').textContent=Math.round(++done/names.length*100)+'%'}

let T=0,W=0,speed=1,held=false,froz=0,last=0,P=0,px=0,py=0,mx=0,my=0,dpr=Math.min(devicePixelRatio||1,small?1.6:1.5),slow=0,shot='';
const secs=[...document.querySelectorAll('section')].map(e=>[e,...e.dataset.at.split(',').map(Number)]);
const target=()=>clamp(scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight));
function size(){const w=Math.round(cv.clientWidth*dpr),h=Math.round(cv.clientHeight*dpr);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;gl.viewport(0,0,w,h)}}
addEventListener('pointermove',e=>{if(e.pointerType==='mouse'){mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5}});
function use(s){if(s===shot)return;shot=s;(places.includes(s)?[s,s,'flat','none','none']:s==='wide'?['wide-dusk','wide-night','wide-depth','wide-hero-dusk','wide-hero-night']:['close-night','close-night','close-depth','close-hero','close-hero']).forEach((n,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,tex[n])})}
let cur=0,curT=0,swap=0,nextP=0;
const ORDER={bridge:[[.5,.30],[.5,.47]],curved:[[.5,.62],[.5,.3]],glass:[[.5,.66],[.5,.18]]}; // the camera cranes through each photograph
function frame(){
 size();const p=P,pl=p>.455&&p<=.645&&tex[places[cur]],cl=p>.835;use(pl?places[cur]:cl?'close':'wide');
 const open=ss(.02,.6,p)*(run?.15:1),drop=ss(.24,.835,p),end=ss(.835,1,p),idle=Math.sin(W*.23)*.006,idle2=Math.sin(W*.31+1)*.004,g=cl?G.close:G.wide;
 let z,f,cam,pd=plate;
 if(pl){const k=1-Math.exp(-curT*.22),o=ORDER[places[cur]];pd=dim[places[cur]];z=mix(1.05,1.16,k);f=[mix(o[0][0],o[1][0],k)+px*.03,mix(o[0][1],o[1][1],k)];cam=[idle,idle2,0]}
 else if(!cl){z=mix(tall?2.35:2.1,1.05,open)+drop*.12;f=tall?[mix(.8,.5,open),mix(.34,.5,open)+drop*.03]:[mix(.255,.52,open),mix(.3,.5,open)+drop*.03];cam=[mix(-.07,.04,open)+drop*-.08+idle+px*.05,idle2+py*.03,mix(-.1,.02,open)+drop*.14]}
 else{z=mix(1.2,1.05,end);f=[.52,mix(.44,.5,end)];cam=[mix(.04,-.035,end)+idle*.7+px*.03,idle2+py*.02,mix(.08,-.03,end)]}
 const night=ss(.36,.44,p),rain=pl?0:ss(.66,.74,p);let cut=1;for(const c of[.105,.455,.645,.835])cut=Math.min(cut,Math.abs(p-c)/.012);if(pl)cut=Math.min(cut,1-swap);
 const lt=T%11,flash=rain*(lt<1.7?Math.sin(lt/1.7*Math.PI)**2*.45:0);
 gl.uniform2f(U.R,cv.width,cv.height);gl.uniform2f(U.F,...f);gl.uniform2f(U.plate,...pd);gl.uniform2f(U.piv,...g.piv);gl.uniform3f(U.cam,...cam);
 const S={T,W,zoom:z,night:pl?1:cl?0:night,rain,fog:pl?0:Math.max(mix(.55,0,ss(0,.18,p)),ss(.34,.4,p)*(1-ss(.4,.455,p))*.5),froz,seed:calm?0:Math.random()*9,hd:g.hd,flash,fade:clamp(cut),close:cl?1:0,L:g.L,ledge:g.ledge,place:pl?1:0};for(const k in S)gl.uniform1f(U[k],S[k]);
 gl.drawArrays(gl.TRIANGLES,0,3);
 for(const[e,a,b]of secs)e.classList.toggle('on',p>=a&&p<b);const c=document.body.classList;c.toggle('rain',p>.71);c.toggle('moved',p>.012);level(rain,p);
}
const pb=[...document.querySelectorAll('#places button')];
function go(i){if(i===cur&&!swap)return;nextP=i;if(swap===0)swap=.001;pb.forEach((b,k)=>b.setAttribute('aria-pressed',k===i));$('#where').textContent=pb[i].dataset.line}
pb.forEach((b,i)=>b.onclick=()=>go(i));
/* the live rooftop run takes over the screen between the skyline and the landmarks */
let run=null,runOn=false,told=false;const rc=$('#run'),rb=document.body.classList;
const playRun=()=>{told=false;rb.remove('ran');run&&run.play()};$('#replay').onclick=playRun;
async function loadRun(){try{await new Promise((y,x)=>{const s=document.createElement('script');s.src='assets/run/three.min.js';s.onload=y;s.onerror=x;document.head.append(s)});await new Promise((y,x)=>{const s=document.createElement('script');s.src='run.js';s.onload=y;s.onerror=x;document.head.append(s)});run=await RooftopRun(rc,small)}catch(e){console.error(e)}}
function live(dt,raw){const on=!!run&&P>.105&&P<=.44;if(on!==runOn){runOn=on;rb.toggle('live',on);if(on)playRun()}if(!on)return false;
 if(calm&&run.t<run.END)while(run.t<run.END)run.frame(1/30,1);run.frame(dt,raw);if(run.done&&!told){told=true;rb.add('ran')}for(const[e,a,b]of secs)e.classList.toggle('on',P>=a&&P<b);rb.toggle('rain',false);rb.add('moved');level(0,P);return true}
function loop(n){requestAnimationFrame(loop);const raw=(n-last)/1000,dt=Math.min(raw,.05);last=n;if(document.hidden)return;
 P+=(target()-P)*(calm?1:1-Math.exp(-dt*5));px+=(mx-px)*dt*3;py+=(my-py)*dt*3;speed+=((held?0:1)-speed)*Math.min(1,dt*14);froz+=((held?1:0)-froz)*Math.min(1,dt*9);if(held&&speed<.01)speed=0;curT=P>.445?curT+dt:0;if(cur!==nextP){swap+=dt*3;if(swap>=1){swap=1;if(tex[places[nextP]]){cur=nextP;curT=0}}}else if(swap>0)swap=Math.max(0,swap-dt*2.2);if(!calm){T+=dt*speed;W+=dt}
 if(live(dt,raw))return;if(raw<.2){slow=mix(slow,raw,.05);if(slow>.026&&dpr>.75){dpr*=.85;slow=.016}}frame()}

/* sound, made in code */
let ac,wind,rainG,low,on=false;
function audio(){ac=new AudioContext();const b=ac.createBuffer(1,ac.sampleRate*3,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const src=(type,f,q)=>{const s=ac.createBufferSource(),fl=ac.createBiquadFilter(),g=ac.createGain();s.buffer=b;s.loop=true;fl.type=type;fl.frequency.value=f;fl.Q.value=q;g.gain.value=0;s.connect(fl).connect(g).connect(low);s.start();return g};low=ac.createBiquadFilter();low.type='lowpass';low.frequency.value=9000;low.connect(ac.destination);wind=src('bandpass',260,.6);rainG=src('highpass',1500,.2)}
function level(r,p){if(!ac)return;const t=ac.currentTime,k=on?1:0;wind.gain.setTargetAtTime(k*(.2+.08*Math.sin(W*.5)),t,.4);rainG.gain.setTargetAtTime(k*r*.075,t,.4);low.frequency.setTargetAtTime(held?190:9000,t,.08)}
$('#sound').onclick=()=>{on=!on;if(!ac)audio();ac.resume();$('#sound').textContent=on?'Sound on':'Sound off';$('#sound').setAttribute('aria-pressed',on)};

/* hold to stop time; a quick tap holds it for two seconds */
const stop=$('#stop');let t0=0,tm;const hold=()=>{clearTimeout(tm);if(!held)t0=performance.now();held=true;document.body.classList.add('frozen')},free=()=>{held=false;document.body.classList.remove('frozen')},let_=()=>{if(!held)return;clearTimeout(tm);if(performance.now()-t0<260)tm=setTimeout(free,2000);else free()};
stop.addEventListener('pointerdown',e=>{stop.setPointerCapture(e.pointerId);hold()});for(const k of['pointerup','pointercancel'])stop.addEventListener(k,let_);stop.addEventListener('contextmenu',e=>e.preventDefault());
stop.addEventListener('keydown',e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();if(!e.repeat)hold()}});stop.addEventListener('keyup',e=>{if(e.key===' '||e.key==='Enter')let_()});addEventListener('blur',let_);
$('#again').onclick=()=>scrollTo({top:0,behavior:'instant'});
(async()=>{if(!gl){document.body.classList.add('nogl');return}try{setup();await Promise.all(names.map(load));for(const[n,v]of[['flat',[1,1,1,255]],['none',[0,0,0,0]]]){tex[n]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex[n]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(v));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST)}shot='';P=target();document.body.classList.add('ready');(async()=>{await loadRun();for(const n of places){await load(n);shot=''}})();requestAnimationFrame(n=>{last=n;loop(n)})}catch(e){console.error(e);document.body.classList.add('nogl')}})();
