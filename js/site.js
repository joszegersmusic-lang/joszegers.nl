(function () {
  var root = document.documentElement;
  var lang = root.lang || "nl";
  var labels = {
    nl: { dark: "Donkere weergave", light: "Lichte weergave", open: "Menu", close: "Sluiten" },
    en: { dark: "Dark mode", light: "Light mode", open: "Menu", close: "Close" },
    de: { dark: "Dunkle Ansicht", light: "Helle Ansicht", open: "Menü", close: "Schließen" }
  }[lang] || {};

  /* Weergave: volgt het systeem, tenzij de bezoeker zelf kiest */
  var themeButton = document.querySelector(".theme");
  var media = window.matchMedia("(prefers-color-scheme: dark)");

  function currentTheme() {
    return root.dataset.theme || (media.matches ? "dark" : "light");
  }
  function syncThemeButton() {
    if (!themeButton) return;
    var dark = currentTheme() === "dark";
    var d = themeButton.dataset;
    themeButton.setAttribute("aria-pressed", dark ? "true" : "false");
    themeButton.setAttribute("aria-label", dark ? (d.off || labels.light) : (d.on || labels.dark));
    var label = themeButton.querySelector(".theme__label");
    if (label) label.textContent = dark ? (d.day || "") : (d.night || "");
    /* De balk van de browser krijgt dezelfde kleur als de pagina */
    var paper = getComputedStyle(root).getPropertyValue("--paper").trim();
    document.querySelectorAll('meta[name="theme-color"]').forEach(function (m) { m.content = paper; });
  }
  if (themeButton) {
    themeButton.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) {}
      syncThemeButton();
    });
    if (media.addEventListener) media.addEventListener("change", syncThemeButton);
    syncThemeButton();
  }

  /* Menu op kleine schermen */
  var menuButton = document.querySelector(".menu-button");
  var menu = document.getElementById("menu");
  function setMenu(open) {
    menu.classList.toggle("is-open", open);
    menuButton.setAttribute("aria-expanded", open ? "true" : "false");
    menuButton.textContent = open ? labels.close : labels.open;
    if (open) window.scrollTo(0, 0);
    root.classList.toggle("menu-open", open);
  }
  if (menuButton && menu) {
    menuButton.addEventListener("click", function () {
      setMenu(!menu.classList.contains("is-open"));
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("is-open")) {
        setMenu(false);
        menuButton.focus();
      }
    });
  }

  /* Lijn onder de kopbalk zodra er gescrold is */
  var bar = document.querySelector(".bar");
  function onScroll() { bar.classList.toggle("is-scrolled", window.scrollY > 8); }
  if (bar) { window.addEventListener("scroll", onScroll, { passive: true }); onScroll(); }

  /* Markeer in het menu en de letterbalk welk onderdeel in beeld is */
  var strip = document.querySelector(".strip");
  var navLinks = document.querySelectorAll('.menu a[href^="#"], .strip a[href^="#"]');
  function mark(id) {
    navLinks.forEach(function (a) {
      if (a.getAttribute("href") === "#" + id) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
  }
  var parts = document.querySelectorAll(".part[id]");
  var bigName = document.querySelector(".opening__name");
  var waiting = false;
  function follow() {
    waiting = false;
    var line = window.innerHeight * 0.4;
    var current = "";
    parts.forEach(function (s) { if (s.getBoundingClientRect().top <= line) current = s.id; });
    /* Helemaal onderaan geldt altijd het laatste onderdeel, ook op een hoog scherm */
    if (parts.length && window.innerHeight + window.scrollY >= root.scrollHeight - 4) current = parts[parts.length - 1].id;
    mark(current);
    /* De letterbalk verschijnt zodra de naam uit beeld is */
    if (strip && bigName) strip.classList.toggle("is-on", bigName.getBoundingClientRect().bottom < 0);
  }
  function askFollow() {
    if (!waiting) { waiting = true; window.requestAnimationFrame(follow); }
  }
  window.addEventListener("scroll", askFollow, { passive: true });
  window.addEventListener("resize", askFollow);
  follow();

  /* Anonieme bezoekerstelling (GoatCounter, zonder cookies), alleen op de echte site.
     Eigen padnamen, want de tellingen staan in hetzelfde account als musicalise.nl. */
  if (/(^|\.)joszegers\.nl$/.test(location.hostname)) {
    window.goatcounter = { path: "/joszegers.nl/" + lang };
    var counter = document.createElement("script");
    counter.async = true;
    counter.src = "/js/count.js";
    counter.dataset.goatcounter = "https://musicalise.goatcounter.com/count";
    document.body.appendChild(counter);
  }

  var year = document.querySelector("[data-year]");
  if (year) year.textContent = new Date().getFullYear();
})();
