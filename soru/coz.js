// Şıkka dokununca doğru/yanlış, yanlışın nedeni ve çözüm. Betik çalışmazsa sayfa olduğu gibi kalır (çözüm düğmesi çalışır).
(function () {
  var liste = document.querySelector('ol.sik'), coz = document.querySelector('details');
  var m = coz && /Doğru cevap:\s*([A-E])/.exec(coz.textContent);
  if (!liste || !m) return;
  var st = document.createElement('style');
  st.textContent = 'ol.sik li[role=button]{cursor:pointer}ol.sik li[role=button]:focus-visible{outline:3px solid #4f6af5}' +
    'ol.sik li.dogru{border:2px solid #14804a;background:#e9f8ef}ol.sik li.yanlis{border:2px solid #b3261e;background:#fdeceb}' +
    '#sonuc{background:#fff;border-radius:14px;padding:12px 18px;margin:14px 0;font-weight:600}#sonuc:empty{display:none}';
  document.head.appendChild(st);
  var sonuc = document.createElement('p');
  sonuc.id = 'sonuc';
  sonuc.setAttribute('role', 'status');
  liste.after(sonuc);
  var siklar = [].slice.call(liste.children), bitti = false;
  function harf(li) { return li.querySelector('b').textContent.trim().charAt(0); }
  function neden(h) {
    var hepsi = [].slice.call(coz.querySelectorAll('ul li'));
    for (var i = 0; i < hepsi.length; i++) {
      var b = hepsi[i].querySelector('b');
      if (b && b.textContent.trim() === h) return hepsi[i].textContent.replace(/^\s*[A-E]\s*:\s*/, '');
    }
    return '';
  }
  function sec(li) {
    if (bitti) return;
    bitti = true;
    var h = harf(li), dogru = h === m[1];
    siklar.forEach(function (x) {
      x.removeAttribute('role');
      x.removeAttribute('tabindex');
      if (harf(x) === m[1]) x.className = 'dogru';
    });
    if (!dogru) li.className = 'yanlis';
    sonuc.textContent = dogru ? '✓ Doğru! Çözüm aşağıda.' : '✗ Doğru cevap ' + m[1] + '.' + (neden(h) ? ' ' + h + ' neden yanlış: ' + neden(h) : '');
    coz.open = true;
  }
  siklar.forEach(function (li) {
    li.setAttribute('role', 'button');
    li.tabIndex = 0;
    li.addEventListener('click', function () { sec(li); });
    li.addEventListener('keydown', function (o) {
      if (o.key === 'Enter' || o.key === ' ') { o.preventDefault(); sec(li); }
    });
  });
})();
