/* =====================================================================
   BLOXFORGE — concept scorer
   The chapter 05 rubric, made operable. Scores are yours; the weighting
   is where you find out what you actually optimise for.
   ===================================================================== */
(() => {
  'use strict';

  const $ = (id) => document.getElementById(id);

  /* The five criteria, verbatim from chapter 05. `def` is the business
     default weight: hook clarity and product yield carry more because the
     plan's whole thesis is that the systems are the product. */
  const CRITERIA = [
    { id: 'speed', name: 'Build speed', def: 1,
      lo: 'Months to a playable version', hi: 'Playable prototype in under two weeks' },
    { id: 'scale', name: 'Content scaling', def: 1,
      lo: 'New content needs bespoke art or level design', hi: 'New content is a config entry' },
    { id: 'money', name: 'Monetization fit', def: 1,
      lo: 'Purchases feel bolted on', hi: 'Players want the upgrade before you offer it' },
    { id: 'hook', name: 'Hook clarity', def: 1.5,
      lo: 'Needs a paragraph to explain', hi: 'Obvious from the icon alone' },
    { id: 'yield', name: 'Product yield', def: 2,
      lo: 'Builds nothing reusable', hi: 'Forces you to build 4+ sellable systems' },
  ];

  /* Starting estimates read off the genre table in chapter 05. Explicitly
     a starting point — the UI says so. */
  const SEED = [
    { name: 'Collector simulator', s: { speed: 4, scale: 5, money: 5, hook: 4, yield: 5 } },
    { name: 'Tycoon',              s: { speed: 5, scale: 4, money: 4, hook: 5, yield: 3 } },
    { name: 'Sim × RPG hybrid', s: { speed: 2, scale: 4, money: 5, hook: 3, yield: 5 } },
    { name: 'Obby',                s: { speed: 5, scale: 2, money: 2, hook: 5, yield: 1 } },
    { name: 'Horror, round-based', s: { speed: 3, scale: 3, money: 3, hook: 4, yield: 2 } },
  ];

  let concepts = SEED.map((c) => ({ name: c.name, s: { ...c.s } }));
  let weights = Object.fromEntries(CRITERIA.map((c) => [c.id, c.def]));

  const esc = (s) => String(s).replace(/[&<>"]/g, (c) =>
    ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  /* ---------- scoring ---------- */
  function scoreOf(c) {
    let total = 0;
    let max = 0;
    for (const crit of CRITERIA) {
      const w = weights[crit.id] || 0;
      total += (c.s[crit.id] || 0) * w;
      max += 5 * w;
    }
    return { total, max, pct: max > 0 ? (total / max) * 100 : 0 };
  }

  function ranked() {
    return concepts
      .map((c) => ({ ...c, ...scoreOf(c) }))
      .sort((a, b) => b.pct - a.pct);
  }

  /* ---------- render ---------- */
  function renderWeights() {
    $('weights').innerHTML = CRITERIA.map((c) => `
      <div class="field">
        <label for="w-${c.id}">${esc(c.name)}<span class="hint" id="wv-${c.id}">${weights[c.id]}&times;</span></label>
        <input type="range" id="w-${c.id}" min="0" max="3" step="0.5" value="${weights[c.id]}">
      </div>`).join('');
    CRITERIA.forEach((c) => {
      $('w-' + c.id).addEventListener('input', (e) => {
        weights[c.id] = parseFloat(e.target.value);
        $('wv-' + c.id).textContent = weights[c.id] + '×';
        renderAll();
      });
    });
  }

  function renderRubric() {
    $('rubric').innerHTML = CRITERIA.map((c) => `
      <div style="border-top:1px solid var(--line);padding:12px 0">
        <div style="font-weight:650;color:var(--ink);font-size:var(--t-ui);margin-bottom:5px">${esc(c.name)}</div>
        <div style="font-size:var(--t-sm);color:var(--ink-3);line-height:1.45">
          <b style="color:var(--fail)">1</b> ${esc(c.lo)}<br>
          <b style="color:var(--ok)">5</b> ${esc(c.hi)}
        </div>
      </div>`).join('');
  }

  function renderGrid() {
    const head = '<thead><tr><th>Concept</th>' +
      CRITERIA.map((c) => `<th class="num" title="${esc(c.name)}">${esc(c.name.split(' ')[0])}</th>`).join('') +
      '<th class="num">Score</th><th></th></tr></thead>';

    const rows = concepts.map((c, i) => {
      const sc = scoreOf(c);
      const cells = CRITERIA.map((crit) => {
        const opts = [1, 2, 3, 4, 5].map((n) =>
          `<option value="${n}"${c.s[crit.id] === n ? ' selected' : ''}>${n}</option>`).join('');
        return `<td class="num"><select class="inp" style="width:58px;padding:5px 6px" data-i="${i}" data-c="${crit.id}" aria-label="${esc(c.name)} — ${esc(crit.name)}">${opts}</select></td>`;
      }).join('');
      return `<tr>
        <td><input class="inp" data-i="${i}" data-f="name" value="${esc(c.name)}" style="min-width:150px"></td>
        ${cells}
        <td class="num ink">${sc.pct.toFixed(0)}%</td>
        <td class="num"><button class="rm" type="button" data-rm="${i}" aria-label="Remove ${esc(c.name)}">&times;</button></td>
      </tr>`;
    }).join('');

    $('grid').innerHTML = head + '<tbody>' + rows + '</tbody>';

    $('grid').querySelectorAll('select').forEach((el) => {
      el.addEventListener('change', () => {
        concepts[+el.dataset.i].s[el.dataset.c] = parseInt(el.value, 10);
        renderAll();
      });
    });
    $('grid').querySelectorAll('input[data-f="name"]').forEach((el) => {
      el.addEventListener('input', () => {
        concepts[+el.dataset.i].name = el.value;
        renderResults();
      });
    });
    $('grid').querySelectorAll('[data-rm]').forEach((b) => {
      b.addEventListener('click', () => {
        if (concepts.length <= 2) return;
        concepts.splice(+b.dataset.rm, 1);
        renderAll();
      });
    });
  }

  function renderResults() {
    const list = ranked();
    const top = list[0];
    const second = list[1];

    $('winner').textContent = top ? top.name : '—';

    if (top && second) {
      const gap = top.pct - second.pct;
      const close = gap < 6;
      $('verdict').innerHTML = close
        ? `Only <b>${gap.toFixed(1)} points</b> clear of ${esc(second.name)}. That is inside the noise of your own scoring — the criteria are not separating these. Pick on a tiebreak you can defend and write down what it was.`
        : `<b>${gap.toFixed(1)} points</b> clear of ${esc(second.name)}. That is a real margin under your current weighting.`;
    } else {
      $('verdict').textContent = 'Add at least two concepts.';
    }

    $('ranking').innerHTML = list.map((c, i) => `
      <div style="margin-bottom:14px">
        <div style="display:flex;gap:10px;align-items:baseline;margin-bottom:5px">
          <span style="font-family:var(--mono);font-size:var(--t-xs);color:var(--ink-3)">${i + 1}</span>
          <span style="font-weight:650;color:var(--ink);font-size:var(--t-ui)">${esc(c.name)}</span>
          <span style="margin-left:auto;font-family:var(--mono);font-size:var(--t-ui);color:${i === 0 ? 'var(--accent)' : 'var(--ink-3)'};font-weight:${i === 0 ? 700 : 400}">${c.pct.toFixed(0)}%</span>
        </div>
        <div style="height:8px;background:var(--surface-2);border-radius:4px;overflow:hidden">
          <div style="height:100%;width:${c.pct.toFixed(1)}%;background:${i === 0 ? 'var(--accent)' : 'var(--line-2)'};transition:width .25s"></div>
        </div>
      </div>`).join('');

    renderMarkdown(list);
    writeUrl();
  }

  function renderMarkdown(list) {
    const today = new Date().toISOString().slice(0, 10);
    const top = list[0];
    if (!top) { $('md-out').textContent = ''; return; }
    const gap = list[1] ? top.pct - list[1].pct : 0;
    const wline = CRITERIA.map((c) => `${c.name} ${weights[c.id]}×`).join(', ');
    const table = [
      '| Concept | ' + CRITERIA.map((c) => c.name).join(' | ') + ' | Score |',
      '|---|' + CRITERIA.map(() => '---|').join('') + '---|',
      ...list.map((c) =>
        `| ${c.name} | ` + CRITERIA.map((crit) => c.s[crit.id]).join(' | ') + ` | ${c.pct.toFixed(0)}% |`),
    ].join('\n');

    $('md-out').textContent =
`## ${today} — First game: ${top.name}

**Decision.** ${top.name} is the first prototype.

**How.** Scored against the five criteria in chapter 05, weighted
${wline}.

${table}

**Margin.** ${gap.toFixed(1)} points clear of ${list[1] ? list[1].name : 'nothing else'}.${
  gap < 6 ? '\n\n**Caution.** That margin is inside the noise of my own scoring. The criteria did\nnot separate these two. Tiebreak used: [WRITE IT DOWN].' : ''}

**Revisit when.** The prototype is published and has a week of retention
data, or the 60-second bounce says the hook does not land.
`;
  }

  const renderAll = () => { renderGrid(); renderResults(); };

  /* ---------- url state ---------- */
  function writeUrl() {
    const c = concepts.map((x) =>
      encodeURIComponent(x.name) + ':' + CRITERIA.map((k) => x.s[k.id]).join('')).join(',');
    const w = CRITERIA.map((k) => weights[k.id]).join(',');
    history.replaceState(null, '', '?c=' + c + '&w=' + w);
  }

  function readUrl() {
    const p = new URLSearchParams(location.search);
    const c = p.get('c');
    if (c) {
      const parsed = c.split(',').map((chunk) => {
        const i = chunk.lastIndexOf(':');
        if (i < 0) return null;
        const digits = chunk.slice(i + 1);
        if (digits.length !== CRITERIA.length) return null;
        const s = {};
        CRITERIA.forEach((crit, n) => { s[crit.id] = parseInt(digits[n], 10) || 1; });
        return { name: decodeURIComponent(chunk.slice(0, i)), s };
      }).filter(Boolean);
      if (parsed.length >= 2) concepts = parsed;
    }
    const w = p.get('w');
    if (w) {
      const parts = w.split(',').map(parseFloat);
      if (parts.length === CRITERIA.length && parts.every(Number.isFinite)) {
        CRITERIA.forEach((crit, n) => { weights[crit.id] = parts[n]; });
      }
    }
  }

  /* ---------- wiring ---------- */
  function boot() {
    readUrl();
    renderWeights();
    renderRubric();
    renderAll();

    $('w-equal').addEventListener('click', () => {
      CRITERIA.forEach((c) => { weights[c.id] = 1; });
      renderWeights(); renderAll();
    });
    $('w-default').addEventListener('click', () => {
      CRITERIA.forEach((c) => { weights[c.id] = c.def; });
      renderWeights(); renderAll();
    });
    $('add-concept').addEventListener('click', () => {
      concepts.push({ name: 'New concept', s: Object.fromEntries(CRITERIA.map((c) => [c.id, 3])) });
      renderAll();
    });
    $('reset').addEventListener('click', () => {
      concepts = SEED.map((c) => ({ name: c.name, s: { ...c.s } }));
      CRITERIA.forEach((c) => { weights[c.id] = c.def; });
      renderWeights(); renderAll();
    });

    const flash = (btn, msg) => {
      const was = btn.textContent;
      btn.textContent = msg; btn.dataset.done = '1';
      setTimeout(() => { btn.textContent = was; delete btn.dataset.done; }, 1600);
    };
    $('copy-md').addEventListener('click', async () => {
      try { await navigator.clipboard.writeText($('md-out').textContent); flash($('copy-md'), 'Copied'); }
      catch { flash($('copy-md'), 'Copy failed'); }
    });
    $('share').addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(location.href); flash($('share'), 'Link copied'); }
      catch { flash($('share'), 'Copy failed'); }
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
