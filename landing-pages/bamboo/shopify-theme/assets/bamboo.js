/* Bamboo Sheets Co. theme behaviour: mobile menu, buy box (colour-filtered gallery, colour + size, bundle cards
   with a colour and size per set), AJAX add to cart, slide-out cart (Shopify-rendered section), sticky add-to-cart bar.
   Bundle prices: the automatic "Buy 1, Get 1 Free" discount frees the cheapest sets, so a bundle costs the sum of its
   `paid` most expensive sets. */
(function () {
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var FORMAT = (window.BambooCart && window.BambooCart.moneyFormat) || '${{amount}}';

  function money(cents) {
    var n = (cents || 0) / 100;
    function fmt(dec, thou, decSep) {
      var parts = n.toFixed(dec).split('.');
      parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, thou);
      return parts.join(decSep);
    }
    return FORMAT.replace(/\{\{\s*(\w+)\s*\}\}/, function (m, key) {
      if (key === 'amount_no_decimals') return fmt(0, ',', '.');
      if (key === 'amount_with_comma_separator') return fmt(2, '.', ',');
      if (key === 'amount_no_decimals_with_comma_separator') return fmt(0, '.', ',');
      return fmt(2, ',', '.');
    }).replace(/<[^>]*>/g, '');
  }

  /* ---------- mobile menu ---------- */
  var menuBtn = $('#menu-btn');
  function closeNav() { document.body.classList.remove('nav-open'); if (menuBtn) menuBtn.setAttribute('aria-expanded', 'false'); }
  if (menuBtn) menuBtn.addEventListener('click', function () {
    var o = document.body.classList.toggle('nav-open');
    menuBtn.setAttribute('aria-expanded', o);
    if (o) { var x = $('[data-close-nav]'); if (x) x.focus(); }
  });
  $$('[data-close-nav], #main-nav a').forEach(function (el) { el.addEventListener('click', closeNav); });
  document.addEventListener('click', function (e) {
    if (document.body.classList.contains('nav-open') && !e.target.closest('#main-nav, #menu-btn')) closeNav();
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(); });

  /* ---------- buy box ---------- */
  $$('[data-buybox]').forEach(function (box) {
    var variants = [];
    try { variants = JSON.parse($('[data-variants]', box).textContent); } catch (e) { variants = []; }
    function find(p, c, s) { for (var i = 0; i < variants.length; i++) { var v = variants[i]; if (v.p === p && v.c === c && v.s === s) return v; } return null; }

    var stage = $('.stage img', box);
    var thumbs = $$('.thumbs button', box);
    var shown = [], cur = 0;
    function visible() { shown = thumbs.filter(function (t) { return !t.hidden; }); if (!shown.length) shown = thumbs; }
    function show(i) {
      if (!shown.length || !stage) return;
      cur = (i + shown.length) % shown.length;
      var t = shown[cur];
      stage.src = t.dataset.full; stage.srcset = t.dataset.srcset || ''; stage.alt = t.dataset.alt || '';
      thumbs.forEach(function (x) { x.removeAttribute('aria-current'); });
      t.setAttribute('aria-current', 'true');
    }
    visible();
    cur = Math.max(0, shown.indexOf($('.thumbs button[aria-current="true"]', box)));
    thumbs.forEach(function (b) { b.addEventListener('click', function () { var i = shown.indexOf(b); if (i > -1) show(i); }); });
    var prev = $('[data-prev]', box), next = $('[data-next]', box);
    if (prev) prev.addEventListener('click', function () { show(cur - 1); });
    if (next) next.addEventListener('click', function () { show(cur + 1); });
    function filterColor(color) {
      var any = thumbs.some(function (t) { return t.dataset.color === color; });
      thumbs.forEach(function (t) { t.hidden = any && t.dataset.color !== color && t.dataset.color !== 'All colours'; });
      visible(); show(0);
      var row = $('.thumbs', box); if (row) row.scrollTo({ left: 0, top: 0 });
    }

    var idInput = $('form[data-bamboo-atc] input[name="id"]', box);
    var btn = $('form[data-bamboo-atc] button[type="submit"]', box);
    var atcPrice = $('[data-atc-price]', box);
    var offers = $('[data-offers]', box);
    var sticky = $('#sticky-atc'), stickyImg = $('#sticky-img'), stickyPrice = sticky && $('[data-sticky-price]', sticky);

    function checked(name) { var r = $('input[name="' + name + '"]:checked', box); return r ? r.value : null; }
    function current() { return find(1, checked('bamboo-color'), checked('bamboo-size')); }

    function markSizes(color) {
      $$('.sizes label.sz', box).forEach(function (l) {
        var inp = $('input', l); var v = find(1, color, inp.value);
        l.classList.toggle('is-out', !v || !v.av);
      });
    }

    /* the selected bundle card's sets as variants (null where the colour/size combination doesn't exist) */
    function cardItems(card) {
      return $$('.o-item', card).map(function (row) {
        var col = $('.o-col', row), size = $('.o-size', row);
        var opt = col.options[col.selectedIndex];
        var group = opt && opt.parentNode && opt.parentNode.tagName === 'OPTGROUP' ? $$('optgroup', col).indexOf(opt.parentNode) + 1 : 1;
        var v = find(group, col.value, size.value);
        col.classList.toggle('err', !v || !v.av);
        return v && v.av ? v : null;
      });
    }
    function bundleTotals(card) {
      var items = cardItems(card), paid = Number(card.dataset.paid || 1);
      var prices = items.map(function (v) { return v ? v.price : 0; }).sort(function (a, b) { return b - a; });
      var total = prices.slice(0, paid).reduce(function (a, b) { return a + b; }, 0);
      var worth = prices.reduce(function (a, b) { return a + b; }, 0);
      return { items: items, total: total, worth: worth, ok: items.every(Boolean) };
    }
    function activeCard() { var r = offers && $('input[name="bamboo-offer"]:checked', offers); return r ? r.closest('.o-card') : null; }

    function update() {
      var v = current();
      var card = activeCard();
      var price = v ? v.price : 0, ok = !!(v && v.av);
      if (v && idInput) idInput.value = v.id;
      var pEl = $('[data-price]', box), cEl = $('[data-compare]', box);
      if (v && pEl) pEl.textContent = money(v.price);
      if (cEl) cEl.textContent = v && v.cmp > v.price ? money(v.cmp) : '';
      if (offers) {
        $$('.o-card', offers).forEach(function (c) {
          var t = bundleTotals(c);
          var tEl = $('[data-o-total]', c), wEl = $('[data-o-worth]', c);
          if (tEl) tEl.textContent = money(t.total);
          if (wEl) wEl.textContent = t.worth > t.total ? money(t.worth) : '';
          c.classList.toggle('is-on', c === card);
          if (c === card) { price = t.total; ok = t.ok; }
        });
      }
      if (atcPrice) atcPrice.textContent = money(price);
      if (btn) btn.disabled = !ok;
      if (stickyPrice) stickyPrice.textContent = money(price);
      if (v && stickyImg && v.t) stickyImg.src = v.t;
    }

    box.addEventListener('change', function (e) {
      var t = e.target;
      if (t.name === 'bamboo-color') {
        var cn = $('[data-color-name]', box); if (cn) cn.textContent = t.value;
        filterColor(t.value); markSizes(t.value);
        if (offers) $$('.o-col', offers).forEach(function (s) {
          /* this product's colours come first in each select */
          var g = $('optgroup', s), opts = g ? $$('option', g) : $$('option', s);
          opts.forEach(function (o) { if (o.value === t.value) o.selected = true; });
        });
      } else if (t.name === 'bamboo-size') {
        var sn = $('[data-size-name]', box); if (sn) sn.textContent = t.value;
        if (offers) $$('.o-size', offers).forEach(function (s) { s.value = t.value; });
      }
      update();
      if (t.name === 'bamboo-color' || t.name === 'bamboo-size') {
        var v = current();
        if (v) try { var u = new URL(location.href); u.searchParams.set('variant', v.id); history.replaceState(null, '', u); } catch (err) {}
      }
    });
    /* a click anywhere on a card (except its selects) chooses it */
    if (offers) offers.addEventListener('click', function (e) {
      var c = e.target.closest('.o-card'); if (!c || e.target.closest('select, .o-items')) return;
      var r = $('input[name="bamboo-offer"]', c); if (r && !r.checked) { r.checked = true; update(); }
    });
    markSizes(checked('bamboo-color'));
    update();

    /* add to cart: the chosen bundle's sets in one request, or the single variant */
    var form = $('form[data-bamboo-atc]', box);
    if (form) form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = $('[data-atc-status]', form);
      var items, card = activeCard();
      if (card) {
        var t = bundleTotals(card);
        if (!t.ok) { showErr(); return; }
        var counts = {}, order = [];
        t.items.forEach(function (v) { if (!counts[v.id]) { counts[v.id] = 0; order.push(v.id); } counts[v.id]++; });
        items = order.map(function (id) { return { id: id, quantity: counts[id] }; });
      } else {
        items = [{ id: Number(idInput.value), quantity: 1 }];
      }
      btn.disabled = true;
      if (status) { status.textContent = ''; status.classList.remove('err'); status.classList.add('vh'); }
      post('/cart/add.js', { items: items })
        .then(function (r) { if (!r.ok) throw new Error('add'); return r.json(); })
        .then(function () {
          var lab = $('[data-label]', btn);
          if (status) status.textContent = form.dataset.added;
          if (lab) { var orig = lab.textContent; lab.textContent = form.dataset.added; setTimeout(function () { lab.textContent = orig; }, 2400); }
          return refresh().then(openCart);
        })
        .catch(showErr)
        .then(function () { update(); });
      function showErr() { if (status) { status.textContent = form.dataset.error; status.classList.add('err'); status.classList.remove('vh'); } }
    });

    /* mobile: swipe the big photo; keep the selected thumbnail in view */
    var st = $('.stage', box), row = $('.thumbs', box);
    if (st) {
      var x0 = null, y0 = 0;
      st.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
      st.addEventListener('touchend', function (e) {
        if (x0 === null) return;
        var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
        if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy)) return;
        show(cur + (dx < 0 ? 1 : -1));
      }, { passive: true });
    }
    if (row) new MutationObserver(function () {
      var t = $('button[aria-current="true"]', row); if (!t) return;
      if (row.scrollWidth > row.clientWidth + 2) row.scrollTo({ left: t.offsetLeft - row.offsetLeft - (row.clientWidth - t.clientWidth) / 2, behavior: 'smooth' });
      else if (row.scrollHeight > row.clientHeight + 2) row.scrollTo({ top: t.offsetTop - row.offsetTop - (row.clientHeight - t.clientHeight) / 2, behavior: 'smooth' });
    }).observe(row, { subtree: true, attributes: true, attributeFilter: ['aria-current'] });
  });

  /* ---------- cart drawer ---------- */
  var drawer = $('#cart-drawer');
  var SECTION = 'bamboo-cart-drawer';
  var lastFocus = null;
  function post(url, body) { return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(body), bambooOwn: true }); }
  function setCount(n) { $$('[data-cart-count]').forEach(function (el) { el.textContent = n; el.setAttribute('data-count', n); }); }
  function refresh() {
    return fetch('/?sections=' + SECTION, { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!drawer || !j[SECTION]) return;
        var doc = new DOMParser().parseFromString(j[SECTION], 'text/html');
        var inner = doc.querySelector('[data-cart-inner]'), now = $('[data-cart-inner]', drawer);
        if (inner && now) { now.innerHTML = inner.innerHTML; now.setAttribute('data-count', inner.getAttribute('data-count')); setCount(inner.getAttribute('data-count')); }
      }).catch(function () {});
  }
  function openCart() {
    if (!drawer) { location.href = '/cart'; return; }
    if (drawer.hidden) lastFocus = document.activeElement;
    drawer.hidden = false; document.body.classList.add('cart-open');
    var x = $('.c-x', drawer); if (x) x.focus({ preventScroll: true });
  }
  function closeCart() {
    if (!drawer || drawer.hidden) return;
    drawer.hidden = true; document.body.classList.remove('cart-open');
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }
  if (drawer) {
    drawer.addEventListener('click', function (e) {
      var c = e.target.closest('[data-close-cart]');
      /* a link with data-close-cart (e.g. "Shop Sheet Sets") closes the drawer and still follows its link */
      if (c) { if (c.tagName !== 'A') e.preventDefault(); closeCart(); return; }
      var q = e.target.closest('button[data-q]');
      if (q) {
        var li = q.closest('.c-line'); if (li) li.classList.add('busy');
        post('/cart/change.js', { id: li.dataset.key, quantity: Number(q.dataset.q) }).then(refresh);
      }
    });
    document.addEventListener('keydown', function (e) {
      if (drawer.hidden) return;
      if (e.key === 'Escape') { closeCart(); return; }
      if (e.key === 'Tab') { /* keep focus inside the open drawer */
        var f = $$('a[href], button:not([disabled]), input, select', $('.panel-c', drawer)).filter(function (el) { return el.offsetParent !== null; });
        if (!f.length) return;
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    });
    /* open the drawer after adds made by other scripts too */
    if (window.fetch) {
      var nativeFetch = window.fetch;
      window.fetch = function (input, init) {
        var url = typeof input === 'string' ? input : (input && input.url) || '';
        var req = nativeFetch.apply(this, arguments);
        if (/\/cart\/add(\.js)?(\?|$)/.test(url) && !(init && init.bambooOwn)) {
          req.then(function (r) { if (r.ok) setTimeout(function () { refresh().then(openCart); }, 150); }).catch(function () {});
        }
        return req;
      };
    }
  }
  $$('[data-open-cart]').forEach(function (b) { b.addEventListener('click', function (e) { if (!drawer) return; e.preventDefault(); openCart(); refresh(); }); });

  /* ---------- sticky bar: shows once the main button scrolls away; its button scrolls back to the bundle picker ---------- */
  var sticky = $('#sticky-atc'), anchor = $('[data-sticky-anchor]');
  if (sticky && anchor) {
    var ticking = false, sBtn = $('.cta', sticky);
    function check() {
      ticking = false;
      var r = anchor.getBoundingClientRect();
      var on = r.bottom < 0;
      if (sticky.classList.contains('on') !== on) {
        sticky.classList.toggle('on', on); sticky.setAttribute('aria-hidden', !on);
        if (sBtn) sBtn.tabIndex = on ? 0 : -1;
      }
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
    window.addEventListener('resize', check);
    check();
    if (sBtn) sBtn.addEventListener('click', function () {
      var target = document.getElementById((sBtn.getAttribute('href') || '').replace('#', ''));
      if (target) setTimeout(function () { var f = target.querySelector('input:checked, input, button'); if (f) f.focus({ preventScroll: true }); }, 600);
    });
  }
})();
