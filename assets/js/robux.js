/* =====================================================================
   BLOXFORGE — Robux to dollars
   Models the full chain: player spend -> platform cut -> earned Robux
   -> DevEx conversion -> USD, at either DevEx rate or a blend of both.
   Every rate is an input rather than a constant, because Roblox changes
   them and a calculator with last year's numbers baked in is worse than
   no calculator.
   ===================================================================== */
(() => {
  'use strict';

  const $ = (id) => document.getElementById(id);
  const DEFAULTS = { cut: 30, rateStd: 0.0038, rateHi: 0.0054, minCash: 30000, robuxCost: 1.0 };

  const usd = (n) =>
    n >= 1000
      ? '$' + n.toLocaleString('en-US', { maximumFractionDigits: 0 })
      : '$' + n.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const num = (n) => Math.round(n).toLocaleString('en-US');
  const cents = (n) => (n >= 100 ? (n / 100).toFixed(2).replace(/^/, '$') : n.toFixed(1) + '¢');

  let mode = 'fwd';        // fwd | rev
  let salesSrc = 'units';  // units | traffic

  /* ---------- state helpers ---------- */
  function readInputs() {
    const v = (id, d) => {
      const n = parseFloat($(id).value);
      return Number.isFinite(n) ? n : d;
    };
    return {
      price: Math.max(1, v('price', 99)),
      units: Math.max(0, v('units', 0)),
      dau: Math.max(0, v('dau', 0)),
      conv: Math.max(0, v('conv', 0)),
      target: Math.max(0, v('target', 0)),
      vshare: Math.min(100, Math.max(0, v('vshare', 0))) / 100,
      cut: Math.min(100, Math.max(0, v('cut', DEFAULTS.cut))) / 100,
      rateStd: Math.max(0, v('rate-std', DEFAULTS.rateStd)),
      rateHi: Math.max(0, v('rate-hi', DEFAULTS.rateHi)),
      minCash: Math.max(0, v('mincash', DEFAULTS.minCash)),
      robuxCost: Math.max(0.01, v('robuxcost', DEFAULTS.robuxCost)),
    };
  }

  /* ---------- the model ---------- */
  function compute(i) {
    const blended = i.rateStd * (1 - i.vshare) + i.rateHi * i.vshare;

    let units;
    if (mode === 'rev') {
      // target USD per month -> earned Robux -> gross Robux -> units
      const earnedNeeded = blended > 0 ? i.target / blended : 0;
      const grossNeeded = i.cut < 1 ? earnedNeeded / (1 - i.cut) : 0;
      units = i.price > 0 ? grossNeeded / i.price : 0;
    } else if (salesSrc === 'traffic') {
      units = i.dau * (i.conv / 100) * 30; // buyers per day, over a month
    } else {
      units = i.units;
    }

    const gross = units * i.price;
    const cutAmt = gross * i.cut;
    const earned = gross - cutAmt;
    const payout = earned * blended;

    // cents reaching you per 100 Robux of player spend
    const per100 = 100 * (1 - i.cut) * blended * 100;
    // the same 100 Robux cost the player this much, in cents
    const playerCents = i.robuxCost * 100;

    const youShare = playerCents > 0 ? per100 / playerCents : 0;
    const cutShare = i.cut;
    const lossShare = Math.max(0, 1 - cutShare - youShare);

    return {
      blended, units, gross, cutAmt, earned, payout,
      per100, playerCents, youShare, cutShare, lossShare,
      playerMoney: (gross * i.robuxCost) / 100,
      stdPayout: earned * i.rateStd,
      hiPayout: earned * i.rateHi,
      per100Std: 100 * (1 - i.cut) * i.rateStd * 100,
      per100Hi: 100 * (1 - i.cut) * i.rateHi * 100,
    };
  }

  /* ---------- render ---------- */
  function render() {
    const i = readInputs();
    const r = compute(i);

    $('conv-out').textContent = i.conv.toFixed(1) + '%';
    $('vshare-out').textContent = Math.round(i.vshare * 100) + '%';

    // headline
    if (mode === 'rev') {
      $('head-label').textContent = 'To clear ' + usd(i.target) + ' a month you must sell';
      $('head-value').textContent = num(r.units) + ' units';
      $('head-sub').innerHTML =
        'at <b>R$' + num(i.price) + '</b> each &mdash; that is <b>' + num(r.gross) +
        ' Robux</b> of player spend, or about <b>' + num(r.units / 30) + ' sales a day</b>.';
    } else {
      $('head-label').textContent = 'You take home';
      $('head-value').textContent = usd(r.payout);
      $('head-sub').innerHTML =
        'from <b>' + num(r.units) + '</b> sales at <b>R$' + num(i.price) +
        '</b>. Players spent <b>' + num(r.gross) + ' Robux</b> to produce it.';
    }

    // kpis
    $('k-gross').textContent = num(r.gross);
    $('k-cut').textContent = num(r.cutAmt);
    $('k-cut-n').textContent = (i.cut * 100).toFixed(0) + '% to Roblox';
    $('k-earned').textContent = num(r.earned);
    $('k-per100').textContent = cents(r.per100);
    $('k-per100-n').textContent =
      (r.youShare * 100).toFixed(1) + '% of what a player pays';

    // chain
    const pct = (x) => (x * 100).toFixed(1) + '%';
    const setSeg = (el, share, label) => {
      const e = $(el);
      e.style.flexBasis = pct(share);
      e.style.flexGrow = '0';
      e.textContent = share > 0.11 ? label : '';
      e.title = label;
    };
    setSeg('seg-cut', r.cutShare, cents(r.cutShare * r.playerCents));
    setSeg('seg-loss', r.lossShare, cents(r.lossShare * r.playerCents));
    setSeg('seg-you', Math.min(1, r.youShare), cents(r.per100));

    // cashout meter
    const prog = i.minCash > 0 ? Math.min(1, r.earned / i.minCash) : 1;
    const bar = $('cash-bar');
    bar.style.width = (prog * 100).toFixed(1) + '%';
    bar.classList.toggle('done', prog >= 1);
    $('cash-min').textContent = 'minimum ' + num(i.minCash) + ' R$';
    if (prog >= 1) {
      $('cash-left').textContent =
        'clears the cashout minimum — ' + num(r.earned - i.minCash) + ' R$ over';
    } else {
      const short = i.minCash - r.earned;
      const more = i.price > 0 && i.cut < 1 ? short / (i.price * (1 - i.cut)) : 0;
      $('cash-left').textContent =
        num(short) + ' R$ short — about ' + num(more) + ' more sales';
    }

    // comparison
    $('c-std').textContent = usd(r.stdPayout);
    $('c-hi').textContent = usd(r.hiPayout);
    $('c-cs').textContent = usd(r.playerMoney);
    $('c-std-p').textContent = cents(r.per100Std);
    $('c-hi-p').textContent = cents(r.per100Hi);
    $('c-cs-p').textContent = cents(r.playerCents);

    const mult = r.payout > 0 ? r.playerMoney / r.payout : 0;
    $('cs-note').innerHTML = mult > 0
      ? 'The same customer money spent on a Creator Store listing pays you about <b>' +
        mult.toFixed(1) + '&times;</b> more, because the Creator Store pays 100% of net proceeds in ' +
        'USD with no conversion step. That gap is the entire argument for selling to developers ' +
        'as well as to players. It assumes a player pays ' + usd(i.robuxCost) + ' per 100 R$ &mdash; ' +
        'adjust that under Rates if your audience buys Robux differently.'
      : '';

    // projection
    const rows = [
      ['Per day', r.units / 30],
      ['Per month', r.units],
      ['Per year', r.units * 12],
    ];
    $('proj-body').innerHTML = rows
      .map(([label, u]) => {
        const g = u * i.price;
        const e = g * (1 - i.cut);
        return (
          '<tr><td>' + label + '</td><td class="num">' + num(u) +
          '</td><td class="num">' + num(e) +
          '</td><td class="num ink">' + usd(e * r.blended) + '</td></tr>'
        );
      })
      .join('');

    writeUrl(i);
  }

  /* ---------- url state ---------- */
  const URL_KEYS = ['price', 'units', 'dau', 'conv', 'target', 'vshare', 'cut', 'rate-std', 'rate-hi', 'mincash', 'robuxcost'];

  function writeUrl() {
    const p = new URLSearchParams();
    p.set('m', mode);
    p.set('s', salesSrc);
    URL_KEYS.forEach((k) => p.set(k, $(k).value));
    history.replaceState(null, '', '?' + p.toString());
  }

  function readUrl() {
    const p = new URLSearchParams(location.search);
    if (!p.toString()) return;
    if (p.get('m')) mode = p.get('m') === 'rev' ? 'rev' : 'fwd';
    if (p.get('s')) salesSrc = p.get('s') === 'traffic' ? 'traffic' : 'units';
    URL_KEYS.forEach((k) => {
      const v = p.get(k);
      if (v !== null && $(k)) $(k).value = v;
    });
  }

  /* ---------- mode switching ---------- */
  function setMode(next) {
    mode = next;
    $('mode-fwd').setAttribute('aria-pressed', String(next === 'fwd'));
    $('mode-rev').setAttribute('aria-pressed', String(next === 'rev'));
    $('fwd-block').hidden = next !== 'fwd';
    $('rev-block').hidden = next !== 'rev';
    render();
  }

  function setSrc(next) {
    salesSrc = next;
    $('src-units').setAttribute('aria-pressed', String(next === 'units'));
    $('src-traffic').setAttribute('aria-pressed', String(next === 'traffic'));
    $('units-field').hidden = next !== 'units';
    $('traffic-fields').hidden = next !== 'traffic';
    render();
  }

  /* ---------- wiring ---------- */
  function boot() {
    readUrl();

    document.querySelectorAll('.tool input').forEach((el) => {
      el.addEventListener('input', render);
    });

    $('mode-fwd').addEventListener('click', () => setMode('fwd'));
    $('mode-rev').addEventListener('click', () => setMode('rev'));
    $('src-units').addEventListener('click', () => setSrc('units'));
    $('src-traffic').addEventListener('click', () => setSrc('traffic'));

    document.querySelectorAll('#price-presets button').forEach((b) => {
      b.addEventListener('click', () => { $('price').value = b.dataset.p; render(); });
    });
    document.querySelectorAll('[data-t]').forEach((b) => {
      b.addEventListener('click', () => { $('target').value = b.dataset.t; render(); });
    });

    $('reset-rates').addEventListener('click', () => {
      $('cut').value = DEFAULTS.cut;
      $('rate-std').value = DEFAULTS.rateStd;
      $('rate-hi').value = DEFAULTS.rateHi;
      $('mincash').value = DEFAULTS.minCash;
      $('robuxcost').value = DEFAULTS.robuxCost;
      render();
    });

    const flash = (btn, msg) => {
      const was = btn.textContent;
      btn.textContent = msg;
      btn.dataset.done = '1';
      setTimeout(() => { btn.textContent = was; delete btn.dataset.done; }, 1600);
    };

    $('share').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(location.href);
        flash($('share'), 'Link copied');
      } catch { flash($('share'), 'Copy failed'); }
    });

    $('copy-summary').addEventListener('click', async () => {
      const i = readInputs();
      const r = compute(i);
      const txt = [
        'Robux -> dollars',
        'Price: R$' + num(i.price) + '  |  Units: ' + num(r.units),
        'Gross: ' + num(r.gross) + ' R$',
        'Platform cut (' + (i.cut * 100).toFixed(0) + '%): ' + num(r.cutAmt) + ' R$',
        'Earned: ' + num(r.earned) + ' R$',
        'Payout: ' + usd(r.payout) + ' at ' + r.blended.toFixed(4) + '/R$',
        'Reaches you: ' + cents(r.per100) + ' per 100 R$ spent',
        'Same money via Creator Store: ' + usd(r.playerMoney),
        location.href,
      ].join('\n');
      try {
        await navigator.clipboard.writeText(txt);
        flash($('copy-summary'), 'Copied');
      } catch { flash($('copy-summary'), 'Copy failed'); }
    });

    setMode(mode);
    setSrc(salesSrc);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
