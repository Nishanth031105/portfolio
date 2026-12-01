document.addEventListener("DOMContentLoaded", () => {
  const scroller = document.querySelector(".snap");

  // Number visible sections in order (01, 02, ...) so hidden ones leave no gaps
  document.querySelectorAll(".section-num").forEach((el, i) => {
    el.textContent = String(i + 1).padStart(2, "0");
  });

  // Scroll-reveal
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { root: scroller, threshold: 0.15 }
  );
  document.querySelectorAll(".reveal").forEach((el, i) => {
    el.style.transitionDelay = `${(i % 4) * 80}ms`;
    revealObserver.observe(el);
  });

  // Highlight active nav link
  const links = [...document.querySelectorAll(".nav a")];
  const navObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          links.forEach((a) =>
            a.classList.toggle("active", a.getAttribute("href") === `#${entry.target.id}`)
          );
        }
      });
    },
    { root: scroller, threshold: 0.5 }
  );
  document.querySelectorAll(".section[id]").forEach((s) => navObserver.observe(s));

  // Mobile menu
  const menuBtn = document.querySelector(".menu-btn");
  const nav = document.querySelector(".nav");
  const toggleMenu = (open) => {
    nav.classList.toggle("open", open);
    menuBtn.classList.toggle("open", open);
    menuBtn.setAttribute("aria-expanded", open);
  };
  menuBtn.addEventListener("click", () => toggleMenu(!nav.classList.contains("open")));
  links.forEach((a) => a.addEventListener("click", () => toggleMenu(false)));

  // Certificate lightbox
  const lightbox = document.querySelector(".lightbox");
  const lbImg = lightbox.querySelector("img");
  const lbCap = lightbox.querySelector(".lightbox-caption");
  document.querySelectorAll(".cert-open").forEach((btn) =>
    btn.addEventListener("click", () => {
      lbImg.src = btn.dataset.src;
      lbImg.alt = btn.dataset.caption;
      lbCap.textContent = btn.dataset.caption;
      lightbox.hidden = false;
    })
  );
  const closeLightbox = () => (lightbox.hidden = true);
  lightbox.querySelector(".lightbox-close").addEventListener("click", closeLightbox);
  lightbox.addEventListener("click", (e) => e.target === lightbox && closeLightbox());
  document.addEventListener("keydown", (e) => e.key === "Escape" && closeLightbox());
});
