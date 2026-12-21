{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const top=$('.top'),fab=$('#fab'),modal=$('#modal'),ms=$('#mscroll'),menu=$('#menu'),mb=$('#mb');
/* split headline into words */
$$('.split').forEach(h=>{const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/( +)/).forEach(w=>{if(!w)return;if(/^ +$/.test(w)){f.append(w);return}const o=document.createElement('span');o.className='w';const i=document.createElement('span');i.textContent=w;o.append(i);f.append(o)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('w'))walk(c)})};walk(h);
  h.querySelectorAll('.w>span').forEach((s,i)=>s.style.transitionDelay=(.08*i+.15)+'s');requestAnimationFrame(()=>setTimeout(()=>h.classList.add('in'),60))});
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',root:null});
const ioM=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ioM.unobserve(e.target)}}),{root:ms,rootMargin:'0px 0px -8% 0px'});
$$('main .rv, .final .rv').forEach((el,i)=>{el.style.transitionDelay=((i%4)*.07)+'s';io.observe(el)});
/* counters */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;cio.unobserve(e.target);const b=e.target,n=+b.dataset.n;let t0;const st=t=>{t0??=t;const k=Math.min(1,(t-t0)/1200);b.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(st)};requestAnimationFrame(st)}),{threshold:.6});
$$('.facts b').forEach(b=>cio.observe(b));
/* header + fab */
const onS=()=>{const y=scrollY;top.classList.toggle('sc',y>20);fab.classList.toggle('on',y>innerHeight*.9&&!modal.classList.contains('open'))};addEventListener('scroll',onS,{passive:true});onS();
/* menu */
const scrim=$('#scrim');
const setMenu=o=>{menu.hidden=false;scrim.hidden=false;requestAnimationFrame(()=>{menu.classList.toggle('open',o);scrim.classList.toggle('on',o)});mb.setAttribute('aria-expanded',o);mb.textContent=o?'( Закрыть )':'( Меню )';document.body.classList.toggle('lock',o||modal.classList.contains('open'))};
mb.addEventListener('click',()=>setMenu(!menu.classList.contains('open')));
$('#mclose').addEventListener('click',()=>setMenu(false));scrim.addEventListener('click',()=>setMenu(false));
menu.addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false)});
/* filters */
$$('.f').forEach(b=>b.addEventListener('click',()=>{$$('.f').forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;$$('.card').forEach(c=>{const show=f==='all'||c.dataset.cat===f;c.classList.toggle('gone',!show);if(show){c.classList.remove('in');requestAnimationFrame(()=>c.classList.add('in'))}})}));
/* price tabs */
$$('.tab').forEach(b=>b.addEventListener('click',()=>{$$('.tab').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-selected',x===b)});$$('.pane').forEach(p=>p.hidden=p.id!==b.dataset.t);$$('#'+b.dataset.t+' .prow').forEach((r,i)=>r.style.animationDelay=(i*.04)+'s')}));
/* case modal via hash */
const cases=$$('.case');let lastY=0;
function route(){
  const h=location.hash.slice(1),c=document.getElementById('c-'+h);
  if(c){if(!modal.classList.contains('open'))lastY=scrollY;cases.forEach(x=>x.hidden=x!==c);modal.hidden=false;requestAnimationFrame(()=>modal.classList.add('open'));document.body.classList.add('lock');ms.scrollTop=0;fab.classList.remove('on');
    document.title=c.querySelector('h1').textContent+' — Мария Игнатова';c.querySelectorAll('.body>*').forEach(el=>{el.classList.add('rv');ioM.observe(el)});return}
  if(modal.classList.contains('open')){modal.classList.remove('open');document.body.classList.remove('lock');document.title='Мария Игнатова — графический и издательский дизайнер';
    const t=h&&document.getElementById(h);if(t)setTimeout(()=>t.scrollIntoView({behavior:'smooth'}),350);else scrollTo(0,lastY)}
}
addEventListener('hashchange',route);route();
$('#back').addEventListener('click',()=>{location.hash='works'});
ms.addEventListener('click',e=>{const a=e.target.closest('a[data-scroll]');if(a){e.preventDefault();const t=document.getElementById(a.getAttribute('href').slice(1));t&&t.scrollIntoView({behavior:'smooth'})}});
/* copy email */
const toast=$('#toast');$('#copy').addEventListener('click',async e=>{const v=e.currentTarget.dataset.v;try{await navigator.clipboard.writeText(v);toast.textContent='Почта скопирована'}catch(_){toast.textContent=v}toast.hidden=false;clearTimeout(toast._t);toast._t=setTimeout(()=>toast.hidden=true,2200)});
/* lightbox */
const lb=$('#lb'),li=lb.querySelector('img');
document.addEventListener('click',e=>{const i=e.target.closest('.row .it img, .tall img');if(i){li.src=i.src;lb.hidden=false;return}if(!lb.hidden&&e.target.closest('#lb'))lb.hidden=true});
addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(!lb.hidden){lb.hidden=true;return}if(menu.classList.contains('open')){setMenu(false);return}if(modal.classList.contains('open'))location.hash='works'});
}
