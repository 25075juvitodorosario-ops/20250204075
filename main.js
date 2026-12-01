// Barra skills sei enche bainhira visitante hakat ba seksaun Skills.
(function () {
  var fills = document.querySelectorAll(".skill-fill");
  function fill(el) { el.style.width = el.dataset.level + "%"; }

  if (!("IntersectionObserver" in window)) { fills.forEach(fill); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { fill(en.target); io.unobserve(en.target); }
    });
  }, { threshold: 0.4 });
  fills.forEach(function (f) { io.observe(f); });

  // Taka menu mobile bainhira klik link.
  var nav = document.getElementById("sidenav");
  document.querySelectorAll("#sidenav .nav-link").forEach(function (a) {
    a.addEventListener("click", function () {
      if (nav.classList.contains("show") && window.bootstrap) {
        bootstrap.Collapse.getOrCreateInstance(nav).hide();
      }
    });
  });
})();
