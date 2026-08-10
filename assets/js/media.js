/* =====================================================================
   BLOXFORGE — media runtime
   1. YouTube facade      — no iframe, no Google request, until clicked
   2. Empty-slot renderer — the site reports its own missing evidence
   3. Prompt copy buttons — reference chapters
   4. Scrollspy           — "on this page" rail
   No dependencies, no build step.
   ===================================================================== */
(() => {
  'use strict';

  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  /* ---------------------------------------------------------------
     1. YouTube facade
     <div class="yt-slot" data-video="mcp-mac" data-start="90"></div>
     Renders thumbnail + play button. The iframe is only created on
     click, so a chapter with six references still loads instantly and
     sends nothing to Google until the reader opts in.
     --------------------------------------------------------------- */
  async function mountVideos() {
    const slots = $$('.yt-slot');
    if (!slots.length) return;

    let data;
    try {
      const base = document.body.dataset.assets || 'assets/';
      const res = await fetch(base + 'media.json');
      if (!res.ok) throw new Error('HTTP ' + res.status);
      data = await res.json();
    } catch (err) {
      slots.forEach((s) => {
        s.innerHTML =
          '<p class="need">Video manifest failed to load (' +
          String(err.message) +
          '). The reference still exists in assets/media.json.</p>';
      });
      return;
    }

    slots.forEach((slot) => {
      const key = slot.dataset.video;
      const v = data.videos && data.videos[key];
      if (!v) {
        slot.innerHTML = '<p class="need">Unknown video key: ' + key + '</p>';
        return;
      }

      const start = slot.dataset.start;
      const end = slot.dataset.end;

      const btn = document.createElement('button');
      btn.className = 'yt';
      btn.type = 'button';
      btn.setAttribute('aria-label', 'Play: ' + v.title + ' (opens embedded player)');

      const img = document.createElement('img');
      img.src = v.thumb;
      img.alt = '';
      img.loading = 'lazy';
      img.width = 480;
      img.height = 360;
      // If YouTube's thumbnail host is unreachable (offline, blocked, or the
      // video was pulled), fall back to a titled panel. The facade stays
      // clickable either way — never a broken-image icon.
      img.addEventListener('error', () => {
        img.remove();
        btn.classList.add('yt--nothumb');
        const t = document.createElement('span');
        t.className = 'yt-title';
        t.textContent = v.title;
        btn.prepend(t);
      });

      const play = document.createElement('span');
      play.className = 'play';

      btn.append(img, play);

      btn.addEventListener('click', () => {
        const params = new URLSearchParams({ autoplay: '1', rel: '0', modestbranding: '1' });
        if (start) params.set('start', start);
        if (end) params.set('end', end);

        const frame = document.createElement('iframe');
        // youtube-nocookie: no tracking cookie until the reader chooses to play
        frame.src = 'https://www.youtube-nocookie.com/embed/' + v.id + '?' + params.toString();
        frame.title = v.title;
        frame.allow =
          'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
        frame.allowFullscreen = true;
        frame.referrerPolicy = 'strict-origin-when-cross-origin';

        const holder = document.createElement('div');
        holder.className = 'yt';
        holder.style.cursor = 'default';
        holder.append(frame);
        btn.replaceWith(holder);
      });

      slot.append(btn);

      // Attribution is not optional. Always rendered, never hand-typed.
      const credit = document.createElement('div');
      credit.className = 'credit';
      const clip = start ? ' · clip from ' + fmtTime(start) + (end ? '–' + fmtTime(end) : '') : '';
      credit.innerHTML =
        '<span class="src">' +
        esc(v.title) +
        '</span> — <a href="' +
        esc(v.channel_url) +
        '" rel="noopener nofollow">' +
        esc(v.channel) +
        '</a>' +
        clip +
        '<span class="ver">link checked ' +
        esc(v.verified) +
        '</span>';
      slot.append(credit);
    });
  }

  const esc = (s) =>
    String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  function fmtTime(sec) {
    const s = parseInt(sec, 10);
    if (isNaN(s)) return sec;
    return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  }

  /* ---------------------------------------------------------------
     2. Empty slots
     <figure class="m m--slot" data-need="..." data-fmt="screenshot"
             data-who="connor"></figure>
     Renders a visible labelled gap. A page missing its evidence looks
     missing, which is the point — it keeps the shoot list honest.
     --------------------------------------------------------------- */
  function mountSlots() {
    $$('.m--slot').forEach((fig) => {
      if (fig.querySelector('.m-inner')) return;
      const who = fig.dataset.who || 'connor';
      const whoLabel = who === 'claude' ? 'Claude can capture this' : 'Connor — needs your screen';

      const inner = document.createElement('div');
      inner.className = 'm-inner';
      inner.innerHTML =
        '<span class="fmt">' + esc(fig.dataset.fmt || 'asset') + ' — not captured</span>' +
        '<span class="need">' + esc(fig.dataset.need || '') + '</span>' +
        '<span class="who">' + esc(whoLabel) + '</span>';
      fig.prepend(inner);
    });
  }

  /* ---------------------------------------------------------------
     3. Copy buttons on prompt blocks
     --------------------------------------------------------------- */
  function mountCopy() {
    $$('.prompt').forEach((block) => {
      const btn = block.querySelector('.copy');
      const pre = block.querySelector('pre');
      if (!btn || !pre) return;
      btn.addEventListener('click', async () => {
        try {
          await navigator.clipboard.writeText(pre.innerText.trim());
          const was = btn.textContent;
          btn.textContent = 'Copied';
          btn.dataset.done = '1';
          setTimeout(() => {
            btn.textContent = was;
            delete btn.dataset.done;
          }, 1600);
        } catch {
          btn.textContent = 'Press ⌘C';
          const range = document.createRange();
          range.selectNodeContents(pre);
          const sel = window.getSelection();
          sel.removeAllRanges();
          sel.addRange(range);
        }
      });
    });
  }

  /* ---------------------------------------------------------------
     4. Scrollspy for the "on this page" rail
     --------------------------------------------------------------- */
  function mountSpy() {
    const links = $$('.onthis a');
    if (!links.length) return;
    const byId = new Map();
    links.forEach((a) => {
      const id = a.getAttribute('href');
      if (id && id.startsWith('#')) byId.set(id.slice(1), a);
    });
    const heads = Array.from(byId.keys())
      .map((id) => document.getElementById(id))
      .filter(Boolean);
    if (!heads.length) return;

    const obs = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          links.forEach((a) => a.classList.remove('active'));
          const a = byId.get(e.target.id);
          if (a) a.classList.add('active');
        });
      },
      { rootMargin: '-70px 0px -75% 0px', threshold: 0 }
    );
    heads.forEach((h) => obs.observe(h));
  }

  /* ---------------------------------------------------------------
     5. Phase 0 checklist
     Ticks persist in localStorage so the page is a tool you work
     through over weeks rather than a document you read once. State is
     keyed per item, so adding items never invalidates existing progress.
     --------------------------------------------------------------- */
  const CK_KEY = 'bloxforge-phase0';

  function mountChecklist() {
    const boxes = $$('.ck input[type="checkbox"]');
    if (!boxes.length) return;

    let state = {};
    try {
      state = JSON.parse(localStorage.getItem(CK_KEY) || '{}');
    } catch {
      state = {};
    }

    const save = () => {
      try {
        localStorage.setItem(CK_KEY, JSON.stringify(state));
      } catch {
        /* private browsing — ticks still work for this session */
      }
    };

    const countEl = document.querySelector('[data-count]');
    const barEl = document.querySelector('[data-bar]');
    const blockEl = document.querySelector('[data-blockers]');
    const railBar = document.querySelector('[data-rail-bar]');
    const railCount = document.querySelector('[data-rail-count]');
    const total = boxes.length;

    function refresh() {
      let done = 0;
      let blockersLeft = 0;

      boxes.forEach((b) => {
        const li = b.closest('li');
        // Items verified complete in the repo ship pre-checked. Anything the
        // reader has explicitly ticked or unticked overrides that, so a
        // default can be disagreed with rather than silently imposed.
        const stored = state[b.dataset.key];
        const on = stored === undefined ? b.dataset.default === '1' : stored === 1;
        b.checked = on;
        li.classList.toggle('done', on);
        if (on) done += 1;
        else if (['block', 'queue', 'oneway'].includes(li.dataset.when)) blockersLeft += 1;
      });

      const pct = total ? Math.round((done / total) * 100) : 0;
      if (countEl) countEl.textContent = done + ' / ' + total;
      if (barEl) barEl.style.width = pct + '%';
      if (railBar) railBar.style.width = pct + '%';
      if (railCount) railCount.textContent = done + ' of ' + total;
      if (blockEl) {
        blockEl.textContent = blockersLeft
          ? blockersLeft + ' left that cannot be deferred'
          : 'nothing blocking — go build';
        blockEl.classList.toggle('clear', blockersLeft === 0);
      }

      // per-section tallies
      $$('.ck').forEach((list) => {
        const id = list.dataset.section;
        const items = $$('input[type="checkbox"]', list);
        const n = items.filter((i) => {
          const st = state[i.dataset.key];
          return st === undefined ? i.dataset.default === '1' : st === 1;
        }).length;
        const label = document.querySelector('.done-of[data-for="' + id + '"]');
        if (label) label.textContent = n + ' / ' + items.length;
      });
    }

    boxes.forEach((b) => {
      b.addEventListener('change', () => {
        // Store 0 rather than deleting: an explicit untick of a pre-checked
        // item has to survive a reload, or the default would spring back.
        state[b.dataset.key] = b.checked ? 1 : 0;
        save();
        refresh();
      });
    });

    const reset = document.querySelector('[data-reset]');
    if (reset) {
      reset.addEventListener('click', () => {
        if (!Object.keys(state).length) return;
        if (!window.confirm('Clear your ticks on this device? Items verified in the repo stay checked.')) return;
        state = {};
        save();
        refresh();
      });
    }

    refresh();
  }

  const boot = () => {
    mountSlots();
    mountVideos();
    mountCopy();
    mountSpy();
    mountChecklist();
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
