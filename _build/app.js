{
const views=[...document.querySelectorAll('.view')];
const home=document.getElementById('v-home');
function route(){
  const h=location.hash.slice(1);
  const v=document.getElementById('v-'+h);
  if(v&&v!==home){views.forEach(x=>x.hidden=x!==v);window.scrollTo(0,0);document.title=v.querySelector('h1').textContent+' — Мария Игнатова';return}
  const wasHidden=home.hidden;
  views.forEach(x=>x.hidden=x!==home);
  document.title='Мария Игнатова — графический и издательский дизайнер';
  const t=h&&document.getElementById(h);
  if(t){if(wasHidden){requestAnimationFrame(()=>t.scrollIntoView({behavior:'instant'}))}}else if(wasHidden)window.scrollTo(0,0);
}
addEventListener('hashchange',route);route();
const lb=document.getElementById('lb'),li=lb.querySelector('img');
document.addEventListener('click',e=>{
  const i=e.target.closest('.row .it img, .tall img');
  if(i){li.src=i.src;lb.hidden=false;return}
  if(!lb.hidden&&e.target.closest('#lb'))lb.hidden=true;
});
addEventListener('keydown',e=>{if(e.key==='Escape')lb.hidden=true});
}
