// Homepage keyword search for thebestalbuquerque.com
(function () {
  var input = document.getElementById('kw-search');
  var list = document.getElementById('kw-index');
  var empty = document.getElementById('kw-no-results');
  var box = document.getElementById('kw-results');
  if (!input || !list) return;
  var items = list.querySelectorAll('li');
  var links = [];
  items.forEach(function (li) {
    var a = li.querySelector('a');
    if (a) links.push({ text: a.textContent.trim(), href: a.getAttribute('href') });
  });
  function hide() { if (box) box.hidden = true; }
  function render(q) {
    if (!box) return;
    box.innerHTML = '';
    if (!q) { hide(); return; }
    var found = links.filter(function (l) {
      return l.text.toLowerCase().indexOf(q) !== -1;
    }).slice(0, 8);
    if (!found.length) {
      var p = document.createElement('p');
      p.className = 'search-none';
      p.textContent = 'No lists match that search yet. Try another keyword.';
      box.appendChild(p);
    } else {
      found.forEach(function (l, i) {
        var a = document.createElement('a');
        a.href = l.href;
        a.textContent = l.text;
        if (i === 0) a.className = 'active';
        box.appendChild(a);
      });
    }
    box.hidden = false;
  }
  input.addEventListener('input', function () {
    var q = input.value.trim().toLowerCase();
    var visible = 0;
    items.forEach(function (li) {
      var match = !q || li.textContent.toLowerCase().indexOf(q) !== -1;
      li.style.display = match ? '' : 'none';
      if (match) visible++;
    });
    if (empty) empty.style.display = visible ? 'none' : '';
    render(q);
  });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') {
      var first = box && box.querySelector('a');
      if (first) { e.preventDefault(); window.location.href = first.href; }
    } else if (e.key === 'Escape') {
      hide();
      input.blur();
    }
  });
  document.addEventListener('click', function (e) {
    if (box && !box.contains(e.target) && e.target !== input) hide();
  });
})();
