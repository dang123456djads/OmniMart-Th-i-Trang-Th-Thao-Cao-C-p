document.querySelectorAll('.cp').forEach(function (b) {
  b.addEventListener('click', function () {
    var t = b.closest('.copy').querySelector('pre').innerText;
    var done = function () { b.textContent = 'Đã chép'; b.classList.add('okd'); setTimeout(function () { b.textContent = 'Sao chép'; b.classList.remove('okd'); }, 1500); };
    if (navigator.clipboard) { navigator.clipboard.writeText(t).then(done, function () { fallback(t); done(); }); } else { fallback(t); done(); }
  });
});
function fallback(t) { var a = document.createElement('textarea'); a.value = t; document.body.appendChild(a); a.select(); try { document.execCommand('copy'); } catch (e) {} a.remove(); }

document.querySelectorAll('.filt button').forEach(function (b) {
  b.addEventListener('click', function () {
    document.querySelectorAll('.filt button').forEach(function (x) { x.classList.remove('on'); });
    b.classList.add('on');
    var f = b.dataset.f;
    document.querySelectorAll('details.step').forEach(function (d) {
      var show = f === 'all' || d.classList.contains(f) || (f === 'wait' && d.classList.contains('later'));
      d.style.display = show ? '' : 'none';
    });
  });
});

var boxes = document.querySelectorAll('.ck input');
function store() { try { return window.localStorage; } catch (e) { return null; } }
function prog() {
  var n = 0; boxes.forEach(function (x) { if (x.checked) n++; });
  var bar = document.getElementById('pbar'), txt = document.getElementById('ptxt');
  if (bar) bar.style.width = (boxes.length ? 100 * n / boxes.length : 0) + '%';
  if (txt) txt.textContent = n + '/' + boxes.length + ' mục';
}
boxes.forEach(function (x) {
  var s = store(); if (s && s.getItem('omni-' + x.dataset.k) === '1') x.checked = true;
  x.addEventListener('change', function () { var s = store(); if (s) s.setItem('omni-' + x.dataset.k, x.checked ? '1' : '0'); prog(); });
});
prog();
