// Light/dark switch. The page follows the system theme until the visitor picks one;
// the choice is kept in localStorage (no cookies) and applied before the page paints.
(function () {
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem("theme");
    if (saved === "light" || saved === "dark") root.dataset.theme = saved;
  } catch (e) {}

  document.addEventListener("DOMContentLoaded", function () {
    var button = document.querySelector(".theme-toggle");
    if (!button) return;
    var system = window.matchMedia("(prefers-color-scheme: dark)");

    function current() { return root.dataset.theme || (system.matches ? "dark" : "light"); }
    function label() {
      var text = current() === "dark" ? "Switch to light theme" : "Switch to dark theme";
      button.setAttribute("aria-label", text);
      button.title = text;
    }

    button.hidden = false;
    label();
    system.addEventListener("change", label);
    button.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) {}
      label();
    });
  });
})();

// Language menu on the legal pages: close it once a language is picked or on a click elsewhere.
document.addEventListener("click", function (event) {
  var menus = document.querySelectorAll("details.lang-menu[open]");
  for (var i = 0; i < menus.length; i++) {
    if (!menus[i].contains(event.target) || event.target.closest("a")) menus[i].open = false;
  }
});
