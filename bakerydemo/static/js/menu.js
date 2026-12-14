/*
 * 모바일 메뉴(☰)와 드롭다운 메뉴 — jQuery · bootstrap.js 없이 동작한다.
 * 마크업은 Bootstrap 3 그대로다: data-toggle="collapse" data-target="#id" · data-toggle="dropdown".
 */
(function () {
  'use strict';

  function closeDropdowns(except) {
    document.querySelectorAll('.open > [data-toggle="dropdown"]').forEach(function (el) {
      if (except && el.parentNode === except) { return; }
      el.parentNode.classList.remove('open');
      el.setAttribute('aria-expanded', 'false');
    });
  }

  document.addEventListener('click', function (event) {
    var collapse = event.target.closest('[data-toggle="collapse"]');
    if (collapse) {
      var target = document.querySelector(collapse.getAttribute('data-target'));
      if (target) {
        var isOpen = target.classList.toggle('in');
        collapse.classList.toggle('collapsed', !isOpen);
        collapse.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
      }
      event.preventDefault();
      return;
    }

    var dropdown = event.target.closest('[data-toggle="dropdown"]');
    if (dropdown) {
      var item = dropdown.parentNode;
      closeDropdowns(item);
      var opened = item.classList.toggle('open');
      dropdown.setAttribute('aria-expanded', opened ? 'true' : 'false');
      event.preventDefault();
      return;
    }

    closeDropdowns();
  });
}());
