(function(){
  var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var SECTION='na-cart-drawer';
  function init(){
    // gallery
    var main=$('[data-gal-main]'),thumbs=$$('.gal-thumb');
    if(main){
      var n=main.children.length,cur=0;
      function go(i){i=(i+n)%n;main.scrollTo({left:main.clientWidth*i,behavior:'smooth'})}
      thumbs.forEach(function(t){t.addEventListener('click',function(){go(+t.dataset.i)})});
      var pv=$('[data-gal-prev]'),nx=$('[data-gal-next]');
      if(pv)pv.addEventListener('click',function(){go(cur-1)});if(nx)nx.addEventListener('click',function(){go(cur+1)});
      var tick;main.addEventListener('scroll',function(){clearTimeout(tick);tick=setTimeout(function(){cur=Math.round(main.scrollLeft/main.clientWidth);thumbs.forEach(function(t,k){t.classList.toggle('on',k===cur);if(k===cur){var tp=t.parentNode;tp.scrollTo({left:t.offsetLeft-tp.offsetLeft-tp.clientWidth/2+t.clientWidth/2,behavior:'smooth'})}})},60)},{passive:true});
    }
    // bundle tiles
    var form=$('[data-na-atc]');
    function sync(){
      var r=$('input[name="id"]:checked',form);if(!r)return;
      $$('.opt',form).forEach(function(l){l.classList.toggle('on',l.contains(r))});
      $('[data-price]',form).textContent=r.dataset.price;$('[data-compare]',form).textContent=r.dataset.compare||'';
      $('[data-pct]',form).textContent=(+r.dataset.pct>0)?(r.dataset.pct+'%'):'';
      var lead=$('[data-price-lead]',form);lead.textContent=r.dataset.save?(lead.dataset.tpl||'').replace('[price]',r.dataset.each).replace('[amount]',r.dataset.save):'';
    }
    if(form){
      form.addEventListener('change',sync);sync();
      form.addEventListener('submit',function(e){
        e.preventDefault();var btn=$('button[type=submit]',form),st=$('[data-atc-status]',form);st.textContent='';btn.disabled=true;
        var id=$('input[name="id"]:checked',form).value;
        fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({items:[{id:+id,quantity:1}]})})
          .then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(){return refresh()}).then(openCart)
          .catch(function(){st.textContent=form.dataset.error}).then(function(){btn.disabled=false});
      });
    }
    // sticky bar
    var anchor=$('[data-sticky-anchor]'),sticky=$('#sticky-atc');
    if(anchor&&sticky&&'IntersectionObserver' in window){new IntersectionObserver(function(en){var e=en[0];sticky.hidden=e.isIntersecting||e.boundingClientRect.top>0},{threshold:0}).observe(anchor)}
    // carousels
    $$('[data-car]').forEach(function(car){
      var tr=$('[data-car-track]',car),bar=$('[data-car-bar]',car);
      function step(d){var c=tr.firstElementChild;if(!c)return;tr.scrollBy({left:d*(c.getBoundingClientRect().width+16),behavior:'smooth'})}
      $('[data-car-prev]',car).addEventListener('click',function(){step(-1)});$('[data-car-next]',car).addEventListener('click',function(){step(1)});
      function upd(){var max=tr.scrollWidth-tr.clientWidth;var p=max>0?tr.scrollLeft/max:1;bar.style.width=(20+80*p)+'%'}
      tr.addEventListener('scroll',upd,{passive:true});upd();
    });
    // menu
    var menu=$('#na-menu'),mo=$('[data-menu-open]');
    function setMenu(open){if(!menu)return;menu.hidden=!open;if(mo)mo.setAttribute('aria-expanded',open?'true':'false');document.documentElement.style.overflow=open?'hidden':''}
    if(mo)mo.addEventListener('click',function(){setMenu(true)});
    if(menu){menu.addEventListener('click',function(e){if(e.target.closest('[data-menu-close]')||e.target.closest('a'))setMenu(false)})}
    document.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
    // cart
    document.addEventListener('click',function(e){
      var t=e.target;
      if(t.closest('[data-open-cart]')){e.preventDefault();refresh().then(openCart);return}
      if(t.closest('[data-close-cart]')){closeCart();return}
      var u=t.closest('[data-up-add]');
      if(u){u.disabled=true;fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({items:[{id:+u.dataset.upAdd,quantity:1}]})}).then(refresh,function(){u.disabled=false});return}
      var q=t.closest('[data-qty]');
      if(q){var line=q.closest('.c-line');if(!line)return;
        fetch('/cart/change.js',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({id:line.dataset.key,quantity:+q.dataset.qty})}).then(refresh)}
    });
    document.addEventListener('keydown',function(e){if(e.key==='Escape')closeCart()});
  }
  function openCart(){var d=$('#cart-drawer');if(d){d.hidden=false;document.documentElement.style.overflow='hidden'}}
  function closeCart(){var d=$('#cart-drawer');if(d){d.hidden=true;document.documentElement.style.overflow=''}}
  function refresh(){
    return fetch('/?sections='+SECTION,{headers:{'Accept':'application/json'}}).then(function(r){return r.json()}).then(function(j){
      var tmp=document.createElement('div');tmp.innerHTML=j[SECTION]||'';var ni=$('[data-cart-inner]',tmp),cur=$('[data-cart-inner]');
      if(ni&&cur){cur.innerHTML=ni.innerHTML;cur.dataset.count=ni.dataset.count;$$('[data-cart-count]').forEach(function(c){c.textContent=ni.dataset.count})}
    }).catch(function(){});
  }
  if(document.readyState!=='loading')init();else document.addEventListener('DOMContentLoaded',init);
})();
