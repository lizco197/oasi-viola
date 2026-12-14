(function () {
  const trigger = document.getElementById('apri-video-distillatore');
  const dialog = document.getElementById('video-distillatore');
  if (!trigger || !dialog || typeof dialog.showModal !== 'function' || location.protocol === 'file:') return;

  const video = dialog.querySelector('video');
  const status = dialog.querySelector('[role="status"]');
  let loading = false;

  async function playVideo() {
    try {
      await video.play();
    } catch (error) {
      if (error.name !== 'NotAllowedError' || !dialog.open || video.muted) return;
      video.muted = true;
      await video.play().catch(() => {});
    }
  }

  trigger.setAttribute('aria-haspopup', 'dialog');
  trigger.addEventListener('click', async (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    dialog.showModal();
    if (video.hasAttribute('src')) {
      await playVideo();
      return;
    }
    if (loading) return;

    loading = true;
    status.textContent = 'Caricamento del video…';
    status.hidden = false;
    try {
      // Un file locale al browser permette di scorrere il video anche se il server
      // di file statici non risponde alle richieste di intervalli di byte.
      const response = await fetch(trigger.href);
      if (!response.ok) throw new Error('Video non disponibile');
      video.src = URL.createObjectURL(await response.blob());
      video.hidden = false;
      status.hidden = true;
      if (dialog.open) await playVideo();
    } catch {
      status.textContent = 'Impossibile caricare il video. Chiudi la finestra e riprova.';
    } finally {
      loading = false;
    }
  });

  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => video.pause());
})();

(function () {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGsap = typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';
  const svgNS = 'http://www.w3.org/2000/svg';
  const rand = (a, b) => a + Math.random() * (b - a);

  /* ---------- campo di lavanda procedurale ---------- */
  const field = document.getElementById('field');
  const stalks = [];
  const layerGroups = [];
  const pollen = [];

  if (field) {
    const W = 1440, H = 480;
    const el = (name, attrs, parent) => {
      const n = document.createElementNS(svgNS, name);
      for (const k in attrs) n.setAttribute(k, attrs[k]);
      (parent || field).appendChild(n);
      return n;
    };

    el('circle', { cx: 1120, cy: 95, r: 58, fill: '#f6efe0', opacity: 0.9 });
    el('circle', { cx: 1120, cy: 95, r: 92, fill: '#f3ecdf', opacity: 0.35 });

    const hill = (y, amp, fill, op) => {
      let d = 'M0 ' + H + ' L0 ' + y;
      for (let x = 0; x <= W; x += 60) d += ' Q' + (x + 30) + ' ' + (y - amp) + ' ' + (x + 60) + ' ' + y;
      d += ' L' + W + ' ' + H + ' Z';
      return el('path', { d: d, fill: fill, opacity: op });
    };
    hill(200, 14, '#ddd3e6', 0.55);
    hill(230, 10, '#d5c9e2', 0.6);

    const rows = [
      { y: 258, amp: 5, fill: '#d8cce5' },
      { y: 288, amp: 7, fill: '#cdbedd' },
      { y: 322, amp: 9, fill: '#c0aed4' },
      { y: 362, amp: 11, fill: '#b199c7' },
      { y: 410, amp: 13, fill: '#a186bc' },
    ];
    rows.forEach((r) => {
      const g = el('g', {});
      layerGroups.push(g);
      let d = 'M0 ' + H + ' L0 ' + r.y;
      for (let x = 0; x <= W; x += 80) d += ' Q' + (x + 40) + ' ' + (r.y - r.amp) + ' ' + (x + 80) + ' ' + (r.y + rand(-3, 3));
      d += ' L' + W + ' ' + H + ' Z';
      el('path', { d: d, fill: r.fill }, g);
    });

    const makeStalk = (x, baseY, s, layerG, tone) => {
      const g = el('g', { transform: 'translate(' + x + ' ' + baseY + ') scale(' + s + ')' }, layerG);
      const inner = el('g', {}, g);
      const lean = rand(-6, 6);
      el('path', { d: 'M0 0 C ' + lean * 0.3 + ' -18, ' + lean + ' -30, ' + lean + ' -46', stroke: '#77876f', 'stroke-width': 2.2, fill: 'none', 'stroke-linecap': 'round' }, inner);
      el('path', { d: 'M0 -12 q -9 -4 -13 -12', stroke: '#8fa08a', 'stroke-width': 1.8, fill: 'none', 'stroke-linecap': 'round' }, inner);
      el('path', { d: 'M1 -18 q 9 -3 12 -11', stroke: '#8fa08a', 'stroke-width': 1.8, fill: 'none', 'stroke-linecap': 'round' }, inner);
      for (let i = 0; i < 7; i++) {
        const t = i / 6;
        el('ellipse', {
          cx: lean * (0.55 + t * 0.45), cy: -46 - i * 5.2, rx: 4.6 - t * 1.6, ry: 3.4,
          fill: tone, opacity: 0.95,
          transform: 'rotate(' + lean * 0.8 + ' ' + lean + ' ' + (-46 - i * 5.2) + ')',
        }, inner);
      }
      el('ellipse', { cx: lean, cy: -84, rx: 2.6, ry: 4.2, fill: tone }, inner);
      stalks.push(inner);
    };

    const plan = [
      { g: layerGroups[2], y: [326, 340], s: [0.55, 0.7], n: 46, tones: ['#9c86b4', '#8b6fa3'] },
      { g: layerGroups[3], y: [368, 388], s: [0.75, 0.95], n: 40, tones: ['#8b6fa3', '#7d5f97'] },
      { g: layerGroups[4], y: [418, 452], s: [1.0, 1.3], n: 34, tones: ['#7d5f97', '#6f5289'] },
    ];
    plan.forEach((p) => {
      for (let i = 0; i < p.n; i++) {
        makeStalk(rand(-20, W + 20), rand(p.y[0], p.y[1]), rand(p.s[0], p.s[1]), p.g, p.tones[Math.floor(Math.random() * p.tones.length)]);
      }
    });

    for (let i = 0; i < 14; i++) {
      pollen.push(el('circle', { cx: rand(40, W - 40), cy: rand(140, 400), r: rand(1.5, 3), fill: '#c9bad8', opacity: rand(0.35, 0.7) }));
    }
  }

  const pronto = () => { if (window.performance && performance.mark) performance.mark('oasi-anim-ready'); };

  /* "riduci movimento" attivo o GSAP non caricato: solo il campo statico, nessuna animazione */
  if (reduced || !hasGsap) { pronto(); return; }

  gsap.registerPlugin(ScrollTrigger);

  /* Elementi già in vista (o già superati) quando lo script parte: niente animazione "from", che li
     farebbe sparire e ricomparire. Succede se lo script parte tardi, se l'utente ha già scorso la pagina
     o se la pagina si apre su un'ancora (#olio, #privacy...): in quel caso conta anche la finestra
     dell'ancora, perché il browser può scorrere fin lì anche dopo l'avvio dello script. */
  const viewH = window.innerHeight || document.documentElement.clientHeight;
  const docTop = (n) => n.getBoundingClientRect().top + window.scrollY;
  let limiteVista = window.scrollY + viewH;
  try {
    const ancora = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (ancora && ancora.getClientRects().length) limiteVista = Math.max(limiteVista, docTop(ancora) + viewH);
  } catch (e) { /* hash non valido: si ignora */ }
  const giaInVista = (n) => docTop(n) < limiteVista;

  /* ---------- hero: l'ingresso (titolo, testi, zoom della foto) è in CSS; qui solo lo scroll ---------- */
  const headline = document.getElementById('headline');
  if (headline) {
    gsap.to(headline, {
      yPercent: 18, autoAlpha: 0.35, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true },
    });
  }
  const heroMedia = document.querySelector('.hero-media');
  if (heroMedia) {
    gsap.to(heroMedia, {
      yPercent: 8, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true },
    });
  }

  /* ---------- campo: steli che ondeggiano, polline, crescita on-scroll, parallasse filari ---------- */
  if (field && layerGroups.length) {
    stalks.forEach((s) => {
      gsap.to(s, {
        rotation: rand(1.6, 4.2) * (Math.random() < 0.5 ? -1 : 1),
        transformOrigin: '50% 100%',
        duration: rand(2.4, 4.2),
        yoyo: true,
        repeat: -1,
        ease: 'sine.inOut',
        delay: rand(0, 2.5),
      });
    });

    pollen.forEach((p) => {
      gsap.to(p, { x: rand(-70, 70), y: rand(-50, -140), duration: rand(7, 14), repeat: -1, yoyo: true, ease: 'sine.inOut', delay: rand(0, 4) });
      gsap.to(p, { opacity: 0.15, duration: rand(2, 4), repeat: -1, yoyo: true, ease: 'sine.inOut' });
    });

    const band = field.closest('.field-band') || field;
    if (stalks.length && !giaInVista(band)) {
      gsap.from(stalks, {
        scaleY: 0, transformOrigin: '50% 100%', duration: 0.9, ease: 'back.out(1.4)',
        stagger: { amount: 1.3, from: 'random' },
        scrollTrigger: { trigger: band, start: 'top 88%' },
      });
    }
    layerGroups.forEach((g, i) => {
      gsap.to(g, {
        y: 14 + i * 12,
        ease: 'none',
        scrollTrigger: { trigger: band, start: 'top bottom', end: 'bottom top', scrub: true },
      });
    });
  }

  /* ---------- comparse allo scroll (solo per ciò che è ancora sotto la finestra) ---------- */
  /* Si anima opacity, non autoAlpha (visibility): gli elementi ancora da rivelare restano leggibili dai
     lettori di schermo e raggiungibili con il tasto Tab. Se uno di loro (o un link al suo interno) riceve
     il focus prima di essere comparso, la sua comparsa va subito alla fine (vedi "focusin" più sotto). */
  const comparse = new Map();
  const daRivelare = (sel) => gsap.utils.toArray(sel).filter((n) => !giaInVista(n));
  daRivelare('.reveal').forEach((n) => {
    comparse.set(n, gsap.from(n, { y: 34, opacity: 0, duration: 1, ease: 'power3.out', scrollTrigger: { trigger: n, start: 'top 84%' } }));
  });
  daRivelare('.reveal-scale').forEach((n) => {
    comparse.set(n, gsap.from(n, { scale: 0.86, opacity: 0, duration: 1.1, ease: 'power3.out', scrollTrigger: { trigger: n, start: 'top 84%' } }));
  });
  daRivelare('.wipe').forEach((n) => {
    gsap.fromTo(n, { clipPath: 'inset(0 0 100% 0)' }, {
      clipPath: 'inset(0 0 0% 0)', duration: 1.2, ease: 'power4.inOut',
      scrollTrigger: { trigger: n, start: 'top 82%' },
    });
  });
  daRivelare('.step').forEach((n) => {
    comparse.set(n, gsap.from(n, { x: -28, opacity: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: n, start: 'top 86%' } }));
  });
  document.addEventListener('focusin', (e) => {
    const n = e.target instanceof Element ? e.target.closest('.reveal, .reveal-scale, .step') : null;
    const comparsa = n && comparse.get(n);
    if (comparsa && comparsa.progress() < 1) comparsa.progress(1);
  });

  /* ---------- citazioni parola per parola (tutte le blockquote.quote) ---------- */
  daRivelare('blockquote.quote').forEach((quote) => {
    const first = quote.firstChild;
    if (!first || first.nodeType !== Node.TEXT_NODE) return;
    const qtext = first.textContent.trim();
    if (!qtext) return;
    const frag = document.createDocumentFragment();
    qtext.split(/\s+/).forEach((w, i, arr) => {
      const s = document.createElement('span');
      s.className = 'qw';
      s.textContent = w;
      frag.appendChild(s);
      if (i < arr.length - 1) frag.appendChild(document.createTextNode(' '));
    });
    quote.replaceChild(frag, first);
    gsap.fromTo(quote.querySelectorAll('.qw'), { opacity: 0.14 }, {
      opacity: 1, stagger: 0.06, ease: 'none',
      scrollTrigger: { trigger: quote, start: 'top 78%', end: 'top 30%', scrub: true },
    });
  });

  /* ---------- marquee ---------- */
  const track = document.getElementById('marquee-track');
  if (track) {
    Array.from(track.children).forEach((n) => track.appendChild(n.cloneNode(true)));
    gsap.to(track, { xPercent: -50, duration: 26, ease: 'none', repeat: -1 });
  }

  /* ---------- wordmark gigante ---------- */
  const giant = document.getElementById('giant');
  if (giant) {
    gsap.to(giant, {
      x: 8, ease: 'none',
      scrollTrigger: { trigger: '.giant-wrap', start: 'top bottom', end: 'bottom top', scrub: true },
    });
  }

  /* ---------- bottoni magnetici ---------- */
  document.querySelectorAll('.magnetic').forEach((btn) => {
    const strength = 8;
    btn.addEventListener('mousemove', (e) => {
      const r = btn.getBoundingClientRect();
      gsap.to(btn, { x: ((e.clientX - r.left) / r.width - 0.5) * strength, y: ((e.clientY - r.top) / r.height - 0.5) * strength, duration: 0.4, ease: 'power2.out' });
    });
    btn.addEventListener('mouseleave', () => gsap.to(btn, { x: 0, y: 0, duration: 0.6, ease: 'elastic.out(1, 0.4)' }));
  });

  pronto();
})();
