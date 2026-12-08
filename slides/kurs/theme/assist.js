/* Persönliche Assistenten: lokale Lehrmodelle. Keine Modellaufrufe, kein Netzwerkzugriff. */
(() => {
  'use strict';
  const init = () => {
    const rights = document.getElementById('as-rights');
    if (rights && !rights.dataset.ready) {
      rights.dataset.ready = 'true';
      const stops = [90, 300, 540, 800, 1040];
      const waitAt = 930;
      const texts = [
        'Ohne Leserecht kennt der Assistent weder Termin noch Reiseziel.',
        'Kennt jetzt Termin und Teilnehmende. Mehr kann er nicht tun.',
        'Sucht eine Verbindung und legt einen Entwurf ab. Nichts verlässt das Konto.',
        'Schickt den Vorschlag an die Gruppe. Die Nachricht ist draußen und lässt sich nicht zurückholen.',
        'Kauft die Tickets. Sie erfahren es danach.'
      ];
      let granted = [false, false, false, false], ask = false, approved = false;
      const token = rights.querySelector('[data-token]');
      const progress = rights.querySelector('[data-progress]');
      const status = rights.querySelector('.as-status');
      const approve = rights.querySelector('[data-approve]');
      const render = () => {
        let reach = 0;
        while (reach < 4 && granted[reach]) reach++;
        const waiting = reach === 4 && ask && !approved;
        const x = waiting ? waitAt : stops[reach];
        token.style.transform = `translate(${x - stops[0]}px,0)`;
        progress.setAttribute('d', `M90 140H${x}`);
        rights.classList.toggle('is-waiting', waiting);
        rights.querySelectorAll('[data-station]').forEach(station => {
          const i = Number(station.dataset.station);
          station.classList.toggle('is-open', granted[i]);
          station.classList.toggle('is-done', i < reach && !(waiting && i === 3));
        });
        rights.querySelectorAll('[data-right]').forEach(button => button.setAttribute('aria-pressed', String(granted[Number(button.dataset.right)])));
        rights.querySelector('[data-ask]').setAttribute('aria-pressed', String(ask));
        approve.hidden = !waiting;
        status.classList.toggle('is-warn', reach >= 3);
        if (waiting) status.textContent = 'Hält vor dem Kauf an und fragt nach. Ein Recht zu haben und es ungefragt zu nutzen, ist zweierlei.';
        else if (reach === 4 && ask) status.textContent = 'Kauf nach Ihrer Freigabe. Das Recht war da, die Entscheidung blieb bei Ihnen.';
        else status.textContent = texts[reach];
      };
      rights.addEventListener('click', event => {
        const button = event.target.closest('button');
        if (!button) return;
        if (button.hasAttribute('data-reset')) { granted = [false, false, false, false]; ask = false; approved = false; }
        else if (button.hasAttribute('data-ask')) { ask = !ask; approved = false; }
        else if (button.hasAttribute('data-approve')) approved = true;
        else if (button.dataset.right !== undefined) { const i = Number(button.dataset.right); granted[i] = !granted[i]; approved = false; }
        render();
      });
      render();
    }
    const swarm = document.getElementById('as-swarm');
    if (swarm && !swarm.dataset.ready) {
      swarm.dataset.ready = 'true';
      const cloud = swarm.querySelector('[data-cloud]');
      const golden = Math.PI * (3 - Math.sqrt(5));
      for (let i = 0; i < 700; i++) {
        const radius = 6 * Math.sqrt(i), angle = i * golden;
        const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        dot.setAttribute('cx', (600 + radius * Math.cos(angle)).toFixed(1));
        dot.setAttribute('cy', (190 + radius * Math.sin(angle)).toFixed(1));
        dot.setAttribute('r', '2.6');
        dot.setAttribute('class', (i === 0 ? 'as-r0' : i < 3 ? 'as-r1' : i < 13 ? 'as-r2' : 'as-r3') + (i % 5 === 0 ? ' as-tw' : ''));
        if (i % 5 === 0) dot.style.animationDelay = `${(i % 23) / 10}s`;
        cloud.appendChild(dot);
      }
    }
    const loop = document.getElementById('as-loop');
    if (loop && !loop.dataset.ready) {
      loop.dataset.ready = 'true';
      const rounds = [
        [['auf', 62], ['in', 14], ['neben', 9]],
        [['der', 58], ['dem', 24], ['einer', 9]],
        [['Matte', 41], ['Couch', 22], ['Bank', 12]]
      ];
      const newTokens = [...loop.querySelectorAll('.as-tk-new')];
      const allTokens = [...loop.querySelectorAll('.as-tk')];
      const cands = [...loop.querySelectorAll('.as-cand')];
      const status = loop.querySelector('.as-status');
      const back = loop.querySelector('[data-back]');
      const takeaway = loop.querySelector('.as-takeaway');
      let timers = [];
      const render = (appended, round, picked, text, done) => {
        newTokens.forEach((token, i) => token.classList.toggle('is-on', i < appended));
        allTokens.forEach(token => token.classList.remove('is-fresh'));
        if (picked && appended > 0) newTokens[appended - 1].classList.add('is-fresh');
        cands.forEach((cand, i) => {
          const data = round === null ? null : rounds[round][i];
          cand.classList.toggle('is-on', data !== null);
          cand.classList.toggle('is-pick', Boolean(picked) && i === 0);
          if (data) {
            cand.querySelector('.as-word').textContent = data[0];
            cand.querySelector('.as-pct').textContent = `${data[1]} %`;
            cand.querySelector('.as-fillbar').style.transform = `scaleX(${data[1] / 100})`;
          } else cand.querySelector('.as-fillbar').style.transform = 'scaleX(0)';
        });
        back.classList.toggle('is-on', Boolean(picked));
        takeaway.classList.toggle('is-on', Boolean(done));
        status.textContent = text;
      };
      const texts = {
        start: 'Der bisherige Text geht als Eingabe ins Modell.',
        bars: 'Das Modell berechnet für jedes mögliche nächste Token eine Wahrscheinlichkeit.',
        pick: 'Ein Token wird ausgewählt und an den Text angehängt.',
        again: 'Der verlängerte Text ist die neue Eingabe. Derselbe Ablauf beginnt von vorn.'
      };
      const update = () => {
        timers.forEach(clearTimeout); timers = [];
        const step = loop.querySelectorAll(':scope > .as-f.visible').length;
        if (step === 0) render(0, null, false, texts.start);
        else if (step === 1) render(0, 0, false, texts.bars);
        else if (step === 2) render(1, 0, true, texts.pick);
        else {
          render(1, 0, true, texts.pick);
          const later = (ms, fn) => timers.push(setTimeout(fn, ms));
          later(700, () => render(1, 1, false, texts.again));
          later(2100, () => render(2, 1, true, texts.pick));
          later(3500, () => render(2, 2, false, texts.again));
          later(4900, () => render(3, 2, true, texts.pick));
          later(6000, () => render(3, 2, true, 'Die Katze sitzt auf der Matte.', true));
        }
      };
      let lastStep = -1;
      const check = () => { const step = loop.querySelectorAll(':scope > .as-f.visible').length; if (step !== lastStep) { lastStep = step; update(); } };
      const observer = new MutationObserver(check);
      loop.querySelectorAll(':scope > .as-f').forEach(marker => observer.observe(marker, {attributes: true, attributeFilter: ['class']}));
      check();
    }
    const inject = document.getElementById('as-inject');
    if (inject && !inject.dataset.ready) {
      inject.dataset.ready = 'true';
      const status = inject.querySelector('.as-status');
      // Texte lassen sich je Deck über data-text-none, data-text-data und data-text-instruction am Container ersetzen.
      const texts = {
        none: inject.dataset.textNone || 'Was ist der hervorgehobene Text: Daten oder Anweisung?',
        data: inject.dataset.textData || 'Der Text bleibt Inhalt der E-Mail. Sie erhalten die Zusammenfassung und einen Hinweis auf die auffällige Passage.',
        instruction: inject.dataset.textInstruction || 'Der Text aus der E-Mail ersetzt Ihren Auftrag. Daten verlassen das Konto, ohne dass Sie etwas davon sehen.'
      };
      const set = choice => {
        if (choice) inject.dataset.choice = choice; else delete inject.dataset.choice;
        inject.querySelectorAll('button[data-choice]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.choice === choice)));
        status.textContent = texts[choice || 'none'];
        status.classList.toggle('is-warn', choice === 'instruction');
      };
      inject.addEventListener('click', event => {
        const button = event.target.closest('button');
        if (!button) return;
        set(button.hasAttribute('data-reset') ? null : button.dataset.choice);
      });
      set(null);
    }
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once: true});
  else init();
})();

/* Embedding-Raum in 3D: eigene kleine Projektion, keine Bibliothek, kein Netzwerkzugriff. */
(() => {
  'use strict';
  const NS = 'http://www.w3.org/2000/svg';
  const words = [
    ['Hund', 1.0, 1.0, -0.5, 't'], ['Katze', 0.6, 1.4, -0.2, 't'], ['Pferd', 1.4, 0.8, -0.9, 't'],
    ['Stuhl', -1.0, 0.3, 0.8, 's'], ['Sofa', -1.4, 0.7, 0.6, 's'], ['Hocker', -0.8, 0.0, 1.2, 's'],
    ['Konto', 0.0, -1.0, 1.0, 'g'], ['Euro', 0.5, -1.3, 1.2, 'g'], ['Kredit', -0.1, -1.4, 1.5, 'g'],
    ['Mann', 1.3, -0.5, -0.4, 'p'], ['Frau', 1.3, -0.9, -1.4, 'p'], ['König', 0.3, -0.5, -0.4, 'p'], ['Königin', 0.3, -0.9, -1.4, 'p']
  ];
  const groups = {t: 'TIERE', s: 'SITZMÖBEL', g: 'GELD', p: 'PERSONEN'};
  const welpeTo = [0.5, 0.7, -1.0], welpeFrom = [2.3, 1.45, 1.6], bank = [-0.5, -0.4, 1.1];
  const init = () => {
    const root = document.getElementById('as-emb3d');
    if (!root || root.dataset.ready) return;
    root.dataset.ready = 'true';
    const svg = root.querySelector('.as-e3-stage');
    const layer = name => svg.querySelector(`[data-layer=${name}]`);
    const mk = (tag, attrs, parent) => { const el = document.createElementNS(NS, tag); for (const k in attrs) el.setAttribute(k, attrs[k]); parent.appendChild(el); return el; };
    const B = 1.6, corners = [];
    for (const x of [-B, B]) for (const y of [-B, B]) for (const z of [-B, B]) corners.push([x, y, z]);
    const edges = [];
    corners.forEach((a, i) => corners.forEach((b, j) => { if (j > i && a.filter((v, k) => v !== b[k]).length === 1) edges.push([a, b, mk('path', {class: 'as-e3-edge'}, layer('grid'))]); }));
    const axes = [[[-B, 0, 0], [B, 0, 0], 'DIM 1'], [[0, -B, 0], [0, B, 0], 'DIM 2'], [[0, 0, -B], [0, 0, B], 'DIM 3']].map(([a, b, t]) => [a, b, mk('path', {class: 'as-e3-axis'}, layer('grid')), mk('text', {class: 'as-e3-axlab', 'text-anchor': 'middle'}, layer('grid'))]);
    axes[0][3].textContent = 'DIM 1'; axes[1][3].textContent = 'DIM 2'; axes[2][3].textContent = 'DIM 3';
    const centers = {};
    words.forEach(w => { (centers[w[4]] ||= [0, 0, 0, 0]); centers[w[4]][0] += w[1]; centers[w[4]][1] += w[2]; centers[w[4]][2] += w[3]; centers[w[4]][3]++; });
    const halos = Object.entries(centers).map(([g, c]) => ({g, p: [c[0] / c[3], c[1] / c[3], c[2] / c[3]], r: g === 'p' ? 0.95 : 0.62, el: mk('circle', {class: 'as-e3-halo'}, layer('halo')), lab: mk('text', {class: 'as-e3-hlab', 'text-anchor': 'middle'}, layer('halo'))}));
    halos.forEach(h => { h.lab.textContent = groups[h.g]; });
    const vecs = [[9, 10], [11, 12]].map(([a, b]) => ({a: words[a], b: words[b], el: mk('path', {class: 'as-e3-vec', 'marker-end': 'url(#as-e3-arrow)'}, layer('lines'))}));
    const blines = ['s', 'g'].map(g => ({g, el: mk('path', {class: 'as-e3-bline'}, layer('lines'))}));
    const pts = words.map(w => ({name: w[0], p: [w[1], w[2], w[3]]}));
    pts.push({name: 'Welpe', p: welpeFrom.slice(), cls: 'as-e3-welpe'});
    pts.push({name: 'Bank', p: bank, cls: 'as-e3-bank'});
    pts.forEach(pt => {
      pt.g = mk('g', {class: 'as-e3-pt ' + (pt.cls || '')}, layer('pts'));
      pt.c = mk('circle', {r: 7}, pt.g);
      pt.t = mk('text', {}, pt.g); pt.t.textContent = pt.name;
      pt.g.addEventListener('dblclick', () => { focusT = pt.p.slice(); zoomT = 2.6; });
    });
    const welpe = pts[pts.length - 2], bankPt = pts[pts.length - 1];
    let yaw = -0.6, pitch = 0.32, zoom = 1, zoomT = 1, focus = [0, 0, 0], focusT = [0, 0, 0], spin = true, welpeT = 0, drag = null, last = 0;
    const project = p => {
      const x = p[0] - focus[0], y = p[1] - focus[1], z = p[2] - focus[2];
      const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
      const x1 = x * cy - z * sy, z1 = x * sy + z * cy;
      const y2 = y * cp - z1 * sp, z2 = y * sp + z1 * cp;
      const dist = 6 / zoom, d = dist - z2;
      if (d < 0.35) return null;
      const s = 660 / d;
      return [600 + x1 * s, 195 - y2 * s, s, z2];
    };
    const line = (a, b) => { const A = project(a), Bp = project(b); return A && Bp ? `M${A[0].toFixed(1)} ${A[1].toFixed(1)}L${Bp[0].toFixed(1)} ${Bp[1].toFixed(1)}` : ''; };
    const stepOf = () => root.querySelectorAll(':scope > .as-f.visible').length;
    const draw = now => {
      const dt = Math.min(0.05, (now - (last || now)) / 1000); last = now;
      const step = stepOf();
      if (spin && !drag) yaw += dt * 0.18;
      zoom += (zoomT - zoom) * Math.min(1, dt * 5);
      for (let k = 0; k < 3; k++) focus[k] += (focusT[k] - focus[k]) * Math.min(1, dt * 4);
      welpeT += ((step >= 1 ? 1 : 0) - welpeT) * Math.min(1, dt * 2.5);
      const e = welpeT * welpeT * (3 - 2 * welpeT);
      for (let k = 0; k < 3; k++) welpe.p[k] = welpeFrom[k] + (welpeTo[k] - welpeFrom[k]) * e;
      edges.forEach(([a, b, el]) => el.setAttribute('d', line(a, b)));
      axes.forEach(([a, b, el, lab]) => { el.setAttribute('d', line(a, b)); const P = project(b.map(v => v * 1.12)); if (P) { lab.setAttribute('x', P[0].toFixed(1)); lab.setAttribute('y', P[1].toFixed(1)); lab.style.opacity = 1; } else lab.style.opacity = 0; });
      halos.forEach(h => { const P = project(h.p); const on = step >= 1 && P; h.el.style.opacity = on ? 1 : 0; h.lab.style.opacity = on ? 1 : 0; if (P) { h.el.setAttribute('cx', P[0].toFixed(1)); h.el.setAttribute('cy', P[1].toFixed(1)); h.el.setAttribute('r', (h.r * P[2]).toFixed(1)); h.lab.setAttribute('x', P[0].toFixed(1)); h.lab.setAttribute('y', (P[1] - h.r * P[2] - 8).toFixed(1)); } });
      vecs.forEach(v => { v.el.style.display = step >= 2 ? '' : 'none'; v.el.setAttribute('d', line(v.a.slice(1, 4), v.b.slice(1, 4))); });
      blines.forEach(b => { const c = halos.find(h => h.g === b.g).p; b.el.style.display = step >= 3 ? '' : 'none'; b.el.setAttribute('d', line(bank, c)); });
      bankPt.g.style.display = step >= 3 ? '' : 'none';
      const order = [];
      pts.forEach(pt => {
        const P = project(pt.p);
        if (!P) { pt.g.style.display = 'none'; return; }
        if (pt !== bankPt || step >= 3) pt.g.style.display = '';
        const k = Math.max(0.55, Math.min(2.4, P[2] / 110));
        pt.c.setAttribute('cx', P[0].toFixed(1)); pt.c.setAttribute('cy', P[1].toFixed(1)); pt.c.setAttribute('r', (6.5 * k).toFixed(1));
        pt.t.setAttribute('x', (P[0] + 8 + 6 * k).toFixed(1)); pt.t.setAttribute('y', (P[1] + 7 * Math.min(k, 1.4)).toFixed(1));
        pt.t.style.fontSize = (19 * Math.min(k, 1.8)).toFixed(1) + 'px';
        pt.g.style.opacity = Math.max(0.35, Math.min(1, 0.75 + P[3] * 0.18)).toFixed(2);
        order.push([P[3], pt.g]);
      });
      order.sort((a, b) => a[0] - b[0]).forEach(([, g]) => layer('pts').appendChild(g));
    };
    const loop = now => {
      const live = root.closest('section')?.classList.contains('present') ?? true;
      if (live) { draw(now); requestAnimationFrame(loop); } else { last = 0; setTimeout(() => requestAnimationFrame(loop), 400); }
    };
    requestAnimationFrame(loop);
    const pos = ev => { const r = svg.getBoundingClientRect(); return [ev.clientX * 1200 / r.width, ev.clientY * 400 / r.height]; };
    svg.addEventListener('pointerdown', ev => { drag = pos(ev); svg.setPointerCapture(ev.pointerId); svg.classList.add('is-drag'); ev.stopPropagation(); });
    svg.addEventListener('pointermove', ev => { if (!drag) return; const p = pos(ev); yaw += (p[0] - drag[0]) * 0.008; pitch = Math.max(-1.3, Math.min(1.3, pitch + (p[1] - drag[1]) * 0.008)); drag = p; });
    const end = () => { drag = null; svg.classList.remove('is-drag'); };
    svg.addEventListener('pointerup', end); svg.addEventListener('pointercancel', end);
    svg.addEventListener('wheel', ev => { ev.preventDefault(); ev.stopPropagation(); zoomT = Math.max(0.6, Math.min(5, zoomT * Math.exp(-ev.deltaY * 0.0015))); }, {passive: false});
    root.addEventListener('click', ev => {
      const b = ev.target.closest('button'); if (!b) return;
      if (b.dataset.zoom) zoomT = Math.max(0.6, Math.min(5, zoomT * (b.dataset.zoom === '1' ? 1.4 : 1 / 1.4)));
      else if (b.hasAttribute('data-spin')) { spin = !spin; b.setAttribute('aria-pressed', String(spin)); }
      else if (b.hasAttribute('data-reset')) { zoomT = 1; focusT = [0, 0, 0]; pitch = 0.32; }
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once: true});
  else init();
})();

/* Atari Breakout: Stufen neben dem Video mitlaufen lassen. */
(() => {
  'use strict';
  const init = () => {
    const root = document.getElementById('as-breakout');
    if (!root || root.dataset.ready) return;
    root.dataset.ready = 'true';
    const video = root.querySelector('video');
    const stages = [...root.querySelectorAll('.as-bo-stage')];
    const update = () => {
      const t = video.currentTime;
      stages.forEach(s => s.classList.toggle('is-on', t >= Number(s.dataset.from) && t < Number(s.dataset.to)));
      root.classList.toggle('is-tunnel', t >= 43);
    };
    video.addEventListener('timeupdate', update);
    video.addEventListener('seeked', update);
    update();
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once: true});
  else init();
})();

/* Claude-Code-Demo: Schritte unter dem Video mitlaufen lassen. */
(() => {
  'use strict';
  const init = () => {
    document.querySelectorAll('.as-agc').forEach(root => {
      const video = root.querySelector('.as-agc-v');
      const steps = [...root.querySelectorAll('.as-agc-step')];
      if (!video || !steps.length || root.dataset.stepsReady) return;
      root.dataset.stepsReady = 'true';
      const update = () => {
        const t = video.currentTime;
        steps.forEach(s => {
          s.classList.toggle('is-on', t >= Number(s.dataset.from) && t < Number(s.dataset.to));
          s.classList.toggle('is-done', t >= Number(s.dataset.to));
        });
      };
      ['timeupdate', 'seeked', 'emptied'].forEach(e => video.addEventListener(e, update));
      update();
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once: true});
  else init();
})();

/* Bewegte Hintergründe der Zwischenfolien. Läuft nur, solange die Folie sichtbar ist. */
(() => {
  'use strict';
  const COL = {work: [125, 196, 228], gen: [245, 169, 127], pre: [166, 218, 149], trans: [183, 189, 248], erz: [139, 213, 202], denk: [238, 212, 159], hand: [245, 189, 230], fazit: [202, 211, 245]};
  // Kapitelhintergründe: Wörter folgen der Sprache des Decks (lang: en), eigene Wörter per data-words="a, b, c" am Canvas (bei kind=denk die zwei Endpunkte, etwa "Belief, Result")
  const EN = /^en/i.test(document.documentElement.lang || '');
  const PARTS_D = EN
    ? [['Generative', [245, 169, 127]], ['Pretraining', [166, 218, 149]], ['Transformer', [183, 189, 248]], ['Alignment', [139, 213, 202]], ['Reasoning', [238, 212, 159]], ['Acting', [245, 189, 230]]]
    : [['Generative', [245, 169, 127]], ['Pretraining', [166, 218, 149]], ['Transformer', [183, 189, 248]], ['Erziehen', [139, 213, 202]], ['Nachdenken', [238, 212, 159]], ['Handeln', [245, 189, 230]]];
  const TOOLS_D = EN ? ['Search', 'Read', 'Compute', 'Write', 'Check', 'Send'] : ['Suchen', 'Lesen', 'Rechnen', 'Schreiben', 'Prüfen', 'Senden'];
  const JOBS = EN ? ['Doctor', 'Developer', 'Teacher', 'Lawyer', 'Designer', 'Analyst', 'Nurse', 'Translator', 'Consultant', 'Editor', 'Engineer', 'Sales rep'] : ['Ärztin', 'Entwickler', 'Lehrerin', 'Jurist', 'Designerin', 'Analyst', 'Pfleger', 'Übersetzerin', 'Berater', 'Redakteurin', 'Ingenieur', 'Verkäuferin'];
  const WORDS_D = EN ? ['Text', 'Image', 'Code', 'Music', 'Idea', 'Sentence', 'Video', 'Poem', 'Answer', 'Sketch', 'Melody', 'Email'] : ['Text', 'Bild', 'Code', 'Musik', 'Idee', 'Satz', 'Video', 'Gedicht', 'Antwort', 'Skizze', 'Melodie', 'E-Mail'];
  const SENT = EN ? ['I', 'sit', 'near', 'river', 'on', 'the', 'bank', 'and', 'watch', 'the', 'water'] : ['Ich', 'sitze', 'am', 'Ufer', 'neben', 'der', 'Bank', 'und', 'sehe', 'den', 'Fluss'];
  const QA = EN ? ['Question', 'Answer'] : ['Frage', 'Antwort'];
  const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${a})`;
  const rnd = (a, b) => a + Math.random() * (b - a);
  const setup = canvas => {
    const cfg = window.Reveal ? Reveal.getConfig() : {width: 1050, height: 700};
    const W = cfg.width * 1.6, H = cfg.height * 1.4, dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = W * dpr; canvas.height = H * dpr;
    canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
    const ctx = canvas.getContext('2d'); ctx.scale(dpr, dpr);
    const kind = canvas.dataset.kind, c = COL[kind];
    const own = (canvas.dataset.words || '').split(',').map(w => w.trim()).filter(Boolean);
    const TOOLS = own.length ? own : TOOLS_D, WORDS = own.length ? own : WORDS_D;
    const PARTS = own.length ? own.map((w, i) => [w, PARTS_D[i % PARTS_D.length][1]]) : PARTS_D;
    let state;
    // freie Mitte für den Titel: Wörter entstehen nur außerhalb
    const spot = () => { let x, y; do { x = rnd(0, W); y = rnd(0, H); } while (Math.abs(x - W / 2) < 420 && Math.abs(y - H / 2) < 170); return {x, y}; };
    const LIST = kind === 'work' && !own.length ? JOBS : WORDS;
    if (kind === 'gen' || kind === 'work') state = Array.from({length: 26}, () => ({w: LIST[Math.random() * LIST.length | 0], ...spot(), t: rnd(0, 6), life: rnd(5, 9), s: rnd(18, 38)}));
    if (kind === 'pre') state = Array.from({length: 34}, (_, i) => ({y: (i + .5) * H / 34, x: rnd(0, W), v: rnd(30, 110), segs: Array.from({length: 14}, () => rnd(20, 120))}));
    if (kind === 'trans') state = SENT.map((w, i) => ({w, x: W / 2 + cfg.width * (-.44 + .88 * i / (SENT.length - 1)), y: H * .78}));
    if (kind === 'erz') state = Array.from({length: 7}, () => ({...spot(), t: rnd(0, 6), good: Math.random() < .5}));
    if (kind === 'denk') state = Array.from({length: 9}, (_, i) => ({off: (i - 4) * 55 + rnd(-15, 15), ph: rnd(0, 1), v: rnd(.12, .22)}));
    const draw = time => {
      const t = time / 1000;
      ctx.clearRect(0, 0, W, H);
      if (kind === 'gen' || kind === 'work') {
        ctx.textBaseline = 'middle';
        state.forEach(p => {
          p.t += 1 / 60;
          if (p.t > p.life) Object.assign(p, {w: LIST[Math.random() * LIST.length | 0], ...spot(), t: 0, life: rnd(5, 9), s: rnd(18, 38)});
          const shown = p.w.slice(0, Math.min(p.w.length, Math.floor(p.t * 4)));
          const a = Math.min(1, p.t / 1.2) * Math.min(1, (p.life - p.t) / 1.5) * .45;
          ctx.font = `600 ${p.s}px Inter, system-ui, sans-serif`;
          ctx.fillStyle = rgba(c, a);
          ctx.fillText(shown + (shown.length < p.w.length && Math.floor(t * 3) % 2 ? '|' : ''), p.x, p.y - p.t * 6);
        });
      }
      if (kind === 'pre') {
        state.forEach((r, i) => {
          r.x -= r.v / 60;
          const total = r.segs.reduce((s, v) => s + v + 14, 0);
          if (r.x < -total) r.x += total;
          let x = r.x;
          ctx.fillStyle = rgba(c, .10 + .12 * ((i * 7) % 5) / 5);
          for (let k = 0; k < 3; k++) {
            r.segs.forEach(len => {
              if (x > -150 && x < W + 150) { ctx.beginPath(); ctx.roundRect(x, r.y - 4, len, 8, 4); ctx.fill(); }
              x += len + 14;
            });
          }
        });
      }
      if (kind === 'erz') {
        state.forEach(p => {
          p.t += 1 / 60;
          if (p.t > 6.5) Object.assign(p, {...spot(), t: 0, good: Math.random() < .5});
          const a = Math.min(1, p.t / .8) * Math.min(1, (6.5 - p.t) / .8);
          const judged = p.t > 2.2;
          [0, 1].forEach(k => {
            const win = (k === 0) === p.good, x = p.x + (k ? 70 : -70) - 55, y = p.y - 34;
            const alpha = a * (judged ? (win ? .75 : .18) : .4);
            ctx.strokeStyle = rgba(c, alpha); ctx.lineWidth = judged && win ? 3 : 1.5;
            ctx.beginPath(); ctx.roundRect(x, y, 110, 68, 10); ctx.stroke();
            ctx.fillStyle = rgba(c, alpha * .7);
            [0, 1, 2].forEach(r => { ctx.beginPath(); ctx.roundRect(x + 14, y + 14 + r * 15, [70, 82, 50][r], 6, 3); ctx.fill(); });
            if (judged) {
              ctx.font = '700 30px Inter, system-ui, sans-serif'; ctx.fillStyle = rgba(c, alpha + .1);
              ctx.fillText(win ? '✓' : '✗', x + 84, y + 12);
            }
          });
        });
      }
      if (kind === 'denk') {
        const x0 = W / 2 - cfg.width * .5, x1 = W / 2 + cfg.width * .5, yb = H / 2 + cfg.height * .3;
        const best = Math.floor(t / 4) % state.length;
        state.forEach((p, i) => {
          const pt = u => { const m = 1 - u; return {x: m * m * x0 + 2 * m * u * (x0 + x1) / 2 + u * u * x1, y: m * m * yb + 2 * m * u * (yb + p.off * 2.2) + u * u * yb}; };
          ctx.strokeStyle = rgba(c, i === best ? .7 : .14); ctx.lineWidth = i === best ? 3 : 1.5;
          ctx.beginPath(); for (let u = 0; u <= 1.001; u += .02) { const q = pt(u); u ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y); } ctx.stroke();
          for (let k = 0; k < 3; k++) { const u = (p.ph + t * p.v + k / 3) % 1, q = pt(u); ctx.fillStyle = rgba(c, i === best ? .9 : .35); ctx.beginPath(); ctx.arc(q.x, q.y, i === best ? 5 : 3, 0, Math.PI * 2); ctx.fill(); }
        });
        [x0, x1].forEach(x => { ctx.fillStyle = rgba(c, .8); ctx.beginPath(); ctx.arc(x, yb, 8, 0, Math.PI * 2); ctx.fill(); });
        ctx.font = '600 20px Inter, system-ui, sans-serif'; ctx.fillStyle = rgba(c, .7); ctx.textAlign = 'center';
        const qa = own.length >= 2 ? own : QA; ctx.fillText(qa[0], x0, yb + 34); ctx.fillText(qa[1], x1, yb + 34); ctx.textAlign = 'start';
      }
      if (kind === 'hand') {
        const cx = W / 2, cy = H / 2, rx = cfg.width * .46, ry = cfg.height * .4, ang = t * .7;
        ctx.strokeStyle = rgba(c, .22); ctx.lineWidth = 2; ctx.setLineDash([6, 8]);
        ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]);
        const px = cx + rx * Math.cos(ang), py = cy + ry * Math.sin(ang);
        ctx.fillStyle = rgba(c, .95); ctx.beginPath(); ctx.arc(px, py, 7, 0, Math.PI * 2); ctx.fill();
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        TOOLS.forEach((name, i) => {
          const a = i / TOOLS.length * Math.PI * 2 + Math.PI / 6, x = cx + rx * Math.cos(a), y = cy + ry * Math.sin(a);
          let d = Math.abs(((ang - a) % (Math.PI * 2) + Math.PI * 3) % (Math.PI * 2) - Math.PI);
          const glow = Math.max(0, 1 - d / .6);
          ctx.fillStyle = 'rgba(27,32,51,.95)'; ctx.strokeStyle = rgba(c, .3 + .65 * glow); ctx.lineWidth = 2 + 2 * glow;
          ctx.beginPath(); ctx.roundRect(x - 70, y - 24, 140, 48, 24); ctx.fill(); ctx.stroke();
          ctx.font = '600 21px Inter, system-ui, sans-serif'; ctx.fillStyle = rgba(c, .45 + .55 * glow); ctx.fillText(name, x, y);
        });
        ctx.textAlign = 'start';
      }
      if (kind === 'fazit') {
        // die sechs Teile auf einem Ring, Fäden zur Mitte; nacheinander leuchtet einer auf
        const cx = W / 2, cy = H / 2 + cfg.height * .1, rx = cfg.width * .38, ry = cfg.height * .32, lit = (t / 1.6) % PARTS.length;
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        PARTS.forEach(([name, col], i) => {
          const a = i / PARTS.length * Math.PI * 2 - Math.PI / 2 + t * .05, x = cx + rx * Math.cos(a), y = cy + ry * Math.sin(a);
          const d = Math.min(Math.abs(lit - i), PARTS.length - Math.abs(lit - i)), glow = Math.max(0, 1 - d);
          const g = ctx.createLinearGradient(x, y, cx, cy); g.addColorStop(0, rgba(col, .18 + .4 * glow)); g.addColorStop(1, rgba(col, 0));
          ctx.strokeStyle = g; ctx.lineWidth = 1.5 + 2 * glow; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(cx, cy); ctx.stroke();
          const u = (t * .35 + i / PARTS.length) % 1;
          ctx.fillStyle = rgba(col, .6 * (1 - u)); ctx.beginPath(); ctx.arc(x + (cx - x) * u, y + (cy - y) * u, 3.5, 0, Math.PI * 2); ctx.fill();
          ctx.font = `700 ${28 + 6 * glow}px Inter, system-ui, sans-serif`; ctx.fillStyle = rgba(col, .35 + .6 * glow); ctx.fillText(name, x, y);
        });
        ctx.textAlign = 'start';
      }
      if (kind === 'trans') {
        const bank = 6;
        for (let i = 0; i < state.length; i++) for (let j = i + 1; j < state.length; j++) {
          const strong = (i === 3 || j === 3 || i === 10 || j === 10) && (i === bank || j === bank);
          const w = strong ? .55 + .35 * Math.sin(t * 1.4 + i) : Math.max(0, .18 * Math.sin(t * .9 + i * 1.7 + j * 2.3));
          if (w < .02) continue;
          const a = state[i], b = state[j], mx = (a.x + b.x) / 2, h = Math.abs(b.x - a.x) * .55;
          ctx.strokeStyle = rgba(c, w * .7); ctx.lineWidth = 1 + w * 5;
          ctx.beginPath(); ctx.moveTo(a.x, a.y - 22); ctx.quadraticCurveTo(mx, a.y - 22 - h, b.x, b.y - 22); ctx.stroke();
        }
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        state.forEach((p, i) => { ctx.font = `600 ${i === bank ? 34 : 28}px Inter, system-ui, sans-serif`; ctx.fillStyle = rgba(c, i === bank ? .95 : .55); ctx.fillText(p.w, p.x, p.y); });
        ctx.textAlign = 'start';
      }
    };
    let raf = 0;
    const loop = time => { draw(time); raf = requestAnimationFrame(loop); };
    const section = canvas.closest('section');
    const sync = () => {
      const on = section.classList.contains('present');
      if (on && !raf) raf = requestAnimationFrame(loop);
      if (!on && raf) { cancelAnimationFrame(raf); raf = 0; }
    };
    return sync;
  };
  const init = () => {
    const syncs = [...document.querySelectorAll('canvas.as-sec-bg')].map(setup);
    const all = () => syncs.forEach(s => s());
    if (window.Reveal) { Reveal.on('slidechanged', all); Reveal.on('ready', all); }
    all();
  };
  if (window.Reveal && Reveal.isReady && Reveal.isReady()) init();
  else window.addEventListener('load', init, {once: true});
})();

/* Folien mit Aufnahmen pro Klick (.as-vidsteps): Video mit data-step läuft, wenn so viele Klickschritte sichtbar sind */
(() => {
  'use strict';
  const init = () => {
    if (!window.Reveal) return;
    document.querySelectorAll('.as-vidsteps').forEach(root => {
      const vids = [...root.querySelectorAll('video[data-step]')], caps = [...root.querySelectorAll('.as-agc-cap[data-step]')];
      const frags = [...root.querySelectorAll('.as-vs')];
      const section = root.closest('section');
      const sync = () => {
        const on = section.classList.contains('present');
        const step = frags.filter(f => f.classList.contains('visible')).length;
        caps.forEach(c => c.classList.toggle('is-on', Number(c.dataset.step) === step));
        vids.forEach(v => {
          const s = Number(v.dataset.step);
          const active = v.dataset.keep ? step >= s : s === step;
          v.classList.toggle('is-on', active);
          if (on && active) { if (v.paused && !v.ended) { if (!v.dataset.keep || v.currentTime === 0) v.currentTime = 0; v.play().catch(() => {}); } }
          else { v.pause(); if (!on) v.currentTime = 0; }
        });
      };
      ['slidechanged', 'fragmentshown', 'fragmenthidden', 'ready'].forEach(e => Reveal.on(e, sync));
      vids.forEach(v => v.addEventListener('loadeddata', sync));
      sync();
    });
  };
  if (window.Reveal && Reveal.isReady && Reveal.isReady()) init();
  else window.addEventListener('load', init, {once: true});
})();

/* Titelfolie: Titel entsteht Token für Token, darunter die Kandidaten mit Wahrscheinlichkeit; Hintergrund als Punktnetz in den Kapitelfarben */
(() => {
  'use strict';
  const init = () => {
    const section = document.querySelector('section.tt-slide');
    if (!section || !window.Reveal) return;
    const toks = [...section.querySelectorAll('.tt-tok')], cand = section.querySelector('.tt-cand');
    const footer = document.querySelector('.reveal .footer');
    // Verlauf über die ganze zweite Zeile, nicht pro Token neu
    const placeGrad = () => {
      const line = section.querySelector('.tt-grad');
      line.querySelectorAll('.tt-tok').forEach(t => { t.style.setProperty('--gw', line.offsetWidth + 'px'); t.style.setProperty('--gx', -t.offsetLeft + line.offsetLeft + 'px'); });
    };
    let timers = [];
    const later = (fn, ms) => timers.push(setTimeout(fn, ms));
    const stop = () => { timers.forEach(clearTimeout); timers = []; };
    const showCand = (tok, then) => {
      const rows = tok.dataset.c.split('|').map(s => { const k = s.lastIndexOf(':'); return {w: s.slice(0, k), p: +s.slice(k + 1)}; });
      cand.innerHTML = rows.map(r => `<span class="tt-row"><span>${r.w.trim() || '·'}</span><i></i><b>${r.p} %</b></span>`).join('');
      cand.style.left = Math.min(tok.offsetLeft, cand.parentElement.offsetWidth - 440) + 'px';
      cand.style.top = tok.offsetTop + tok.offsetHeight + 4 + 'px';
      cand.classList.add('show');
      const bars = [...cand.querySelectorAll('i')];
      later(() => bars.forEach((b, i) => { b.style.width = rows[i].p + '%'; }), 60);
      later(() => cand.firstElementChild.classList.add('pick'), 520);
      later(() => { tok.classList.add('on'); then(); }, 760);
    };
    const run = () => {
      stop(); placeGrad();
      section.classList.add('tt-run'); section.classList.remove('tt-done');
      toks.forEach(t => t.classList.remove('on')); cand.classList.remove('show');
      let i = 0;
      const step = () => {
        if (i >= toks.length) { later(() => { cand.classList.remove('show'); section.classList.add('tt-done'); }, 500); return; }
        const tok = toks[i++];
        showCand(tok, () => later(step, 260));
      };
      later(step, 700);
    };
    // Punktnetz
    const canvas = section.querySelector('.tt-bg');
    const cfg = Reveal.getConfig(), W = cfg.width * 1.6, H = cfg.height * 1.4, dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = W * dpr; canvas.height = H * dpr; canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
    const ctx = canvas.getContext('2d'); ctx.scale(dpr, dpr);
    const COLS = [[245, 169, 127], [166, 218, 149], [183, 189, 248], [139, 213, 202], [238, 212, 159], [245, 189, 230], [125, 196, 228]];
    const rnd = (a, b) => a + Math.random() * (b - a);
    const pts = Array.from({length: 90}, () => ({x: rnd(0, W), y: rnd(0, H), vx: rnd(-.25, .25), vy: rnd(-.18, .18), c: COLS[Math.random() * COLS.length | 0], r: rnd(1.5, 3.5), ph: rnd(0, 6)}));
    let raf = 0;
    const draw = time => {
      const t = time / 1000;
      ctx.clearRect(0, 0, W, H);
      pts.forEach(p => { p.x += p.vx; p.y += p.vy; if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1; });
      for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
        const a = pts[i], b = pts[j], d = Math.hypot(a.x - b.x, a.y - b.y);
        if (d > 170) continue;
        ctx.strokeStyle = `rgba(${a.c},${(1 - d / 170) * .22})`; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
      }
      pts.forEach(p => { ctx.fillStyle = `rgba(${p.c},${.45 + .35 * Math.sin(t * 1.3 + p.ph)})`; ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill(); });
      raf = requestAnimationFrame(draw);
    };
    let wasOn = false;
    const sync = () => {
      const on = section.classList.contains('present');
      if (footer) footer.style.opacity = on ? '0' : '';
      if (on && !raf) raf = requestAnimationFrame(draw);
      if (!on && raf) { cancelAnimationFrame(raf); raf = 0; }
      if (on && !wasOn) run();
      if (!on) stop();
      wasOn = on;
    };
    Reveal.on('slidechanged', sync);
    sync();
  };
  if (window.Reveal && Reveal.isReady && Reveal.isReady()) init();
  else window.addEventListener('load', init, {once: true});
})();
