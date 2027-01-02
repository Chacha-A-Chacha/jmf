// SPDX-FileCopyrightText: 2025-2026 Chacha Chacha, Chacha Technologies <https://chacha.ke>
// SPDX-License-Identifier: MIT
// Designed and developed by Chacha Technologies - https://chacha.ke
//
// All site interactions in one small file, no libraries:
// header, mobile menu, scroll reveals, parallax, drone zoom, carousels,
// portfolio filter, lightbox and the homepage showreel.
(function () {
  "use strict";

  var doc = document.documentElement;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var conn = navigator.connection || {};
  var saveData = !!conn.saveData || /(^|-)2g$/.test(conn.effectiveType || "");
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  if (!reduceMotion) doc.classList.add("fx");

  // ---- Header: solid once you scroll, mobile menu toggle ----
  var header = $(".site-header");
  var menuBtn = $("[data-menu-toggle]");
  var menu = $("#mobile-menu");
  function onScrollHeader() {
    if (header) header.classList.toggle("is-solid", window.scrollY > 40 || !header.hasAttribute("data-transparent"));
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener("click", function () {
      var open = menuBtn.getAttribute("aria-expanded") !== "true";
      menuBtn.setAttribute("aria-expanded", String(open));
      menu.hidden = !open;
      header.classList.toggle("is-open", open);
      document.body.style.overflow = open ? "hidden" : "";
    });
  }

  // ---- Reveal on scroll ----
  var revealEls = $$("[data-reveal]");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("is-in"); });
  }

  // ---- Parallax and zoom-on-scroll (one rAF loop, visible elements only) ----
  var motionOn = !reduceMotion && !saveData;
  var parallaxEls = motionOn ? $$("[data-parallax]") : [];
  var zoomEls = motionOn ? $$("[data-zoom]") : [];
  var ticking = false;
  function progress(el) {
    var r = el.getBoundingClientRect();
    var vh = window.innerHeight;
    if (r.bottom < 0 || r.top > vh) return null;
    return (vh - r.top) / (vh + r.height); // 0 entering -> 1 leaving
  }
  function update() {
    ticking = false;
    onScrollHeader();
    parallaxEls.forEach(function (el) {
      var p = progress(el.parentElement || el);
      if (p === null) return;
      var speed = parseFloat(el.getAttribute("data-parallax")) || 0.15;
      el.style.transform = "translate3d(0," + ((p - 0.5) * speed * -100).toFixed(2) + "%,0)";
    });
    zoomEls.forEach(function (el) {
      var p = progress(el.parentElement || el);
      if (p === null) return;
      var max = parseFloat(el.getAttribute("data-zoom")) || 0.18;
      el.style.transform = "scale(" + (1 + p * max).toFixed(4) + ")";
    });
  }
  function requestUpdate() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", requestUpdate, { passive: true });
  window.addEventListener("resize", requestUpdate);
  update();

  // ---- Carousels: prev/next buttons and gentle autoplay ----
  $$("[data-carousel]").forEach(function (wrap) {
    var track = $(".carousel", wrap);
    if (!track) return;
    var step = function (dir) {
      var item = track.firstElementChild;
      var w = item ? item.getBoundingClientRect().width + 16 : track.clientWidth;
      var atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 8;
      if (dir > 0 && atEnd) track.scrollTo({ left: 0, behavior: "smooth" });
      else if (dir < 0 && track.scrollLeft <= 8) track.scrollTo({ left: track.scrollWidth, behavior: "smooth" });
      else track.scrollBy({ left: dir * w, behavior: "smooth" });
    };
    $$("[data-prev]", wrap).forEach(function (b) { b.addEventListener("click", function () { step(-1); }); });
    $$("[data-next]", wrap).forEach(function (b) { b.addEventListener("click", function () { step(1); }); });
    // Testimonials: cards partly out of view are faded and slightly blurred
    if (track.hasAttribute("data-fade")) {
      var fade = function () {
        var view = track.clientWidth;
        Array.prototype.forEach.call(track.children, function (card) {
          var x = card.offsetLeft - track.offsetLeft - track.scrollLeft, w = card.offsetWidth;
          var seen = Math.max(0, Math.min(1, (Math.min(x + w, view) - Math.max(x, 0)) / w));
          // Style the inside only: scaling the slide itself would move its snap point
          var inner = card.firstElementChild;
          inner.style.opacity = 0.5 + 0.5 * seen;
          inner.style.filter = seen > 0.98 ? "none" : "blur(" + (2 - 2 * seen) + "px)";
          inner.style.transform = "scale(" + (0.95 + 0.05 * seen) + ")";
        });
      };
      track.addEventListener("scroll", fade, { passive: true });
      window.addEventListener("resize", fade);
      fade();
    }
    var delay = parseInt(wrap.getAttribute("data-autoplay"), 10);
    if (delay && !reduceMotion) {
      var timer = null, paused = false;
      var start = function () { stop(); timer = setInterval(function () { if (!paused && !document.hidden) step(1); }, delay); };
      var stop = function () { if (timer) clearInterval(timer); };
      ["pointerenter", "focusin", "touchstart"].forEach(function (ev) { wrap.addEventListener(ev, function () { paused = true; }, { passive: true }); });
      ["pointerleave", "focusout"].forEach(function (ev) { wrap.addEventListener(ev, function () { paused = false; }); });
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (es) { es[0].isIntersecting ? start() : stop(); }).observe(wrap);
      } else start();
    }
  });

  // ---- Testimonials: typed out slowly while the card is in view ----
  // The untyped part stays in place but invisible, so the card never changes size.
  // Screen readers get the full text at once; clicking a card shows it all.
  if ("IntersectionObserver" in window && !reduceMotion) {
    $$("[data-typewriter]").forEach(function (p) {
      var text = p.textContent, pos = 0, timer = null, typing = false;
      var full = document.createElement("span"), typed = document.createElement("span"), rest = document.createElement("span");
      full.className = "sr-only";
      full.textContent = text;
      typed.className = "tw-typed";
      rest.className = "tw-rest";
      rest.textContent = text;
      typed.setAttribute("aria-hidden", "true");
      rest.setAttribute("aria-hidden", "true");
      p.textContent = "";
      p.appendChild(full); p.appendChild(typed); p.appendChild(rest);
      var card = p.closest("blockquote") || p;
      var finish = function () {
        clearTimeout(timer);
        seen.disconnect();
        card.removeEventListener("click", finish);
        p.textContent = text;
      };
      var type = function () {
        pos += 1;
        if (pos >= text.length) return finish();
        typed.textContent = text.slice(0, pos);
        rest.textContent = text.slice(pos);
        var c = text.charAt(pos - 1);
        timer = setTimeout(type, /[.!?]/.test(c) ? 420 : /[,;\u2014]/.test(c) ? 200 : 45);
      };
      var seen = new IntersectionObserver(function (es) {
        // Mostly in view sideways, and filling a fair part of the card or screen
        // (on phones a card can be taller than the screen)
        var e = es[es.length - 1], r = e.intersectionRect, c = e.boundingClientRect;
        var on = r.width >= c.width * 0.5 && r.height >= Math.min(c.height * 0.5, window.innerHeight * 0.3);
        if (on === typing) return;
        typing = on;
        clearTimeout(timer);
        typed.classList.toggle("is-typing", on);
        if (on) timer = setTimeout(type, 300);
      }, { threshold: [0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1] });
      seen.observe(card);
      card.addEventListener("click", finish);
    });
  }

  // ---- Portfolio filter ----
  $$("[data-filter-group]").forEach(function (group) {
    var target = $(group.getAttribute("data-filter-group"));
    if (!target) return;
    var buttons = $$("[data-filter]", group);
    function apply(cat) {
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-filter") === cat)); });
      $$("[data-cat]", target).forEach(function (item) {
        item.classList.toggle("is-hidden", cat !== "all" && item.getAttribute("data-cat").split(" ").indexOf(cat) < 0);
      });
      if (history.replaceState) history.replaceState(null, "", cat === "all" ? location.pathname : "#" + cat);
    }
    buttons.forEach(function (b) { b.addEventListener("click", function () { apply(b.getAttribute("data-filter")); }); });
    var fromHash = location.hash.slice(1);
    if (fromHash && buttons.some(function (b) { return b.getAttribute("data-filter") === fromHash; })) apply(fromHash);
  });

  // ---- Lightbox: any [data-lightbox] link; same group = prev/next ----
  var lb = null, lbItems = [], lbIndex = 0, lastFocus = null;
  function buildLightbox() {
    lb = document.createElement("div");
    lb.className = "lightbox";
    lb.setAttribute("role", "dialog");
    lb.setAttribute("aria-modal", "true");
    lb.setAttribute("aria-label", "Media viewer");
    lb.hidden = true;
    var icon = function (d) { return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="' + d + '"/></svg>'; };
    lb.innerHTML =
      '<figure class="lb-stage" style="margin:0"></figure><figcaption></figcaption>' +
      '<button type="button" class="lb-prev" aria-label="Previous">' + icon("M15 18l-6-6 6-6") + "</button>" +
      '<button type="button" class="lb-next" aria-label="Next">' + icon("M9 6l6 6-6 6") + "</button>" +
      '<button type="button" class="lb-close" aria-label="Close">' + icon("M6 6l12 12M18 6L6 18") + "</button>";
    document.body.appendChild(lb);
    $(".lb-close", lb).addEventListener("click", closeLightbox);
    $(".lb-prev", lb).addEventListener("click", function () { show(lbIndex - 1); });
    $(".lb-next", lb).addEventListener("click", function () { show(lbIndex + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLightbox(); });
    var x0 = null;
    lb.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) show(lbIndex + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }
  function show(i) {
    lbIndex = (i + lbItems.length) % lbItems.length;
    var a = lbItems[lbIndex];
    var stage = $(".lb-stage", lb);
    var video = a.getAttribute("data-video");
    var yt = a.getAttribute("data-youtube");
    stage.innerHTML = "";
    if (yt) {
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(yt) + "?autoplay=1&rel=0&playsinline=1";
      f.title = a.getAttribute("data-caption") || "Video";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      stage.appendChild(f);
    } else if (video) {
      var v = document.createElement("video");
      v.src = video; v.controls = true; v.autoplay = true; v.playsInline = true;
      stage.appendChild(v);
    } else {
      var img = document.createElement("img");
      img.src = a.getAttribute("href");
      img.alt = a.getAttribute("data-caption") || "";
      stage.appendChild(img);
    }
    $("figcaption", lb).textContent = a.getAttribute("data-caption") || "";
    var multi = lbItems.length > 1;
    $(".lb-prev", lb).hidden = !multi;
    $(".lb-next", lb).hidden = !multi;
  }
  function openLightbox(a) {
    if (!lb) buildLightbox();
    var group = a.getAttribute("data-lightbox");
    lbItems = $$('[data-lightbox="' + group + '"]').filter(function (el) { return el.offsetParent !== null; });
    if (!lbItems.length) lbItems = [a];
    lastFocus = document.activeElement;
    lb.hidden = false;
    document.body.style.overflow = "hidden";
    show(lbItems.indexOf(a));
    $(".lb-close", lb).focus();
  }
  function closeLightbox() {
    if (!lb) return;
    lb.hidden = true;
    $(".lb-stage", lb).innerHTML = "";
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-lightbox]");
    if (!a) return;
    e.preventDefault();
    openLightbox(a);
  });
  document.addEventListener("keydown", function (e) {
    if (!lb || lb.hidden) {
      if (e.key === "Escape" && menu && !menu.hidden) menuBtn.click();
      return;
    }
    if (e.key === "Escape") closeLightbox();
    if (e.key === "ArrowLeft") show(lbIndex - 1);
    if (e.key === "ArrowRight") show(lbIndex + 1);
  });

  // ---- Hero slideshow (used until a showreel video is set) ----
  // Each photo has its own headline (.hero-title); both change together.
  var slides = $$("[data-slides] .hero-slide");
  var titles = $$(".hero-title");
  if (slides.length > 1 && !reduceMotion) {
    var current = 0;
    setInterval(function () {
      if (document.hidden) return;
      slides[current].classList.toggle("is-active", false);
      if (titles[current]) titles[current].classList.toggle("is-active", false);
      current = (current + 1) % slides.length;
      slides[current].loading = "eager";
      slides[current].classList.toggle("is-active", true);
      if (titles[current]) titles[current].classList.toggle("is-active", true);
    }, 6000);
  }

  // ---- Showreel: stream the video only on wider screens without data saver ----
  var reel = $("[data-showreel]");
  if (reel) {
    var wide = window.matchMedia("(min-width: 768px)").matches;
    if (wide && !saveData && !reduceMotion) {
      var src = reel.getAttribute("data-src");
      reel.innerHTML = '<source src="' + src + '" type="video/mp4">';
      reel.load();
      var p = reel.play();
      if (p && p.catch) p.catch(function () {});
    }
  }
})();
