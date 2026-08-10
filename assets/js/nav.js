/* =====================================================================
   BLOXFORGE — jump menu behaviour
   The menu opens and closes on its own (it is a <details>). This only
   adds the things a native details cannot do: close on Escape, close
   when you click elsewhere, and close after following a link so the
   panel is never left hanging open on the next page in a bfcache
   restore.
   ===================================================================== */
(() => {
  'use strict';

  const jump = document.querySelector('.jump');
  if (!jump) return;

  const close = () => jump.removeAttribute('open');

  document.addEventListener('click', (e) => {
    if (jump.hasAttribute('open') && !jump.contains(e.target)) close();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && jump.hasAttribute('open')) {
      close();
      const s = jump.querySelector('summary');
      if (s) s.focus();
    }
  });

  jump.addEventListener('click', (e) => {
    if (e.target.closest('.jump-panel a')) close();
  });

  window.addEventListener('pageshow', close);
})();
