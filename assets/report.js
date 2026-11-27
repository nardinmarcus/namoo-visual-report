(() => {
  "use strict";
  const bar = document.querySelector(".toc");
  const links = bar ? [...bar.querySelectorAll("a[href^='#']")] : [];
  const sections = links.map(link => document.getElementById(link.getAttribute("href").slice(1)));
  if (!links.length || sections.includes(null)) return;
  let active = null;
  const update = () => {
    // The current section is the last one whose top has passed under the contents bar;
    // this also holds right after a contents link jumps to a section.
    const line = bar.getBoundingClientRect().bottom + 40;
    let index = -1;
    sections.forEach((section, position) => { if (section.getBoundingClientRect().top <= line) index = position; });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) index = sections.length - 1;
    const current = index < 0 ? null : links[index];
    if (current === active) return;
    if (active) active.removeAttribute("aria-current");
    active = current;
    if (!current) return;
    current.setAttribute("aria-current", "true");
    bar.scrollTo({ left: current.offsetLeft - bar.clientWidth / 3 });
  };
  // A folded chapter opens when its contents link is used, and everything opens for print.
  links.forEach((link, position) => link.addEventListener("click", () => { if (sections[position].tagName === "DETAILS") sections[position].open = true; }));
  addEventListener("beforeprint", () => document.querySelectorAll("details").forEach(fold => { fold.open = true; }));
  let queued = false;
  const schedule = () => {
    if (queued) return;
    queued = true;
    requestAnimationFrame(() => { queued = false; update(); });
  };
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule);
  update();
})();
