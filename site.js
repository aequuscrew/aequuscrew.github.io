// Header logo: every 6 s the syllables fade out, shift one place and fade back in.
(function () {
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var logos = document.querySelectorAll('.alogo.sm');
  setInterval(function () {
    logos.forEach(function (lg) {
      lg.classList.add('fade');
      setTimeout(function () {
        lg.querySelectorAll('.lr>span').forEach(function (s) {
          var p = s.textContent.split(' '); p.push(p.shift()); s.textContent = p.join(' ');
        });
        lg.classList.remove('fade');
      }, 600);
    });
  }, 6000);
})();
