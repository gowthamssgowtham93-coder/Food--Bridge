(function () {
  "use strict";

  function initializeNavigation() {
    const header = document.querySelector(".navbar");
    const wrapper = header && header.querySelector(".nav-wrapper");
    const nav = wrapper && wrapper.querySelector("nav");

    if (!header || !wrapper || !nav) return;

    const toggle = document.createElement("button");
    toggle.className = "menu-toggle";
    toggle.type = "button";
    toggle.setAttribute("aria-label", "Open navigation menu");
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-controls", "primary-navigation");
    toggle.innerHTML = "<span></span>";
    nav.id = "primary-navigation";
    wrapper.insertBefore(toggle, nav);

    function setMenuOpen(isOpen) {
      header.classList.toggle("menu-open", isOpen);
      toggle.setAttribute("aria-expanded", String(isOpen));
      toggle.setAttribute("aria-label", isOpen ? "Close navigation menu" : "Open navigation menu");
    }

    toggle.addEventListener("click", function () {
      setMenuOpen(toggle.getAttribute("aria-expanded") !== "true");
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenuOpen(false);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") setMenuOpen(false);
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 760) setMenuOpen(false);
    });
  }

  function initializeActiveNavigation() {
    const links = Array.from(document.querySelectorAll('.nav-link[href^="#"]'));
    const sections = links
      .map(function (link) {
        return document.querySelector(link.getAttribute("href"));
      })
      .filter(Boolean);

    if (!("IntersectionObserver" in window) || !sections.length) return;

    const linkBySection = new Map(
      links.map(function (link) {
        return [link.getAttribute("href").slice(1), link];
      })
    );

    const observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          links.forEach(function (link) {
            const isActive = link === linkBySection.get(entry.target.id);
            link.classList.toggle("active", isActive);
            if (isActive) link.setAttribute("aria-current", "location");
            else link.removeAttribute("aria-current");
          });
        });
      },
      { rootMargin: "-25% 0px -65% 0px", threshold: 0 }
    );

    sections.forEach(function (section) {
      observer.observe(section);
    });
  }

  function initializeRevealEffects() {
    const elements = document.querySelectorAll(
      ".hero-card, .stat-card, .comparison-box, .step-card, .card"
    );

    if (!("IntersectionObserver" in window)) return;

    const observer = new IntersectionObserver(
      function (entries, currentObserver) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-visible");
          currentObserver.unobserve(entry.target);
        });
      },
      { threshold: 0.12 }
    );

    elements.forEach(function (element) {
      element.classList.add("reveal");
      observer.observe(element);
    });
  }

  function initialize() {
    initializeNavigation();
    initializeActiveNavigation();
    initializeRevealEffects();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, { once: true });
  } else {
    initialize();
  }
})();
