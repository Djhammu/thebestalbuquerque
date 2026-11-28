// Homepage keyword filter for thebestalbuquerque.com
(function () {
  var input = document.getElementById('kw-search');
  var list = document.getElementById('kw-index');
  var empty = document.getElementById('kw-no-results');
  if (!input || !list) return;
  var items = list.querySelectorAll('li');
  input.addEventListener('input', function () {
    var q = input.value.trim().toLowerCase();
    var visible = 0;
    items.forEach(function (li) {
      var match = !q || li.textContent.toLowerCase().indexOf(q) !== -1;
      li.style.display = match ? '' : 'none';
      if (match) visible++;
    });
    if (empty) empty.style.display = visible ? 'none' : '';
  });
})();
