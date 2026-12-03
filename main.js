/* Oversight Management – landing page
   Indsæt de endelige links her. Tomme felter fører til kontaktsektionen. */
const LINKS = {
  booking: "",  // fx Calendly- eller kontaktformular-URL
  produkt: ""   // URL til OverSight-produktsiden
};

document.documentElement.classList.add("js");

// Links fra konfigurationen
document.querySelectorAll("[data-link]").forEach((el) => {
  const url = LINKS[el.dataset.link];
  if (url) {
    el.href = url;
    if (/^https?:/.test(url)) { el.target = "_blank"; el.rel = "noopener"; }
  }
});

// Årstal i sidefoden
const year = document.querySelector("[data-year]");
if (year) year.textContent = new Date().getFullYear();

// Header-baggrund ved scroll
const header = document.querySelector("[data-header]");
const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 20);
onScroll();
window.addEventListener("scroll", onScroll, { passive: true });

// Mobilmenu
const toggle = document.querySelector("[data-nav-toggle]");
const nav = document.querySelector("[data-nav]");
const setMenu = (open) => {
  toggle.setAttribute("aria-expanded", String(open));
  toggle.querySelector(".sr-only").textContent = open ? "Luk menu" : "Åbn menu";
  nav.classList.toggle("is-open", open);
};
toggle.addEventListener("click", () => setMenu(toggle.getAttribute("aria-expanded") !== "true"));
nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// Fade-in af indhold: afspilles hver gang et element kommer i syne, i begge scrollretninger.
// Hysterese: et element vises, når 15 % er synligt, og nulstilles først, når det er HELT ude af syne,
// så små scrollbevægelser aldrig genstarter en overgang. Nulstillingen sker uden animation (se styles.css).
// Retning: et element, der forlod skærmen opad, glider ind ovenfra, når man scroller tilbage op.
const revealEls = document.querySelectorAll(".reveal");
if (reduceMotion) {
  revealEls.forEach((el) => el.classList.add("is-visible"));
} else {
  const revealIO = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      const el = entry.target;
      const enoughVisible = entry.intersectionRatio >= 0.15 ||
        entry.intersectionRect.height >= window.innerHeight * 0.25; // høje tekstblokke
      if (entry.isIntersecting && enoughVisible) {
        el.classList.add("is-visible");
      } else if (!entry.isIntersecting) {
        el.classList.remove("is-visible");
        el.classList.toggle("from-above", entry.boundingClientRect.bottom <= 0);
      }
    });
  }, { threshold: [0, 0.15] });
  revealEls.forEach((el) => revealIO.observe(el));
}

// Markér aktiv sektion i menuen
const navLinks = [...document.querySelectorAll(".main-nav ul a")];
const sections = navLinks.map((a) => document.querySelector(a.getAttribute("href"))).filter(Boolean);
const navIO = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      navLinks.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === "#" + entry.target.id));
    }
  });
}, { rootMargin: "-45% 0px -50% 0px" });
sections.forEach((s) => navIO.observe(s));

// Fast "Book en samtale"-knap på mobil: vises efter hero, skjules ved kontaktsektionen
const mobileCta = document.querySelector("[data-mobile-cta]");
const hero = document.querySelector("[data-hero]");
const contact = document.querySelector("[data-contact]");
if (mobileCta && hero && contact) {
  const state = { heroVisible: true, contactVisible: false };
  const update = () => {
    const show = !state.heroVisible && !state.contactVisible;
    mobileCta.classList.toggle("is-shown", show);
    mobileCta.setAttribute("aria-hidden", String(!show));
    mobileCta.querySelector("a").tabIndex = show ? 0 : -1;
  };
  const ctaIO = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.target === hero) state.heroVisible = entry.isIntersecting;
      if (entry.target === contact) state.contactVisible = entry.isIntersecting;
    });
    update();
  });
  ctaIO.observe(hero);
  ctaIO.observe(contact);
}

// Gentagne animationer: forklarende figurer ([data-replay]) afspilles igen ved hvert besøg.
// Hysterese: figuren starter, når mindst 30 % er synlig, og nulstilles først, når den er HELT ude af syne.
// Små scrollbevægelser genstarter derfor aldrig en animation midt i afspilningen.
const replayEls = document.querySelectorAll("[data-replay]");
if (reduceMotion) {
  replayEls.forEach((el) => el.classList.add("is-playing")); // CSS viser slutbilledet uden bevægelse
} else {
  const replayIO = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      const el = entry.target;
      const enoughVisible = entry.intersectionRatio >= 0.3 ||
        entry.intersectionRect.height >= window.innerHeight * 0.5; // høje figurer på små skærme
      if (entry.isIntersecting && enoughVisible) {
        el.classList.add("is-playing");
      } else if (!entry.isIntersecting) {
        el.classList.remove("is-playing");
      }
    });
  }, { threshold: [0, 0.3, 0.5] });
  replayEls.forEach((el) => replayIO.observe(el));
}

// Pause hero-illustrationens løbende animationer, når hero er ude af syne
if (hero) {
  const heroIO = new IntersectionObserver(([entry]) => {
    hero.classList.toggle("is-offscreen", !entry.isIntersecting);
  });
  heroIO.observe(hero);
}
