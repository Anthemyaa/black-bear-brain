document.addEventListener("DOMContentLoaded", () => {
  const menuButton = document.querySelector(".mobile-menu");

  if (menuButton) {
    menuButton.addEventListener("click", () => {
      const isOpen = document.body.classList.toggle("menu-open");
      menuButton.setAttribute("aria-expanded", String(isOpen));
    });

    document.addEventListener("click", (event) => {
      if (
        document.body.classList.contains("menu-open") &&
        !event.target.closest(".sidebar") &&
        !event.target.closest(".mobile-menu")
      ) {
        document.body.classList.remove("menu-open");
        menuButton.setAttribute("aria-expanded", "false");
      }
    });
  }

  const overviewLink = document.querySelector(".nav-overview");
  const knowledgeLink = document.querySelector(".nav-knowledge");

  const updateHashNavigation = () => {
    if (!overviewLink || !knowledgeLink || window.location.pathname !== "/") return;
    const showingOverview = window.location.hash === "#overview";
    overviewLink.classList.toggle("active", showingOverview);
    knowledgeLink.classList.toggle("active", !showingOverview);
  };

  updateHashNavigation();
  window.addEventListener("hashchange", updateHashNavigation);

  const search = document.querySelector("#article-search");
  const filter = document.querySelector("#article-filter");
  const rows = [...document.querySelectorAll("[data-article-row]")];
  const count = document.querySelector("#visible-article-count");
  const empty = document.querySelector("#filter-empty");

  if (!search || !filter || rows.length === 0) return;

  const normalize = (value) =>
    value
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLocaleLowerCase("pt-BR")
      .trim();

  const applyFilters = () => {
    const query = normalize(search.value);
    const status = filter.value;
    let visible = 0;

    rows.forEach((row) => {
      const matchesSearch = normalize(row.dataset.search || "").includes(query);
      const matchesStatus = status === "all" || row.dataset.status === status;
      const show = matchesSearch && matchesStatus;
      row.hidden = !show;
      if (show) visible += 1;
    });

    if (count) count.textContent = String(visible);
    if (empty) empty.hidden = visible !== 0;
  };

  search.addEventListener("input", applyFilters);
  filter.addEventListener("change", applyFilters);
});
