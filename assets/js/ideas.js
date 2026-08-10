/* =====================================================================
   BLOXFORGE — idea bank
   Ranking is computed from the weights, so the order on screen always
   matches the numbers. Sort by any column; filter by status.
   ===================================================================== */
(() => {
  'use strict';

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  const KEYS = ['rep', 'play', 'cash', 'ease', 'pop'];
  const DEFAULTS = { rep: 1.5, play: 1, cash: 1.5, ease: 2, pop: 1 };

  let weights = { ...DEFAULTS };
  let filter = 'all';
  let sortKey = 'total';
  let sortDir = -1; // -1 high to low

  const rows = () => $$('#rows tr');

  function scoreOf(tr) {
    let total = 0;
    let max = 0;
    for (const k of KEYS) {
      const w = weights[k] || 0;
      total += Number(tr.dataset[k]) * w;
      max += 5 * w;
    }
    return max > 0 ? (total / max) * 100 : 0;
  }

  function apply() {
    const all = rows();

    all.forEach((tr) => {
      tr.dataset.total = scoreOf(tr).toFixed(1);
      $('.total', tr).textContent = Number(tr.dataset.total).toFixed(0);
    });

    // Ruled-out rows are scored for comparison but never ranked or shown
    // as candidates — they are on the page to make the decision visible.
    const visible = all.filter((tr) => {
      const st = tr.dataset.status;
      if (st === 'excluded') return filter === 'all';
      return filter === 'all' || st === filter;
    });

    const sorted = [...visible].sort((a, b) => {
      if (sortKey === 'name') {
        const av = $('b', a).textContent;
        const bv = $('b', b).textContent;
        return av.localeCompare(bv) * (sortDir === -1 ? 1 : -1);
      }
      return (Number(a.dataset[sortKey]) - Number(b.dataset[sortKey])) * sortDir;
    });

    const body = $('#rows');
    all.forEach((tr) => { tr.hidden = true; });
    sorted.forEach((tr, i) => {
      tr.hidden = false;
      const excluded = tr.dataset.status === 'excluded';
      $('.rank', tr).textContent = excluded ? '—' : String(i + 1);
      tr.classList.toggle('is-excluded', excluded);
      body.append(tr);
    });

    // headline: best non-excluded row under the current weighting
    const ranked = sorted.filter((tr) => tr.dataset.status !== 'excluded');
    if (ranked.length && sortKey === 'total' && sortDir === -1) {
      const top = ranked[0];
      const second = ranked[1];
      $('#winner').textContent = $('b', top).textContent;
      const gap = second ? Number(top.dataset.total) - Number(second.dataset.total) : 0;
      $('#verdict').innerHTML = second
        ? (gap < 3
            ? `Only <b>${gap.toFixed(1)} points</b> ahead of ${$('b', second).textContent}. Under this weighting the two are indistinguishable — pick on something the scores do not capture.`
            : `<b>${gap.toFixed(1)} points</b> ahead of ${$('b', second).textContent}, scoring ${Number(top.dataset.total).toFixed(0)} out of 100.`)
        : '';
    } else if (sortKey !== 'total' || sortDir !== -1) {
      $('#winner').textContent = 'Sorted by ' + sortKey;
      $('#verdict').textContent = 'Sort by Score to see the ranking again.';
    }

    $$('.sortable').forEach((th) => {
      th.classList.toggle('sorted', th.dataset.sort === sortKey);
      th.dataset.dir = th.dataset.sort === sortKey ? (sortDir === -1 ? 'desc' : 'asc') : '';
    });
  }

  function boot() {
    $$('input[data-w]').forEach((el) => {
      el.addEventListener('input', () => {
        const k = el.dataset.w;
        weights[k] = parseFloat(el.value);
        $('#wv-' + k).textContent = weights[k] + '×';
        apply();
      });
    });

    $('#w-reset').addEventListener('click', () => {
      weights = { ...DEFAULTS };
      KEYS.forEach((k) => {
        $('#w-' + k).value = DEFAULTS[k];
        $('#wv-' + k).textContent = DEFAULTS[k] + '×';
      });
      apply();
    });

    $$('.sortable').forEach((th) => {
      th.addEventListener('click', () => {
        const k = th.dataset.sort;
        if (sortKey === k) sortDir = -sortDir;
        else { sortKey = k; sortDir = k === 'name' ? -1 : -1; }
        apply();
      });
    });

    $$('[data-f]').forEach((b) => {
      b.addEventListener('click', () => {
        filter = b.dataset.f;
        $$('[data-f]').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
        apply();
      });
    });

    apply();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
