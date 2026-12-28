// All artwork is drawn here as SVG. Original art, no outside images.
const INK='#120d1c',PAPER='#fbf1dc',RED='#e5301c',YEL='#ffc400',BLUE='#1746d1',CY='#23c4e8',NIGHT='#160f3d',SKIN='#a8653c';
function rng(s){return()=>((s=Math.imul(s^s>>>15,2246822519)+0x9e3779b9|0)>>>0)/4294967296}
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
const svg=(vb,body,extra='')=>`<svg viewBox="${vb}" ${extra} aria-hidden="true">${body}</svg>`;
const dots=(id,c,r=3.2,s=13)=>`<pattern id="${id}" width="${s}" height="${s}" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><circle cx="${s/2}" cy="${s/2}" r="${r}" fill="${c}"/></pattern>`;

/* ---------- city pieces ---------- */
function skyline(seed,w,base,minH,maxH,fill,win,o={}){ // blocks, water tanks, chawls and a few towers
  const r=rng(seed);let x=-20,d='',ws='';
  while(x<w+20){const bw=48+r()*90,h=minH+r()*r()*(maxH-minH),y=base-h;
    d+=`M${x} ${base+400}V${y}h${bw}V${base+400}z`;
    const k=r();if(k<.35)d+=`M${x+10} ${y}v-14h8v-20h26v20h8v14z`;else if(k<.5)d+=`M${x+bw/2-3} ${y}v-46h6v46z`;else if(k<.62)d+=`M${x+8} ${y}v-18h${bw-16}v18z`;
    if(win)for(let yy=y+16;yy<base-6;yy+=24)for(let xx=x+10;xx<x+bw-14;xx+=19)if(r()<(o.lit??.45))ws+=o.each?`<rect class="w" data-r="${r().toFixed(2)}" x="${xx|0}" y="${yy|0}" width="9" height="13"/>`:`M${xx|0} ${yy|0}h9v13h-9z`;
    x+=bw+(r()<.2?14:0)}
  return `<path d="${d}" fill="${fill}"/>`+(win?(o.each?`<g fill="${win}">${ws}</g>`:`<path d="${ws}" fill="${win}"/>`):'');
}
const rays=(cx,cy,c,n=22,R=2600)=>`<path fill="${c}" d="${rep(n,i=>{const a=i/n*6.2832,b=a+3.1416/n;return `M${cx} ${cy}L${cx+Math.cos(a)*R|0} ${cy+Math.sin(a)*R|0}L${cx+Math.cos(b)*R|0} ${cy+Math.sin(b)*R|0}z`})}"/>`;
const wheel=(x,y,r=24)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${INK}"/><circle cx="${x}" cy="${y}" r="${r*.45}" fill="#c9c2b4"/>`;
const taxi=`<g stroke="${INK}" stroke-width="7" stroke-linejoin="round"><path d="M8 96V62q2-12 26-14l34-34q6-6 18-6h74q14 0 22 9l27 32 34 6q13 4 13 18v23z" fill="#221a2c"/><path d="M68 14q6-6 18-6h74q14 0 22 9l4 5H60z" fill="${YEL}"/><path d="M58 48l26-25h34v25zM130 23h30q8 0 12 6l16 19h-58z" fill="#bfe9ef"/></g><path d="M12 68h238v9H12z" fill="${YEL}"/><rect x="240" y="60" width="13" height="12" fill="#fff3c0"/>${wheel(62,98)}${wheel(200,98)}`;
const bus=`<g stroke="${INK}" stroke-width="8" stroke-linejoin="round"><path d="M6 226V22Q6 6 24 6h404q22 0 24 20l6 118v82z" fill="${RED}"/><path d="M10 112h442" fill="none"/><path d="${rep(6,i=>`M${26+i*66} 30h52v56h-52z`)}${rep(5,i=>`M${26+i*66} 132h52v44h-52z`)}M364 132h74l6 60h-80z" fill="#cdeef2"/></g><rect x="26" y="94" width="330" height="13" fill="${PAPER}"/><rect x="372" y="112" width="62" height="18" fill="${INK}"/><text x="403" y="127" font-family="Mukta" font-weight="700" font-size="17" fill="${YEL}" text-anchor="middle">83</text>${wheel(96,228,30)}${wheel(364,228,30)}`;
const auto=`<g stroke="${INK}" stroke-width="7" stroke-linejoin="round"><path d="M14 104V58h150l22 22v24z" fill="#1f1a24"/><path d="M10 58Q14 8 40 8h84q22 0 38 34l8 16z" fill="${YEL}"/><path d="M118 20q16 4 30 38h-30z" fill="#bfe9ef"/><path d="M30 58h74V24H36q-6 10-6 34z" fill="#3a3044"/></g>${wheel(44,106,20)}${wheel(162,106,20)}`;
const crow='<path d="M0 0Q14-16 26-2Q38-18 54-4Q38-6 28 8Q14-4 0 0z"/>';
const person=(x,y,s,c,h=INK)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-22 84L-18 10Q0-6 18 10l4 74z" fill="${c}"/><circle cy="-16" r="15" fill="${h}"/></g>`;

/* ---------- hero ---------- */
const limb=(d,w,c)=>`<path d="${d}" fill="none" stroke="${INK}" stroke-width="${w+12}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const CARGO='#5b5470',JKT='#251d38',LINE=CY;
const shoe=(x,y,rot,s=1,f=1)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s*f} ${s})" stroke="${INK}" stroke-width="7" stroke-linejoin="round"><path d="M-30-30h44q4 20 40 26 22 4 22 24H-32z" fill="${PAPER}"/><path d="M-36 18H78q3 18-8 18h-62q-9 0-9-18z" fill="${YEL}"/><path d="M12-14l14-8M20-4l14-8" fill="none"/></g>`;

// sitting on the ledge, side on, one knee up
const heroSit=svg('0 0 640 800',`<defs>${dots('dj','#4a3d6e',3,11)}</defs>
<g class="sway"><path class="flap" fill="${YEL}" stroke="${INK}" stroke-width="9" stroke-linejoin="round" d="M430 330Q540 330 622 262Q606 350 632 420Q540 470 440 520z"/></g>
${limb('M400 372L486 470L490 566',42,JKT)}<circle cx="491" cy="580" r="23" fill="${SKIN}" stroke="${INK}" stroke-width="7"/>
${limb('M388 566L268 590L252 716',66,'#474058')}${shoe(246,744,12,.92,-1)}
<path d="M300 352Q330 300 392 304Q450 312 462 372L474 540Q440 580 356 574L336 540z" fill="${PAPER}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>
<path d="M330 316Q386 282 440 322Q474 356 484 520Q450 548 398 536Q376 420 318 380z" fill="${JKT}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>
<path d="M330 316Q386 282 440 322Q474 356 484 520Q450 548 398 536Q376 420 318 380z" fill="url(#dj)"/>
<path class="glow" d="M432 338Q458 400 464 524M414 326Q440 410 442 532" fill="none" stroke="${LINE}" stroke-width="6"/>
${limb('M392 570L246 432L212 560',72,CARGO)}<path d="M268 474l46 44-24 26-46-42z" fill="#7a7292" stroke="${INK}" stroke-width="6"/>
${shoe(204,590,0,1.02,-1)}
<path d="M318 262h72v66q-36 28-72 0z" fill="#8d5230" stroke="${INK}" stroke-width="8"/>
<path d="M262 148Q258 188 246 206l14 10-2 24q2 30 34 32l46-6q44-20 46-70l-6-60z" fill="${SKIN}" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/>
<path d="M300 272q48-4 66-46l14 40-60 20z" fill="#7f4727"/>
<path d="M272 184q16-9 30 0" stroke="${INK}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M276 199q10-6 22 0l-4 9h-12z" fill="${INK}"/><path d="M262 246h22" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>
<path d="M356 196q20-8 20 14t-20 20" fill="${SKIN}" stroke="${INK}" stroke-width="7"/>
<path class="hair" d="M256 164Q240 112 286 84Q300 52 350 66Q392 48 416 88Q456 100 440 146Q458 184 416 212L398 240Q386 222 384 192Q362 176 352 150Q330 172 300 152Q282 170 256 164z" fill="${INK}"/>
<path d="M300 88Q340 78 366 108Q388 130 418 126Q392 148 358 126Q330 104 300 88z" fill="#dfe5ee"/>
<path d="M322 292Q356 320 402 284" fill="none" stroke="${INK}" stroke-width="28" stroke-linecap="round"/><path d="M322 292Q356 320 402 284" fill="none" stroke="#dfe5ee" stroke-width="15" stroke-linecap="round"/><ellipse cx="322" cy="296" rx="20" ry="27" fill="${RED}" stroke="${INK}" stroke-width="7"/>
${limb('M388 372L312 474L210 430',44,JKT)}<path class="glow" d="M392 382L318 484" stroke="${LINE}" stroke-width="6" fill="none"/>
<path d="M214 408l-34 8q-26 22-30 62l12 4 12-28 0 36 13 1 5-34 10 26 11-4-2-40 20-14z" fill="${SKIN}" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`);

// mid air, falling into a run, jacket thrown open
const heroFly=svg('0 0 900 560',`<defs>${dots('df','#4a3d6e',3,11)}</defs>
<g class="trail" fill="${CY}"><path d="M-300 356L330 296 330 312-300 372z"/><path d="M-420 416L300 342 300 350-420 428z" fill="${PAPER}"/><path d="M-260 250L360 226 360 234-260 262z" fill="${PAPER}"/></g>
<path class="flap" d="M560 210Q420 90 250 118Q300 150 280 196Q350 200 380 246Q460 300 520 300z" fill="${YEL}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>
${limb('M590 214L506 140L436 176',42,JKT)}<circle cx="424" cy="184" r="22" fill="${SKIN}" stroke="${INK}" stroke-width="7"/>
${limb('M440 326L300 296L166 344',64,'#474058')}${shoe(136,352,66,.95)}
${limb('M452 340L420 452L280 462',68,CARGO)}<path d="M412 384l44 14-10 40-44-12z" fill="#7a7292" stroke="${INK}" stroke-width="6"/>${shoe(248,468,84,1)}
<path d="M560 196Q620 206 628 262Q590 330 470 380Q410 362 412 310Q470 230 560 196z" fill="${PAPER}" stroke="${INK}" stroke-width="9"/>
<path d="M548 192Q604 196 612 232Q540 270 486 372Q424 366 404 306Q460 220 548 192z" fill="${JKT}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/><path d="M548 192Q604 196 612 232Q540 270 486 372Q424 366 404 306Q460 220 548 192z" fill="url(#df)"/>
<path class="glow" d="M560 206Q480 240 428 322M580 218Q502 262 452 350" stroke="${LINE}" stroke-width="6" fill="none"/>
<path d="M596 176l44 20-10 52-52-18z" fill="#8d5230" stroke="${INK}" stroke-width="8"/>
<g transform="rotate(14 680 160)"><path d="M742 122Q748 160 762 178l-14 10 2 24q-4 28-34 30l-44-8q-42-22-42-70l8-58z" fill="${SKIN}" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/>
<path d="M734 157q-16-9-30 0" stroke="${INK}" stroke-width="9" stroke-linecap="round"/><path d="M730 171q-10-6-22 0l4 9h12z" fill="${INK}"/><path d="M746 217h-24" stroke="${INK}" stroke-width="6" stroke-linecap="round"/><path d="M650 170q-20-8-20 14t20 20" fill="${SKIN}" stroke="${INK}" stroke-width="7"/>
<path d="M748 132Q756 88 716 66Q690 34 640 56Q596 40 560 72Q584 78 570 100Q536 108 530 142Q566 134 574 158Q600 200 622 206Q626 160 654 124Q680 142 708 124Q728 142 748 132z" fill="${INK}"/><path d="M712 74Q664 62 636 86Q606 104 560 100Q600 124 642 106Q676 86 712 74z" fill="#dfe5ee"/></g>
<path d="M584 214Q600 250 650 236" fill="none" stroke="${INK}" stroke-width="28" stroke-linecap="round"/><path d="M584 214Q600 250 650 236" fill="none" stroke="#dfe5ee" stroke-width="15" stroke-linecap="round"/>
${limb('M584 260L664 334L776 300',44,JKT)}<path class="glow" d="M596 264L668 326" stroke="${LINE}" stroke-width="6" fill="none"/>
<path d="M774 278l34-12 30-28 10 9-20 28 38-10 3 13-36 14 34 6-3 13-42-2-34 16z" fill="${SKIN}" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/>`);

// standing, seen from behind
const heroBack=(sky='#8fb7ff')=>svg('0 0 420 900',`<defs>${dots('db'+sky.slice(1),'#4a3d6e',3,11)}</defs>
${limb('M176 480L152 660L148 830',74,CARGO)}${limb('M244 480L272 660L280 830',74,CARGO)}
<path d="M112 600l44 6-6 66-44-6zM270 606l44-6 8 66-44 6z" fill="#7a7292" stroke="${INK}" stroke-width="6"/>
<g stroke="${INK}" stroke-width="7"><path d="M102 826h88l4 48h-98z" fill="${PAPER}"/><path d="M236 826h88l8 48h-100z" fill="${PAPER}"/><path d="M92 870h106v22H92zM228 870h108v22H228z" fill="${YEL}"/></g>
<path class="flap" d="M296 300Q372 350 410 470Q360 470 344 520Q316 500 286 508z" fill="${YEL}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>
<path d="M150 440h122v62H150z" fill="${PAPER}" stroke="${INK}" stroke-width="8"/>
<path d="M126 262Q210 222 296 262Q328 330 322 474Q210 500 100 474Q94 330 126 262z" fill="${JKT}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/><path d="M126 262Q210 222 296 262Q328 330 322 474Q210 500 100 474Q94 330 126 262z" fill="url(#db${sky.slice(1)})"/>
${limb('M120 290L70 400L122 476',46,JKT)}${limb('M302 290L352 400L300 476',46,JKT)}
<path class="glow" d="M146 262L126 470M278 262L296 470M104 300L62 394M318 300L360 394" stroke="${LINE}" stroke-width="6" fill="none"/>
<path d="M180 196h62v58q-30 18-62 0z" fill="#8d5230" stroke="${INK}" stroke-width="8"/>
<path d="M166 250Q210 282 256 250" fill="none" stroke="${INK}" stroke-width="30" stroke-linecap="round"/><path d="M166 250Q210 282 256 250" fill="none" stroke="#dfe5ee" stroke-width="16" stroke-linecap="round"/><ellipse cx="160" cy="244" rx="17" ry="25" fill="${RED}" stroke="${INK}" stroke-width="7"/><ellipse cx="262" cy="244" rx="17" ry="25" fill="${RED}" stroke="${INK}" stroke-width="7"/>
<circle cx="142" cy="158" r="15" fill="${SKIN}" stroke="${INK}" stroke-width="7"/><circle cx="280" cy="158" r="15" fill="${SKIN}" stroke="${INK}" stroke-width="7"/>
<path class="hair" d="M144 176Q126 120 152 84Q170 40 214 52Q262 34 278 80Q306 112 282 172Q276 214 250 216L236 204 214 222 194 204 172 216Q152 208 144 176z" fill="${INK}"/><path d="M198 58Q240 78 240 126Q236 164 258 190Q222 176 218 132Q216 92 198 58z" fill="#dfe5ee"/>
<path d="M322 474Q328 330 296 262" fill="none" stroke="${sky}" stroke-width="7" stroke-linecap="round"/><path d="M318 640Q322 740 322 822" fill="none" stroke="${sky}" stroke-width="7" stroke-linecap="round"/>`);

/* ---------- scenes ---------- */
const S='preserveAspectRatio="xMidYMax slice"';
const scene1=()=>svg('0 0 1600 1000',`<defs>${dots('d1',RED,4.4,16)}${dots('d1b','#c91d0c',3.5,13)}</defs>
<rect width="1600" height="1000" fill="${YEL}"/><g id="rays">${rays(1130,430,'#ffd74d')}</g>
<circle cx="1130" cy="430" r="360" fill="${RED}"/><circle cx="1130" cy="430" r="430" fill="url(#d1)" opacity=".75"/>
<g id="birds1" fill="${INK}">${rep(9,i=>`<g class="bird" data-i="${i}">${crow}</g>`)}</g>
<g data-p=".12">${skyline(5,1600,760,120,430,'#ff8a1f')}</g>
<g data-p=".22"><path d="M-20 700Q300 660 560 706T1100 690T1640 706V760H-20z" fill="none"/>${skyline(11,1600,860,110,330,'#d8351d','#ffc94a',{lit:.3})}</g>
<g data-p=".34">${skyline(23,1600,950,90,240,BLUE,'#ffd34d',{lit:.35})}</g>
<path d="M860 860L1640 822V1010H860z" fill="#3a2740" stroke="${INK}" stroke-width="10"/><path d="M842 838L1640 800v40L842 880z" fill="${PAPER}" stroke="${INK}" stroke-width="10"/>
<path d="M900 900l700-32M900 944l700-28" stroke="${INK}" stroke-width="5" opacity=".5"/>`,S);

const scene2=()=>svg('0 0 1600 1000',`<defs>${dots('d2','#0d2f9e',4,15)}</defs>
<rect width="1600" height="1000" fill="${CY}"/><rect width="1600" height="520" fill="url(#d2)" opacity=".5"/>
<g data-x=".12">${skyline(41,2600,700,220,520,'#1c56d8','#8fdcf2',{lit:.4})}</g>
<g data-x=".3">${rep(7,i=>shop(i*400-20,i))}</g>
<path d="M0 790h1600v210H0z" fill="#3b3247"/><path d="M0 780h1600v16H0z" fill="${INK}"/><g id="dash" fill="${PAPER}">${rep(12,i=>`<path d="M${i*180} 892h96l-10 12h-96z"/>`)}</g>
<g id="cars"></g><g id="papers"></g>`,S);
function shop(x,i){const c=['#f2a33a','#e8674e','#f6d9a0','#7fc7a8','#f0b9c4','#e9c25d','#c58ad0'][i],n=['वडा पाव','CUTTING CHAI','IRANI CAFE','XEROX','TAILOR','पान','FRESH JUICE'][i];
 return `<g transform="translate(${x} 0)" stroke="${INK}" stroke-width="7" stroke-linejoin="round"><path d="M0 800V300h380v500z" fill="${c}"/>${rep(3,k=>`<path d="M${26+k*116} 340h84v96h-84zM${26+k*116} 490h84v84h-84z" fill="#3a2f55"/><path d="M${16+k*116} 446h104M${16+k*116} 436v-34h104v34M${42+k*116} 402v34M${68+k*116} 402v34M${94+k*116} 402v34" fill="none" stroke-width="5"/>`)}
 <path d="M14 660h352v140H14z" fill="#2b2140"/><path d="M8 606h364v54H8z" fill="${i%2?INK:RED}"/><path d="M0 660h380l22 46H-22z" fill="${PAPER}"/>${rep(4,k=>`<path d="M${k*106-6} 660h48l${(k-1.5)*6} 46h-54z" fill="${i%2?RED:BLUE}" stroke-width="0"/>`)}
 <text x="190" y="646" text-anchor="middle" font-family="Mukta" font-weight="700" font-size="36" fill="${YEL}" stroke="none">${n}</text></g>`}

const P={}; // the five places
P.marine=u=>svg('0 0 1200 900',`<defs>${dots('m1'+u,'#ff7a1a',4,15)}</defs><rect width="1200" height="900" fill="#ffb01f"/><rect width="1200" height="430" fill="url(#m1${u})"/><circle cx="520" cy="372" r="130" fill="${RED}"/>
<path d="M560 420V330l60-20v-40h50v60h40v-90h36v110h60v-50h50v60h70v-70h40v80h240v70z" fill="#a93254"/><rect y="418" width="1200" height="482" fill="${BLUE}"/>
<path d="${rep(16,i=>`M${400+i%3*26-i*9} ${434+i*22}h${230-(i%4)*44}v8h-${200-(i%4)*44}z`)}" fill="#ffcf4a"/>
<path d="M930 420Q560 456 640 600T470 900H1200V420z" fill="#cbb9a2" stroke="${INK}" stroke-width="9"/><path d="M970 424Q700 470 790 620T740 900H1200V424z" fill="#3b3247"/>
<path d="M1010 424Q850 490 930 640T980 900h220V424z" fill="${PAPER}"/><g stroke="${INK}" stroke-width="6">${rep(5,i=>{const x=1000+i*26-i*i*2,y=300-i*46,w=60+i*46;return `<path d="M${x-10+i*4} ${430+i*70}V${y}h${w+40}v${200+i*90}z" fill="${['#f6d9a0','#f0b9c4','#fbf1dc','#9fd3c0','#f2a33a'][i]}"/>${rep(3+i,k=>`<path d="M${x+i*4} ${y+34+k*52}h${w+22}" stroke-width="9"/>`)}`})}</g>
${rep(13,i=>{const t=i/12,x=(1-t)**2*940+2*(1-t)*t*590+t*t*640,y=426+t*230,s=3+t*13;return `<path d="M${x} ${y}v-${s*7}" stroke="${INK}" stroke-width="${1+t*6}"/><circle cx="${x}" cy="${y-s*7}" r="${s}" fill="#fff6cf" stroke="${INK}" stroke-width="${1+t*4}"/>`})}
<g stroke="${INK}" stroke-width="7">${rep(9,i=>`<path d="M${330+i*42-(i%2)*30} ${880-i*34}l26-50 22 8 18-26 20 50 26 18-40 22z" fill="#8a8296"/>`)}</g>${person(610,700,1.5,RED)}${person(676,706,1.4,YEL)}`,S);
P.sealink=u=>svg('0 0 1200 900',`<defs>${dots('k1'+u,'#3a2a86',4,15)}</defs><rect width="1200" height="900" fill="#241a63"/><rect width="1200" height="560" fill="url(#k1${u})"/><circle cx="790" cy="190" r="96" fill="#ffe9a8"/>${skyline(77,1200,610,40,190,'#120d38','#ffc94a',{lit:.5})}
<rect y="600" width="1200" height="300" fill="${BLUE}"/><path d="${rep(14,i=>`M${680+i%3*30-i*4} ${620+i*20}h${190-i%4*34}v7h-${170-i%4*34}z`)}" fill="#ffe9a8"/>
<g stroke="${PAPER}" stroke-width="3.5" fill="none">${rep(15,i=>`<path d="M600 ${120+i*9}L${570-i*38} ${612-i*2}M600 ${120+i*9}L${630+i*38} ${614+i*2}"/>`)}</g>
<path d="M596 70L506 640 556 900h28L548 640 600 250 652 640 616 900h28l50-260L604 70z" fill="${PAPER}" stroke="${INK}" stroke-width="9" stroke-linejoin="round"/>
<path d="M-10 580L1210 622v42L-10 632z" fill="${YEL}" stroke="${INK}" stroke-width="8"/><path d="M-10 566L1210 608" stroke="${INK}" stroke-width="5"/>${rep(12,i=>`<path d="M${i*104+20} ${572+i*3.6}v-46h14" stroke="${INK}" stroke-width="6" fill="none"/><circle cx="${i*104+38}" cy="${528+i*3.6}" r="8" fill="#fff6cf"/>`)}
<g transform="translate(330 534) rotate(2) scale(.5)">${taxi}</g><g transform="translate(700 547) rotate(2) scale(.5)">${taxi}</g><g transform="translate(60 712)"><path d="M0 40h180l-26 46H28z" fill="${RED}" stroke="${INK}" stroke-width="8"/><path d="M90 40V-40l54 70z" fill="${PAPER}" stroke="${INK}" stroke-width="7"/></g>`,S);
P.gateway=u=>svg('0 0 1200 900',`<defs>${dots('g1'+u,'#18a9cc',4,15)}</defs><rect width="1200" height="900" fill="#7fe0ee"/><rect width="1200" height="600" fill="url(#g1${u})" opacity=".7"/><rect y="640" width="1200" height="260" fill="#e7c78c"/><rect y="600" width="1200" height="60" fill="${BLUE}"/>
<g stroke="${INK}" stroke-width="9" stroke-linejoin="round"><path d="M250 760V330h700v430z" fill="#f2a33a"/><path d="M400 760V230h400v530z" fill="#ffc861"/><path d="M380 230h440v-34H380zM232 330h180v-30H232zM788 330h180v-30H788z" fill="${PAPER}"/>
${[400,480,720,800].map(x=>`<path d="M${x-22} 196v-70h44v70z" fill="#f2a33a"/><path d="M${x-28} 126q28-54 56 0z" fill="${PAPER}"/><path d="M${x} 96v-24"/>`).join('')}
<path d="M470 760V470Q470 370 600 316Q730 370 730 470V760z" fill="#4a2a4a"/><path d="M510 760V486Q510 408 600 364Q690 408 690 486V760z" fill="#9be8f2"/>
<path d="M286 760V540q0-54 48-78 48 24 48 78v220zM818 760V540q0-54 48-78 48 24 48 78v220z" fill="#4a2a4a"/></g><path d="${rep(3,r=>rep(9,i=>`M${440+i*37} ${252+r*20}l9-9 9 9-9 9z`))}" fill="${RED}"/><path d="M510 640h180v24H510z" fill="${BLUE}"/>
<path d="M200 760h800v34H200z" fill="${PAPER}" stroke="${INK}" stroke-width="8"/>${[[470,770,1.1,RED],[560,800,1.2,BLUE],[640,770,1,'#8b3fb0'],[720,806,1.2,YEL],[330,790,1.1,'#2c8f6a']].map(a=>person(...a)).join('')}
<g fill="#4b4660">${rep(16,i=>`<g transform="translate(${250+i*137%720} ${240+i*97%330}) scale(${.9+i%3*.35})">${crow}</g>`)}</g>`,S);
P.dadar=u=>svg('0 0 1200 900',`<defs>${dots('q1'+u,'#d97a00',4,15)}</defs><rect width="1200" height="900" fill="#ffd34d"/><rect width="1200" height="500" fill="url(#q1${u})" opacity=".6"/>${skyline(91,1200,440,60,260,'#e8674e','#7a2230',{lit:.5})}
<g stroke="${INK}" stroke-width="8"><path d="M-10 300h1220v110H-10z" fill="#4b7f94"/><path d="M-10 300h1220v-26H-10z" fill="#2c5568"/><path d="${rep(16,i=>`M${i*78} 300l40 110 38-110`)}" fill="none"/><path d="M200 410v300h36V410zM960 410v300h36V410z" fill="#2c5568"/></g>
<g><path d="M430 292h340v124H430z" fill="${YEL}" stroke="${INK}" stroke-width="10"/><text x="600" y="345" text-anchor="middle" font-family="Mukta" font-weight="800" font-size="50" fill="${INK}">दादर</text><text x="600" y="398" text-anchor="middle" font-family="Dela" font-size="44" fill="${INK}">DADAR</text></g>
${rep(4,r=>rep(13,i=>person(i*98+(r%2)*48+10,500+r*62,1+r*.16,[RED,BLUE,PAPER,'#2c8f6a','#8b3fb0','#f0b9c4'][(i*5+r*3)%6])))}
<g stroke="${INK}" stroke-width="7" stroke-linejoin="round">${rep(4,i=>`<g transform="translate(${40+i*300} ${690+(i%2)*24})"><path d="M120-10v170" stroke-width="10"/><path d="M-20 0Q40-92 120-96Q200-92 260 0q-24-16-46 0-24-16-47 0-24-16-47 0-24-16-47 0-24-16-47 0-24-16-46 0z" fill="${[RED,BLUE,'#2c8f6a','#e55d9c'][i]}"/><path d="M73 0Q84-70 120-96Q156-70 167 0q-24-16-47 0-24-16-47 0z" fill="${PAPER}"/><path d="M-10 160q50-70 130-70t130 70v80H-10z" fill="${i%2?'#ff8a00':YEL}"/>${rep(12,k=>`<circle cx="${14+k%6*42}" cy="${152+(k/6|0)*36-(k%6>0&&k%6<5?26:0)}" r="17" fill="${(k+i)%3?'#ff8a00':'#ffd34d'}" stroke-width="4"/>`)}</g>`)}</g>`,S);
P.local=u=>svg('0 0 1200 900',`<defs>${dots('l1'+u,'#b01d10',4,15)}</defs><rect width="1200" height="900" fill="${RED}"/>${rays(600,430,'#f24a2e',20,1500)}<rect width="1200" height="900" fill="url(#l1${u})" opacity=".5"/>
<path d="M-10 900V640L420 470h360l430 170v260z" fill="#544a63"/><g stroke="${INK}" stroke-width="10">${rep(8,i=>`<path d="M${360-i*i*6-i*16} ${520+i*i*7}H${840+i*i*6+i*16}"/>`)}<path d="M500 470L300 900M700 470L900 900" stroke="#c9c2b4" stroke-width="16"/></g>
<g stroke="${INK}" stroke-width="10" stroke-linejoin="round"><path d="M352 760V240Q352 120 470 112h260q118 8 118 128v520z" fill="${YEL}"/><path d="M352 560h496v200H352z" fill="${PAPER}"/><path d="M352 560h496v46H352z" fill="#8b1f5c"/>
<path d="M392 266q0-52 56-54h128v188H392zM624 212h128q56 2 56 54v134H624z" fill="#1f2b4a"/><path d="M404 226h166v40H404zM630 226h166v40H630z" fill="${INK}"/><path d="M390 470h420v66H390z" fill="${INK}"/><path d="M536 112h128v-38H536z" fill="#4a4456"/><path d="M400 760h400v50H400z" fill="#2b2434"/></g>
<text x="487" y="257" text-anchor="middle" font-family="Mukta" font-weight="700" font-size="32" fill="#ffb02e">8:17 FAST</text><text x="713" y="257" text-anchor="middle" font-family="Mukta" font-weight="700" font-size="32" fill="#ffb02e">चर्चगेट</text>
<circle cx="450" cy="503" r="24" fill="#fff6cf"/><circle cx="750" cy="503" r="24" fill="#fff6cf"/><circle cx="520" cy="503" r="11" fill="${RED}"/><circle cx="680" cy="503" r="11" fill="${RED}"/><path d="M420 290l66 84M650 290l50 60" stroke="${PAPER}" stroke-width="7" opacity=".5"/>
${rep(5,i=>person(270-(i%2)*44,430+i*62,1.15,[BLUE,PAPER,'#2c8f6a',CY,'#f0b9c4'][i])+person(930+(i%2)*44,430+i*62,1.15,[PAPER,BLUE,YEL,'#8b3fb0',CY][i]))}
<g stroke="${PAPER}" stroke-width="8">${rep(14,i=>{const a=i/14*6.28+.2;return `<path d="M${600+Math.cos(a)*560|0} ${400+Math.sin(a)*480|0}L${600+Math.cos(a)*900|0} ${400+Math.sin(a)*760|0}"/>`})}</g>`,S);

const PLACES=[
 {k:'marine',n:'Marine Drive',d:'One long curve of lights. From above it looks like a necklace, so that is what people call it.',a:'He sits here when he needs quiet.'},
 {k:'sealink',n:'Worli Sea Link',d:'Cables, sea wind and a straight run over the water. The one road where the city actually moves.',a:'Best view in Mumbai. No autos allowed.'},
 {k:'gateway',n:'Gateway of India',d:'A stone arch from 1924, a harbour full of boats, and more pigeons than anyone has counted.',a:'He froze the pigeons once. Just to count them.'},
 {k:'dadar',n:'Dadar',d:'Marigolds by the kilo, two railway lines, and everybody walking the other way.',a:'Even frozen, there is no space.'},
 {k:'local',n:'Mumbai Local',d:'The 8:17 fast. You do not board it. It boards you.',a:'He could stop it. He would never dare.'}];

const scene4=()=>svg('0 0 1600 1000',`<defs>${dots('d4','#2b1f74',4,15)}</defs><rect width="1600" height="1000" fill="${NIGHT}"/><rect width="1600" height="700" fill="url(#d4)"/><circle cx="1180" cy="250" r="130" fill="#ffe9a8"/><circle cx="1180" cy="250" r="190" fill="#ffe9a8" opacity=".12"/>
<g data-p=".06">${skyline(131,1600,760,180,560,'#251a66','#6a55c9',{lit:.3})}</g><g data-p=".16">${skyline(151,1600,900,150,430,'#0e0930','#ffc94a',{lit:.6,each:1})}</g>
<path d="M900 940L1640 900v110H900z" fill="${INK}"/><path d="M884 912L1640 872v34L884 948z" fill="#4c4296" stroke="${INK}" stroke-width="8"/>`,S);
const scene5=()=>svg('0 0 1600 1000',`<defs>${dots('d5','#ff9f7a',4.4,16)}</defs><rect width="1600" height="1000" fill="#ffd9b8"/><g>${rays(1240,420,'#ffe7cf',22)}</g><circle cx="1240" cy="420" r="230" fill="${RED}"/><circle cx="1240" cy="420" r="300" fill="url(#d5)"/>
<g data-p=".1">${skyline(171,1600,650,120,400,'#f59a86')}</g><g data-p=".2">${skyline(181,1600,730,70,230,'#c74a6b','#ffd9b8',{lit:.3})}</g>
<path d="M-10 730h1620v280H-10z" fill="#4b3f5c"/><g id="jam"></g>
<path d="M1000 956L1640 922v90H1000z" fill="#2b2140"/><path d="M984 932L1640 896v34L984 968z" fill="${PAPER}" stroke="${INK}" stroke-width="9"/>`,S);
