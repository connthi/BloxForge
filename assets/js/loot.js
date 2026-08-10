/* =====================================================================
   BLOXFORGE — loot table simulator
   Weights are easy to write and hard to feel. This turns a weighted
   table into the two things that actually matter: what the odds really
   are, and how long the unluckiest players wait.
   ===================================================================== */
(() => {
  'use strict';

  const $ = (id) => document.getElementById(id);

  const PRESETS = [
    { name: 'Common',    weight: 1000 },
    { name: 'Uncommon',  weight: 400 },
    { name: 'Rare',      weight: 120 },
    { name: 'Epic',      weight: 30 },
    { name: 'Legendary', weight: 6 },
    { name: 'Mythic',    weight: 1 },
  ];

  let rows = PRESETS.map((r) => ({ ...r }));
  let sim = null;

  const num = (n) => Math.round(n).toLocaleString('en-US');
  const pct = (n) =>
    n >= 1 ? n.toFixed(2) + '%' : n >= 0.01 ? n.toFixed(3) + '%' : n.toFixed(4) + '%';

  function oneIn(p) {
    if (p <= 0) return '—';
    const n = 1 / p;
    return '1 in ' + (n >= 100 ? num(n) : n.toFixed(1));
  }

  function mins(m) {
    if (!Number.isFinite(m) || m <= 0) return '—';
    if (m < 1) return Math.round(m * 60) + 's';
    if (m < 60) return Math.round(m) + 'm';
    if (m < 1440) {
      const h = Math.floor(m / 60);
      const r = Math.round(m % 60);
      return h + 'h' + (r ? ' ' + r + 'm' : '');
    }
    const d = Math.floor(m / 1440);
    const h = Math.round((m % 1440) / 60);
    return d + 'd' + (h ? ' ' + h + 'h' : '');
  }

  /* Pulls needed to see an item at least once, at a given percentile.
     Geometric: P(seen within n) = 1 - (1-p)^n  =>  n = ln(1-q)/ln(1-p) */
  const pullsFor = (p, q) =>
    p <= 0 || p >= 1 ? (p >= 1 ? 1 : Infinity) : Math.log(1 - q) / Math.log(1 - p);

  /* ---------- table editing ---------- */
  function renderRows() {
    const total = rows.reduce((a, r) => a + (r.weight || 0), 0);
    $('rows').innerHTML = rows
      .map((r, i) => {
        const p = total > 0 ? (r.weight || 0) / total : 0;
        return (
          '<tr>' +
          '<td><input class="inp" data-i="' + i + '" data-f="name" value="' + escapeAttr(r.name) + '"></td>' +
          '<td class="num"><input class="inp" style="max-width:92px;text-align:right" type="number" min="0" step="1" data-i="' + i + '" data-f="weight" value="' + (r.weight || 0) + '"></td>' +
          '<td class="num"><span class="ink">' + pct(p * 100) + '</span><br><span style="font-size:var(--t-xs);color:var(--ink-3)">' + oneIn(p) + '</span></td>' +
          '<td class="num"><button class="rm" type="button" data-rm="' + i + '" aria-label="Remove ' + escapeAttr(r.name) + '">&times;</button></td>' +
          '</tr>'
        );
      })
      .join('');

    $('rows').querySelectorAll('input').forEach((el) => {
      el.addEventListener('input', () => {
        const i = +el.dataset.i;
        const f = el.dataset.f;
        rows[i][f] = f === 'weight' ? Math.max(0, parseFloat(el.value) || 0) : el.value;
        if (f === 'weight') { renderRows(); runSim(); }
        else { renderAll(); }
      });
    });
    $('rows').querySelectorAll('[data-rm]').forEach((b) => {
      b.addEventListener('click', () => {
        if (rows.length <= 1) return;
        rows.splice(+b.dataset.rm, 1);
        renderRows();
        runSim();
      });
    });
  }

  const escapeAttr = (s) => String(s).replace(/"/g, '&quot;').replace(/</g, '&lt;');

  /* ---------- simulation ---------- */
  function runSim() {
    const total = rows.reduce((a, r) => a + (r.weight || 0), 0);
    const n = parseInt($('runs').value, 10);
    const counts = new Array(rows.length).fill(0);

    if (total > 0) {
      // cumulative weights, one pass per pull
      const cum = [];
      let acc = 0;
      rows.forEach((r) => { acc += r.weight || 0; cum.push(acc); });
      for (let k = 0; k < n; k++) {
        const x = Math.random() * total;
        let lo = 0, hi = cum.length - 1;
        while (lo < hi) {
          const mid = (lo + hi) >> 1;
          if (x < cum[mid]) hi = mid; else lo = mid + 1;
        }
        counts[lo]++;
      }
    }
    sim = { counts, n, total };
    renderAll();
  }

  /* ---------- render ---------- */
  function renderAll() {
    const total = rows.reduce((a, r) => a + (r.weight || 0), 0);
    const ppm = parseFloat($('ppm').value) || 1;
    $('ppm-out').textContent = ppm;
    $('runs-out').textContent = num(parseInt($('runs').value, 10));
    $('run-count').textContent = num(sim ? sim.n : 0);
    $('k-total').textContent = num(total);

    // rarest row that actually has a weight
    let rarest = null;
    rows.forEach((r) => {
      if ((r.weight || 0) > 0 && (!rarest || r.weight < rarest.weight)) rarest = r;
    });

    if (rarest && total > 0) {
      const p = rarest.weight / total;
      const med = pullsFor(p, 0.5);
      const p90 = pullsFor(p, 0.9);
      $('head-value').textContent = mins(med / ppm);
      $('head-sub').innerHTML =
        'for half your players to see <b>' + escapeAttr(rarest.name) + '</b> (' + oneIn(p) +
        '). The unluckiest tenth are still going at <b>' + mins(p90 / ppm) + '</b>.';
      $('k-rarest').textContent = oneIn(p);
      $('k-rarest-n').textContent = escapeAttr(rarest.name);
      $('k-median').textContent = num(med) + ' pulls';
      $('k-p90').textContent = num(p90) + ' pulls';

      const sessionMins = 25; // the retention target the guide designs around
      const sessions = p90 / ppm / sessionMins;
      $('churn-note').innerHTML =
        'At ' + ppm + ' pulls a minute, the unluckiest 10% need about <b>' +
        sessions.toFixed(1) + ' sessions of 25 minutes</b> before seeing ' +
        escapeAttr(rarest.name) + '.' +
        (sessions > 12
          ? ' That is a long time to promise something and not deliver — consider a pity timer.'
          : ' That is within reach of a returning player.');
    } else {
      ['head-value', 'k-rarest', 'k-median', 'k-p90'].forEach((id) => { $(id).textContent = '—'; });
      $('head-sub').textContent = 'Add at least one item with a weight above zero.';
      $('churn-note').textContent = '';
    }

    // histogram — log scale so a 1-in-2000 row is still visible
    const maxPct = Math.max(...rows.map((r) => (total > 0 ? (r.weight || 0) / total : 0)), 1e-9);
    const scale = (p) => (p <= 0 ? 0 : Math.max(2, (Math.log10(p * 1e6 + 1) / Math.log10(maxPct * 1e6 + 1)) * 100));
    $('hist').innerHTML = rows
      .map((r, i) => {
        const exp = total > 0 ? (r.weight || 0) / total : 0;
        const act = sim && sim.n ? sim.counts[i] / sim.n : 0;
        return (
          '<div class="col" title="' + escapeAttr(r.name) + ' — expected ' + pct(exp * 100) + ', simulated ' + pct(act * 100) + '">' +
          '<div class="bars">' +
          '<div class="b exp" style="height:' + scale(exp) + '%"></div>' +
          '<div class="b" style="height:' + scale(act) + '%"></div>' +
          '</div>' +
          '<div class="t">' + escapeAttr(r.name) + '</div></div>'
        );
      })
      .join('');

    // expected vs simulated
    $('cmp-body').innerHTML = rows
      .map((r, i) => {
        const exp = total > 0 ? (r.weight || 0) / total : 0;
        const act = sim && sim.n ? sim.counts[i] / sim.n : 0;
        const drift = exp > 0 ? ((act - exp) / exp) * 100 : 0;
        const cls = Math.abs(drift) > 15 ? ' style="color:var(--warn)"' : '';
        return (
          '<tr><td class="ink">' + escapeAttr(r.name) + '</td>' +
          '<td class="num">' + pct(exp * 100) + '</td>' +
          '<td class="num">' + pct(act * 100) + '</td>' +
          '<td class="num"' + cls + '>' + (drift >= 0 ? '+' : '') + drift.toFixed(1) + '%</td></tr>'
        );
      })
      .join('');

    // waits
    $('wait-body').innerHTML = rows
      .map((r) => {
        const p = total > 0 ? (r.weight || 0) / total : 0;
        const cell = (q) => {
          const n = pullsFor(p, q);
          return '<td class="num">' + (Number.isFinite(n) ? num(n) + '<br><span style="font-size:var(--t-xs);color:var(--ink-3)">' + mins(n / ppm) + '</span>' : '—') + '</td>';
        };
        return '<tr><td class="ink">' + escapeAttr(r.name) + '</td>' + cell(0.5) + cell(0.75) + cell(0.9) + cell(0.99) + '</tr>';
      })
      .join('');

    renderLuau(total, ppm);
    writeUrl();
  }

  /* ---------- luau export ---------- */
  function renderLuau(total, ppm) {
    const pad = Math.max(...rows.map((r) => r.name.length), 4);
    const items = rows
      .map((r) => {
        const p = total > 0 ? (r.weight || 0) / total : 0;
        const name = '"' + String(r.name).replace(/"/g, '\\"') + '",';
        return (
          '\t{ name = ' + name.padEnd(pad + 3) +
          ' weight = ' + String(r.weight || 0).padStart(6) +
          ' },  -- ' + pct(p * 100).padStart(8) + '  ' + oneIn(p)
        );
      })
      .join('\n');

    $('luau-out').textContent =
`--!strict
--[[
	LootConfig
	Generated by the BLOXFORGE loot simulator.

	Public API:
		LootConfig.Items           -- { { name: string, weight: number } }
		LootConfig.Total           -- sum of every weight
		LootConfig.PullsPerMinute  -- pacing assumption used when this was designed

	Every tunable lives here. Nothing in the loot service should hardcode
	a weight, a name or a rate.
]]

local LootConfig = {}

LootConfig.PullsPerMinute = ${ppm}

LootConfig.Items = {
${items}
}

local total = 0
for _, item in ipairs(LootConfig.Items) do
	total += item.weight
end
LootConfig.Total = total

return LootConfig
`;
  }

  /* ---------- url state ---------- */
  function writeUrl() {
    const t = rows.map((r) => encodeURIComponent(r.name) + ':' + (r.weight || 0)).join(',');
    const p = new URLSearchParams({ t, ppm: $('ppm').value, n: $('runs').value });
    history.replaceState(null, '', '?' + p.toString());
  }

  function readUrl() {
    const p = new URLSearchParams(location.search);
    const t = p.get('t');
    if (t) {
      const parsed = t.split(',').map((chunk) => {
        const idx = chunk.lastIndexOf(':');
        if (idx < 0) return null;
        const w = parseFloat(chunk.slice(idx + 1));
        return { name: decodeURIComponent(chunk.slice(0, idx)), weight: Number.isFinite(w) ? w : 0 };
      }).filter(Boolean);
      if (parsed.length) rows = parsed;
    }
    if (p.get('ppm')) $('ppm').value = p.get('ppm');
    if (p.get('n')) $('runs').value = p.get('n');
  }

  /* ---------- wiring ---------- */
  function boot() {
    readUrl();
    renderRows();
    runSim();

    $('ppm').addEventListener('input', renderAll);
    $('runs').addEventListener('input', () => { $('runs-out').textContent = num(parseInt($('runs').value, 10)); });
    $('runs').addEventListener('change', runSim);
    $('resim').addEventListener('click', runSim);

    $('add-row').addEventListener('click', () => {
      rows.push({ name: 'New item', weight: 10 });
      renderRows();
      runSim();
    });
    $('load-preset').addEventListener('click', () => {
      rows = PRESETS.map((r) => ({ ...r }));
      renderRows();
      runSim();
    });

    const flash = (btn, msg) => {
      const was = btn.textContent;
      btn.textContent = msg;
      btn.dataset.done = '1';
      setTimeout(() => { btn.textContent = was; delete btn.dataset.done; }, 1600);
    };

    $('copy-luau').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText($('luau-out').textContent);
        flash($('copy-luau'), 'Copied');
      } catch { flash($('copy-luau'), 'Copy failed'); }
    });
    $('share').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(location.href);
        flash($('share'), 'Link copied');
      } catch { flash($('share'), 'Copy failed'); }
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
