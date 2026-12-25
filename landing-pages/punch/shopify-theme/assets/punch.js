/* Punch Artist Shop theme behaviour: gallery, quantity stepper, AJAX cart + slide-out cart,
   quick add on product cards, sticky offer bar, in-view videos. */
(function () {
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var ROOT = (window.PunchCart && window.PunchCart.root) || '/';
  if (ROOT.slice(-1) !== '/') ROOT += '/';

  /* ---------- buy box: gallery (thumbnails, arrows, swipe) + quantity stepper ---------- */
  $$('[data-buybox]').forEach(function (box) {
    var stageWrap = $('.stage', box), stage = $('.stage img', box), row = $('.thumbs', box);
    var thumbs = $$('.thumbs button', box);
    var cur = 0;
    function show(i) {
      if (!thumbs.length || !stage) return;
      cur = (i + thumbs.length) % thumbs.length;
      var t = thumbs[cur];
      stage.src = t.dataset.full; stage.srcset = t.dataset.srcset || ''; stage.alt = t.dataset.alt || '';
      thumbs.forEach(function (x) { x.removeAttribute('aria-current'); });
      t.setAttribute('aria-current', 'true');
      if (row && row.scrollWidth > row.clientWidth) row.scrollTo({ left: t.offsetLeft - row.offsetLeft - (row.clientWidth - t.clientWidth) / 2, behavior: 'smooth' });
    }
    thumbs.forEach(function (b, i) { b.addEventListener('click', function () { show(i); }); });
    var prev = $('[data-prev]', box), next = $('[data-next]', box);
    if (prev) prev.addEventListener('click', function () { show(cur - 1); });
    if (next) next.addEventListener('click', function () { show(cur + 1); });
    if (stageWrap) {
      var x0 = null, y0 = 0;
      stageWrap.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
      stageWrap.addEventListener('touchend', function (e) {
        if (x0 === null) return;
        var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
        if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy)) return;
        show(dx < 0 ? cur + 1 : cur - 1);
      }, { passive: true });
    }

    var qty = $('[data-qty-input]', box);
    $$('[data-qty]', box).forEach(function (b) {
      b.addEventListener('click', function () {
        if (!qty) return;
        var min = Number(qty.min) || 1, max = Number(qty.max) || 9;
        qty.value = Math.min(max, Math.max(min, (parseInt(qty.value, 10) || min) + Number(b.dataset.qty)));
      });
    });
    if (qty) qty.addEventListener('change', function () {
      var min = Number(qty.min) || 1, max = Number(qty.max) || 9;
      qty.value = Math.min(max, Math.max(min, parseInt(qty.value, 10) || min));
    });
  });

  /* ---------- cart drawer (Shopify-rendered section, re-fetched after every cart change) ---------- */
  var drawer = $('#cart-drawer');
  var countEls = $$('[data-cart-count]');
  var lastFocus = null;
  var SECTION = 'punch-cart-drawer';

  function setCount(n) { countEls.forEach(function (el) { el.textContent = n; el.setAttribute('data-count', n); }); }
  function post(url, body) { return fetch(ROOT + url, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(body), punchOwn: true }); }

  function renderDrawer(html) {
    if (!drawer || !html) return;
    var doc = new DOMParser().parseFromString(html, 'text/html');
    var inner = doc.querySelector('[data-cart-inner]');
    var cur = $('[data-cart-inner]', drawer);
    if (inner && cur) { cur.innerHTML = inner.innerHTML; cur.setAttribute('data-count', inner.getAttribute('data-count')); setCount(inner.getAttribute('data-count')); }
    initCarousel();
  }
  /* After any cart change: re-render the drawer from Shopify (prices, discounts, progress bar, upsells). */
  function refresh() {
    return fetch(ROOT + '?sections=' + SECTION, { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (j) { renderDrawer(j[SECTION]); })
      .catch(function () {});
  }
  function openCart() {
    if (!drawer) { location.href = ROOT + 'cart'; return; }
    if (drawer.hidden) lastFocus = document.activeElement;
    drawer.hidden = false; document.body.classList.add('cart-open');
    var x = $('.c-x', drawer); if (x) x.focus({ preventScroll: true });
  }
  function closeCart() {
    if (!drawer) return;
    drawer.hidden = true; document.body.classList.remove('cart-open');
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  function initCarousel() {
    if (!drawer) return;
    var car = $('[data-carousel]', drawer); if (!car) return;
    var track = $('.c-ups__track', car), dots = $('.c-ups__dots', car);
    var cards = $$('.c-card', track);
    if (!cards.length) { car.hidden = true; return; }
    dots.innerHTML = cards.length > 1 ? cards.map(function () { return '<i></i>'; }).join('') : '';
    function update() {
      var w = cards[0].getBoundingClientRect().width + 12;
      var i = Math.round(track.scrollLeft / w);
      $$('i', dots).forEach(function (d, k) { d.classList.toggle('on', k === i); });
      var prev = $('[data-car="-1"]', car), next = $('[data-car="1"]', car);
      if (prev) prev.disabled = track.scrollLeft < 4;
      if (next) next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
    }
    track.addEventListener('scroll', update, { passive: true });
    update();
  }

  if (drawer) {
    drawer.addEventListener('click', function (e) {
      if (e.target.closest('[data-close-cart]')) { closeCart(); return; }
      var nav = e.target.closest('[data-car]');
      if (nav) { var tr = $('.c-ups__track', drawer); var c = $('.c-card', tr); tr.scrollBy({ left: Number(nav.dataset.car) * ((c ? c.getBoundingClientRect().width : 300) + 12), behavior: 'smooth' }); return; }
      var q = e.target.closest('button[data-q]');
      if (q) {
        var li = q.closest('.c-line'); li.classList.add('busy');
        post('cart/change.js', { id: li.dataset.key, quantity: Number(q.dataset.q) }).then(refresh, refresh);
      }
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !drawer.hidden) closeCart(); });
    initCarousel();
  }

  /* Quick add: product cards on the page and the upsell cards inside the drawer. */
  document.addEventListener('click', function (e) {
    var add = e.target.closest && e.target.closest('[data-quick-add]');
    if (!add || !add.dataset.variant) return;
    e.preventDefault();
    var card = add.closest('.card, .c-card');
    add.disabled = true; if (card) card.classList.add('busy');
    post('cart/add.js', { items: [{ id: Number(add.dataset.variant), quantity: 1 }] })
      .then(function (r) { if (!r.ok) throw new Error('add'); return refresh(); })
      .then(openCart)
      .catch(function () {})
      .then(function () { add.disabled = false; if (card) card.classList.remove('busy'); });
  });

  /* Open the slide-out cart after any other add to cart on the page (for example an app's button). */
  if (window.fetch && drawer) {
    var nativeFetch = window.fetch;
    window.fetch = function (input, init) {
      var url = typeof input === 'string' ? input : (input && input.url) || '';
      var req = nativeFetch.apply(this, arguments);
      if (/\/cart\/add(\.js)?(\?|$)/.test(url) && !(init && init.punchOwn)) {
        req.then(function (r) { if (r.ok) setTimeout(function () { refresh().then(openCart); }, 150); }).catch(function () {});
      }
      return req;
    };
  }
  $$('[data-open-cart]').forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); openCart(); refresh(); }); });

  $$('form[data-punch-atc]').forEach(function (form) {
    var btn = $('button[type="submit"]', form);
    var status = $('[data-atc-status]', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (btn) btn.disabled = true;
      if (status) { status.textContent = ''; status.classList.remove('err'); status.classList.add('vh'); }
      fetch(ROOT + 'cart/add.js', { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form), punchOwn: true })
        .then(function (r) { if (!r.ok) throw new Error('add'); return r.json(); })
        .then(function () {
          if (status) status.textContent = form.dataset.added;
          if (btn) { var lab = $('[data-label]', btn); if (lab) { var orig = lab.textContent; lab.textContent = form.dataset.added; setTimeout(function () { lab.textContent = orig; }, 2400); } }
          return refresh().then(openCart);
        })
        .catch(function () {
          if (status) { status.textContent = form.dataset.error; status.classList.add('err'); status.classList.remove('vh'); }
        })
        .then(function () { if (btn) btn.disabled = false; });
    });
  });

  /* ---------- sticky offer bar: shows once the main button scrolls away; its button scrolls back to the offer ---------- */
  var sticky = $('#sticky-atc'), anchor = $('[data-sticky-anchor]');
  if (sticky && anchor) {
    var ticking = false;
    var stickyBtn = $('.cta', sticky);
    function check() {
      ticking = false;
      var on = anchor.getBoundingClientRect().bottom < 0;
      if (sticky.classList.contains('on') !== on) {
        sticky.classList.toggle('on', on); sticky.setAttribute('aria-hidden', !on);
        if (stickyBtn) stickyBtn.tabIndex = on ? 0 : -1;
      }
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
    window.addEventListener('resize', check);
    check();
    if (stickyBtn) stickyBtn.addEventListener('click', function () {
      var target = document.getElementById(stickyBtn.getAttribute('href').replace('#', ''));
      if (target) setTimeout(function () { var f = target.querySelector('button[type="submit"]'); if (f) f.focus({ preventScroll: true }); }, 600);
    });
  }

  /* ---------- videos marked data-inview play only while they are on screen ---------- */
  var vids = $$('video[data-inview]');
  if (vids.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var v = en.target;
        if (en.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        else v.pause();
      });
    }, { threshold: 0.35 });
    vids.forEach(function (v) { v.muted = true; io.observe(v); });
  }
})();
