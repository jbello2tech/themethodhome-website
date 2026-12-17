(function(){
  // New Year Reset banner: shows through Jan 31, 2027, dismissible (remembered per browser).
  if (new Date() > new Date(2027, 0, 31, 23, 59, 59)) return;
  try { if (localStorage.getItem('tmhPromoNY27') === '1') return; } catch (e) {}
  var header = document.querySelector('header.site');
  if (!header) return;
  var target = document.getElementById('contact') ? '#contact' : '/#contact';
  var bar = document.createElement('div');
  bar.className = 'promo-bar';
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', 'Announcement');
  bar.innerHTML = '<div class="promo-in wrap"><p><strong>New Year Reset.</strong> <span class="promo-long">January is Get Organized Month. </span>Start 2027 with one room that works.</p>' +
    '<a class="promo-cta" href="' + target + '">Book a free walkthrough <span aria-hidden="true">&rarr;</span></a>' +
    '<button class="promo-x" type="button" aria-label="Dismiss announcement">&times;</button></div>';
  header.parentNode.insertBefore(bar, header);
  bar.querySelector('.promo-cta').addEventListener('click', function(){
    if (window.gtag) gtag('event', 'promo_click', {promo: 'new_year_reset'});
  });
  bar.querySelector('.promo-x').addEventListener('click', function(){
    bar.remove();
    try { localStorage.setItem('tmhPromoNY27', '1'); } catch (e) {}
  });
})();

(function(){
  // On a refresh, always start at the top (ignore saved scroll and any #section in the address).
  // Fresh visits to a shared link like /#contact still jump to that section.
  var nav = window.performance && performance.getEntriesByType ? performance.getEntriesByType('navigation')[0] : null;
  var isReload = nav ? nav.type === 'reload' : (performance.navigation && performance.navigation.type === 1);
  if (!isReload) return;
  if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
  if (location.hash) history.replaceState(null, '', location.pathname + location.search);
  var top = function(){ window.scrollTo(0, 0); };
  top();
  window.addEventListener('load', function(){ top(); setTimeout(top, 0); });
})();

(function(){
  // mobile menu
  var toggle = document.getElementById('navToggle');
  var mobile = document.getElementById('navMobile');
  function closeMenu(){ mobile.hidden = true; toggle.setAttribute('aria-expanded', 'false'); }
  toggle.addEventListener('click', function(){
    var open = mobile.hidden;
    mobile.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
  });
  mobile.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', closeMenu); });
  window.addEventListener('resize', function(){ if (window.innerWidth > 900) closeMenu(); });
})();

(function(){
  var QUOTE_API = "https://themethodhome-reviews.the-method-home.workers.dev";
  var form = document.getElementById('quoteForm'), done = document.getElementById('done');
  if (!form) return;
  var space = document.getElementById('space'), msg = document.getElementById('quoteMsg');
  var btn = document.getElementById('submitBtn');
  var tq = document.getElementById('tabQuote'), ta = document.getElementById('tabAsk');
  var mode = 'quote';

  var msgLbl = document.getElementById('msgLabel');
  var quoteLabelHTML = msgLbl.innerHTML, quoteBtnText = btn.textContent;
  function setMode(m){
    mode = m;
    tq.setAttribute('aria-selected', String(m === 'quote'));
    ta.setAttribute('aria-selected', String(m === 'ask'));
    document.querySelectorAll('.quote-only').forEach(function(el){ el.hidden = m !== 'quote'; });
    if (m === 'quote') { msgLbl.innerHTML = quoteLabelHTML; btn.textContent = quoteBtnText; }
    else { msgLbl.textContent = 'Your question'; btn.textContent = 'Send Question'; }
    document.getElementById('message').required = m === 'ask';
  }
  tq.addEventListener('click', function(){ setMode('quote'); });
  ta.addEventListener('click', function(){ setMode('ask'); });

  document.querySelectorAll('[data-space]').forEach(function(el){
    el.addEventListener('click', function(){
      setMode('quote');
      form.hidden = false; done.hidden = true;
      space.value = el.getAttribute('data-space');
    });
  });

  function showMsg(text){ msg.textContent = text; msg.hidden = false; }

  form.addEventListener('submit', function(ev){
    ev.preventDefault();
    msg.hidden = true;
    var loc = document.getElementById('location').value;
    if (!loc){ showMsg('Please choose New York City or Orlando, FL.'); return; }
    var ts = form.querySelector('[name="cf-turnstile-response"]');
    var name = document.getElementById('name').value;
    var payload = {
      name: name,
      email: document.getElementById('email').value,
      phone: mode === 'quote' ? document.getElementById('phone').value : '',
      location: loc,
      spaceType: mode === 'quote' ? space.value : 'Quick question',
      message: document.getElementById('message').value,
      website: document.getElementById('quoteWebsite').value,
      turnstileToken: ts ? ts.value : ''
    };
    btn.disabled = true;
    fetch(QUOTE_API + '/api/quote', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload)})
      .then(function(res){ return res.json().then(function(data){ return {ok: res.ok, data: data}; }); })
      .then(function(r){
        btn.disabled = false;
        if (!r.ok){
          showMsg(r.data.error || 'That didn’t go through. Please try again, or email us directly.');
          if (window.turnstile) try { window.turnstile.reset(); } catch(e){}
          return;
        }
        var inbox = loc === 'NY' ? 'InfoNY@themethodhome.com' : 'InfoFL@themethodhome.com';
        var first = name.trim().split(/\s+/)[0] || 'there';
        document.getElementById('doneTitle').textContent = mode === 'quote' ? 'Request received.' : 'Question received.';
        document.getElementById('doneText').textContent = 'Thanks, ' + first + '. Here’s what happens next:';
        document.getElementById('doneSteps').innerHTML = mode === 'quote'
          ? '<li>Watch for an email from <strong>' + inbox + '</strong> within one business day.</li><li>We’ll set up your free walkthrough.</li><li>You’ll get a fixed quote after the visit.</li>'
          : '<li>Watch for an answer from <strong>' + inbox + '</strong> within one business day.</li><li>If a quote makes sense, we’ll offer a walkthrough time.</li>';
        form.hidden = true; done.hidden = false;
        if (window.gtag) gtag('event', 'generate_lead', {form: mode, location: loc});
      })
      .catch(function(){
        btn.disabled = false;
        showMsg('That didn’t go through. Please try again, or email us directly.');
      });
  });

  document.getElementById('againBtn').addEventListener('click', function(){
    form.reset(); setMode(mode);
    if (window.turnstile) try { window.turnstile.reset(); } catch(e){}
    form.hidden = false; done.hidden = true;
  });

  var bar = document.getElementById('mobileBar'), contact = document.getElementById('contact');
  if (bar && contact && 'IntersectionObserver' in window){
    new IntersectionObserver(function(en){ bar.classList.toggle('is-hidden', en[0].isIntersecting); }, {threshold:.15}).observe(contact);
  }
})();

(function(){
  // Reviews stay hidden (section + nav links) until at least one is approved.
  var gated = document.querySelectorAll('[data-reviews]');
  var list = document.getElementById('homeReviewList');
  if (!gated.length && !list) return;
  function esc(s){ var d = document.createElement('div'); d.textContent = s == null ? '' : String(s); return d.innerHTML; }
  var star = '<polygon points="12 2 15.09 8.63 22 9.24 16.5 14.14 18.18 21 12 17.27 5.82 21 7.5 14.14 2 9.24 8.91 8.63"/>';
  fetch('/reviews.json', {cache:'no-store'})
    .then(function(res){ return res.json(); })
    .then(function(reviews){
      if (!reviews || !reviews.length) return;
      gated.forEach(function(el){ el.hidden = false; });
      if (!list) return;
      list.className = 'review-grid';
      list.innerHTML = reviews.slice(0, 3).map(function(r){
        var stars = '';
        for (var i = 1; i <= 5; i++) stars += '<svg viewBox="0 0 24 24"' + (i <= r.rating ? '' : ' class="empty"') + '>' + star + '</svg>';
        var loc = r.location === 'FL' ? 'Orlando, FL' : 'New York, NY';
        return '<div class="review-card"><div class="stars" aria-label="' + r.rating + ' out of 5 stars">' + stars + '</div>' +
          '<p class="review-text clamp">' + esc(r.text) + '</p>' +
          '<button type="button" class="read-more" hidden>Read more</button>' +
          '<p class="review-meta">' + esc(r.name) + ' &middot; ' + loc + '</p></div>';
      }).join('');
      list.querySelectorAll('.review-card').forEach(function(card){
        var p = card.querySelector('.review-text'), b = card.querySelector('.read-more');
        if (p.scrollHeight > p.clientHeight + 2){
          b.hidden = false;
          b.addEventListener('click', function(){
            var open = p.classList.toggle('clamp');
            b.textContent = open ? 'Read more' : 'Show less';
          });
        }
      });
      var ctas = document.getElementById('reviewCtas'); if (ctas) ctas.hidden = false;
    })
    .catch(function(){});
})();

(function(){
  // Gentle fade-in for sections below the fold. Content above the fold is never hidden.
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var els = document.querySelectorAll('main section:not(.hero) .section-head, main section:not(.hero) .service-grid, main section:not(.hero) .process-list, main section:not(.hero) .svc-list, main section:not(.hero) .founder-card, main section:not(.hero) .proof, main section:not(.hero) .why, main section:not(.hero) .region-grid, main section:not(.hero) .faq-list, main section:not(.hero) .consult, main section:not(.hero) .ba-pair, .ba-cta, .inspo-copy, #contact .wrap > *, .hx-head, .hx-bento, .hx-consult, .hx-method-intro, .hx-steps, .hx-work-copy, .ba-stage, .hx-quote, .hx-team, .hx-cities, #faq .hx-h2, .hx-faq, .lx-mani blockquote, .lx-rows, .lx-steps, .lx-ba, .lx-found, .lx-cities, .lx-faq');
  var vh = window.innerHeight;
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {rootMargin:'0px 0px -8% 0px', threshold:.08});
  els.forEach(function(el){
    if (el.getBoundingClientRect().top < vh) return;
    el.classList.add('rv'); io.observe(el);
  });
})();
(function(){
  var art = document.getElementById('closetArt');
  var status = document.getElementById('closetStatus');
  var step = document.getElementById('closetStep');
  if (!art || !status || !step) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var steps = [[0, 'Measuring the space'], [700, 'Hanging what you wear'], [1600, 'Folding and stacking'], [2500, 'Bins, drawers and shoes'], [3400, 'Labeling every zone'], [4300, 'Everything in its place']];
  var timers = [];
  function play(){
    timers.forEach(clearTimeout); timers = [];
    art.classList.add('reset');
    status.classList.add('working');
    void art.getBoundingClientRect();
    requestAnimationFrame(function(){ art.classList.remove('reset'); });
    steps.forEach(function(s, i){
      timers.push(setTimeout(function(){
        step.textContent = s[1];
        status.classList.toggle('working', i < steps.length - 1);
      }, s[0]));
    });
    timers.push(setTimeout(play, 9000));
  }
  var started = false;
  function start(){ if (!started){ started = true; play(); } }
  if ('IntersectionObserver' in window){
    new IntersectionObserver(function(en){ if (en[0].isIntersecting) start(); }, {threshold:.3}).observe(art);
  } else { start(); }
})();

(function(){
  // Before/after toggle on the homepage (#work).
  var stage = document.getElementById('baStage'), tag = document.getElementById('baTag');
  if (!stage) return;
  var btns = document.querySelectorAll('[data-ba]');
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var v = b.getAttribute('data-ba');
      stage.setAttribute('data-view', v);
      btns.forEach(function(x){ x.setAttribute('aria-pressed', String(x === b)); });
      if (tag){ tag.textContent = v === 'after' ? 'After' : 'Before'; tag.classList.toggle('ba-tag-after', v === 'after'); }
    });
  });
})();
