// Home-page picker. Without JS every answer is listed; with it, one shows at a time.
(function () {
  var app = document.getElementById('pick-app');
  if (!app) return;
  var btns = app.querySelectorAll('button[data-pick]');
  app.classList.add('live');
  function show(id, scroll) {
    var hit = false;
    btns.forEach(function (b) {
      var on = b.dataset.pick === id;
      if (on) hit = true;
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      document.getElementById('ans-' + b.dataset.pick).classList.toggle('on', on);
    });
    if (hit && scroll) app.querySelector('.answers').scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    return hit;
  }
  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      show(b.dataset.pick, true);
      history.replaceState(null, '', '#make-' + b.dataset.pick); // shareable answer
    });
  });
  function fromHash() {
    var m = /^#make-(\w+)$/.exec(location.hash);
    return !!(m && show(m[1], true));
  }
  window.addEventListener('hashchange', fromHash);
  if (!fromHash()) show('figure', false);
})();

// Comparison table: on a phone, show one column at a time so all filaments fit on a screen.
(function () {
  var table = document.getElementById('cmp');
  if (!table) return;
  var btns = document.querySelectorAll('.by button');
  function col(n) {
    table.dataset.col = n;
    btns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.col === n ? 'true' : 'false'); });
    table.querySelectorAll('tr').forEach(function (tr) {
      Array.prototype.forEach.call(tr.children, function (c, i) { c.classList.toggle('show', i === 0 || String(i) === n); });
    });
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { col(b.dataset.col); }); });
  col('1');
})();
