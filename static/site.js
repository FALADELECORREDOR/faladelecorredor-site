(function(){
  // menu mobile
  var btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
  if(btn){btn.addEventListener('click',function(){var o=nav.classList.toggle('open');btn.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';});}
  if(nav){nav.addEventListener('click',function(ev){if(ev.target.closest('a')&&nav.classList.contains('open')){nav.classList.remove('open');btn.setAttribute('aria-expanded',false);document.body.style.overflow='';}});}
  // borda do header ao rolar
  var hdr=document.querySelector('.hdr');
  addEventListener('scroll',function(){hdr.classList.toggle('scrolled',scrollY>40)},{passive:true});
  // barra de promoções
  var P=window.PROMOS||[],i=0,el=document.getElementById('promo');
  if(el&&P.length>1&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    setInterval(function(){i=(i+1)%P.length;el.style.opacity=0;setTimeout(function(){el.innerHTML='';el.append(P[i].text+' ');var a=document.createElement('a');a.href=(window.PREF||"")+P[i].link;a.textContent=P[i].cta;el.append(a);el.style.opacity=1},300)},5000);
  }
  // setas dos trilhos
  document.querySelectorAll('[data-rail]').forEach(function(b){b.addEventListener('click',function(){var r=document.getElementById(b.dataset.rail);r.scrollBy({left:r.clientWidth*0.8*b.dataset.dir,behavior:'smooth'})})});
  // copiar cupom / e-mail
  document.querySelectorAll('[data-code]').forEach(function(b){b.addEventListener('click',function(){
    var t=b.dataset.code,old=b.textContent;
    var done=function(){b.textContent='Copiado';setTimeout(function(){b.textContent=old},1600)};
    if(navigator.clipboard){navigator.clipboard.writeText(t).then(done,function(){prompt('Copie:',t)})}else{prompt('Copie:',t)}
  })});
  // esconder promoções vencidas (fim do dia, horário de Brasília)
  var now=new Date();
  document.querySelectorAll('[data-until]').forEach(function(n){var u=new Date(n.dataset.until+'T23:59:59-03:00');if(now>u)n.hidden=true});
})();
(function(){
  // aparecer ao rolar
  var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.25});
  document.querySelectorAll('.reveal').forEach(function(n){io.observe(n)});
  // marcos: rolagem vertical vira horizontal
  var sec=document.querySelector('.v-marcos');if(!sec)return;
  var pin=sec.querySelector('.pin'),tr=sec.querySelector('.mk-track'),inn=sec.querySelector('.pin-in');
  function size(){if(innerWidth<=760){pin.style.height='';tr.style.transform='';return}
    var dist=tr.offsetLeft+tr.scrollWidth-innerWidth+60;
    pin.style.height=(innerHeight+Math.max(dist,0))+'px';sec.dataset.dist=Math.max(dist,0)}
  function move(){if(innerWidth<=760)return;var r=pin.getBoundingClientRect(),d=+sec.dataset.dist||0;var p=Math.min(Math.max(-r.top,0),d);tr.style.transform='translateX('+(-p)+'px)'}
  size();addEventListener('resize',function(){size();move()});addEventListener('scroll',move,{passive:true});addEventListener('load',function(){size();move()});
})();
