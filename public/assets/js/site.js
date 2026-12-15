// teodorneagu.ro — meniul pe telefon și formularele încă nelegate
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    var label = toggle.querySelector('.menu-toggle-label');
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('is-open', !open);
      if (label) label.textContent = open ? 'Meniu' : 'Închide';
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a') && toggle.getAttribute('aria-expanded') === 'true') toggle.click();
    });
  }

  // Până alegem serviciul de e-mail, formularele nu trimit nimic: arată doar un mesaj.
  document.querySelectorAll('form[data-pending]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = form.querySelector('.form-status');
      if (status) status.hidden = false;
    });
  });
})();
