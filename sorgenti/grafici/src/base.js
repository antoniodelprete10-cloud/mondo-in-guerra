const $=(s,r=document)=>r.querySelector(s),RM=matchMedia("(prefers-reduced-motion:reduce)").matches,N=n=>String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g,"."),DEC=(n,k=1)=>n.toFixed(k).replace(".",","),F='"Libre Franklin",Arial,sans-serif',CI="#2fd0ee",RO="#f0483e",GI="#f2c14b",ease=t=>t<0?0:t>1?1:1-Math.pow(1-t,3);
const IM={};for(const k in FL){IM[k]=new Image();IM[k].src=FL[k]}
function tela(cv,h){const w=cv.clientWidth,D=Math.min(2,devicePixelRatio||1);if(cv.width!=Math.round(w*D)||cv.height!=Math.round(h*D)){cv.style.height=h+"px";cv.width=Math.round(w*D);cv.height=Math.round(h*D)}const c=cv.getContext("2d");c.setTransform(D,0,0,D,0,0);c.clearRect(0,0,w,h);return[c,w]}
// parte quando il grafico entra nello schermo
function entra(el,fn){if(!("IntersectionObserver"in window))return fn();const o=new IntersectionObserver(e=>{if(e.some(q=>q.isIntersecting)){o.disconnect();fn()}},{threshold:.15});o.observe(el)}
function larg(el,fn){let w=el.clientWidth;new ResizeObserver(()=>{const q=el.clientWidth;if(q&&q!=w){w=q;fn()}}).observe(el)}
function tipo(T,S,x,y,h){T.innerHTML=h;T.hidden=false;const w=S.clientWidth;T.style.maxWidth=Math.min(270,w-16)+"px";const q=T.offsetWidth,a=T.offsetHeight;T.style.left=Math.max(8,Math.min(w-q-8,x-q/2))+"px";T.style.top=(y-a-14<4?y+18:y-a-14)+"px"}
let uh=0;function altezza(){const q=Math.ceil($("#radar").getBoundingClientRect().height);if(q!=uh){uh=q;parent!==window&&parent.postMessage({sentinel:"radar-qn",type:"height",height:q},"*")}}
addEventListener("load",()=>{altezza();new ResizeObserver(altezza).observe($("#radar"))});
addEventListener("message",e=>{const m=e.data;if(e.source!==parent||!m||m.sentinel!="radar-qn"||m.type!="theme")return;if(m.theme=="light"||m.theme=="dark")document.documentElement.dataset.theme=m.theme;if(typeof m.bg=="string"&&/^(#[0-9a-f]{3,8}|rgba?\([\d\s.,%]+\))$/i.test(m.bg))document.body.style.background=m.bg});
