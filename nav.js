// Page selector: turns the unit/chapter eyebrow on each chapter page into a
// jump-to-page dropdown. The label stays as written; a transparent native
// <select> sits over it, so phones get the system picker and keyboards work.
// Template from the field-map skill: copy to the site root as nav.js and fill PAGES.
// Canonical live copy: technical-ai-safety-field-map/nav.js.
(function () {
  // Fill from the index cards: [group label, [[path from site root, option label], ...]].
  // The first group is the home page. Example from the TAS map:
  var PAGES = [["Start here", [["index.html", "Home · which one should I use?"], ["which-spool.html", "Which spool do I have?"], ["basics.html", "The basics that decide everything"]]], ["Have or likely have", [["filaments/pla-basic.html", "PLA Basic"], ["filaments/pla-matte.html", "PLA Matte"], ["filaments/pla-silk.html", "PLA Silk and Silk+"], ["filaments/tpu.html", "TPU 95A, 90A and 85A"], ["filaments/tpu-for-ams.html", "TPU for AMS"]]], ["Worth exploring", [["filaments/petg.html", "PETG"], ["filaments/pla-tough.html", "PLA Tough+ and PLA+"], ["filaments/wood-marble.html", "PLA Wood and Marble"], ["filaments/glow.html", "PLA Glow"], ["filaments/color.html", "Multicolor and color-changing"], ["filaments/aero.html", "PLA Aero (foaming)"], ["filaments/supports.html", "Support materials"], ["filaments/asa-abs.html", "ASA and ABS"], ["filaments/carbon-fiber.html", "Carbon-fiber blends"], ["filaments/nylon.html", "Nylon (PA)"], ["filaments/polycarbonate.html", "Polycarbonate (PC)"]]], ["Fine print", [["disagree.html", "Where the sources disagree"]]]];

  var root = new URL('.', document.currentScript.src);
  function init() {
    var box = document.querySelector('main .eyebrow .box');
    if (!box) return;
    var here = location.pathname.replace(/\/$/, '/index.html');
    var sel = document.createElement('select');
    sel.className = 'page-select';
    sel.setAttribute('aria-label', 'Jump to page');
    var current = null;
    PAGES.forEach(function (g) {
      var og = document.createElement('optgroup');
      og.label = g[0];
      g[1].forEach(function (p) {
        var o = new Option(p[1], new URL(p[0], root).href);
        if (new URL(p[0], root).pathname === here) { o.selected = true; current = o.value; }
        og.appendChild(o);
      });
      sel.appendChild(og);
    });
    if (!current) return; // page not in the list: leave the eyebrow alone
    sel.addEventListener('change', function () { if (sel.value !== current) location.href = sel.value; });
    // Back/forward restores the changed value from the bfcache; put it back.
    addEventListener('pageshow', function () { sel.value = current; });
    box.classList.add('page-pick');
    // Comments mode (annotate.js) comments on selected text, so there only the caret opens the
    // list and the label stays selectable. ponytail: read once at load; toggling comments
    // mid-page keeps the old hit area until reload.
    var annot = /[?&]annotate=(1|true|on)\b/.test(location.search);
    try { annot = annot || (localStorage.getItem('blogAnnotate') === '1' && !/[?&]annotate=(0|false|off)\b/.test(location.search)); } catch (e) {}
    if (annot) box.classList.add('page-pick-caret');
    box.appendChild(sel);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
