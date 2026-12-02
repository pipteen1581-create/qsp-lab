// Search + topic filter for the publications page. No editing needed.
(function () {
  var q = document.getElementById('pub-q');
  var chips = document.querySelectorAll('.chip');
  var count = document.getElementById('pub-count');
  var tag = '';
  function apply() {
    var term = q.value.trim().toLowerCase(), shown = 0;
    document.querySelectorAll('.pub-year').forEach(function (sec) {
      var any = false;
      sec.querySelectorAll('.pub').forEach(function (li) {
        var ok = (!tag || (' ' + li.dataset.tags + ' ').indexOf(' ' + tag + ' ') >= 0) &&
                 (!term || li.textContent.toLowerCase().indexOf(term) >= 0);
        li.hidden = !ok; if (ok) { any = true; shown++; }
      });
      sec.hidden = !any;
    });
    count.textContent = shown + (shown === 1 ? ' publication' : ' publications');
  }
  q.addEventListener('input', apply);
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      tag = c.dataset.tag;
      chips.forEach(function (o) { o.setAttribute('aria-pressed', o === c ? 'true' : 'false'); });
      apply();
    });
  });
})();
