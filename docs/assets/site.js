const filterForm = document.querySelector("#project-filters");
const search = document.querySelector("#project-search");
const filterButtons = Array.from(document.querySelectorAll("[data-filter]"));
const projects = Array.from(document.querySelectorAll("[data-project]"));
const count = document.querySelector("#project-count");
const noResults = document.querySelector("#no-results");
let category = "all";

function renderResults() {
  const terms = search.value.normalize("NFKC").toLowerCase().trim().split(/\s+/).filter(Boolean);
  let visible = 0;

  for (const project of projects) {
    const matchesCategory = category === "all" || category === project.dataset.category;
    const matchesSearch = terms.every((term) => project.dataset.search.includes(term));
    project.hidden = !(matchesCategory && matchesSearch);
    visible += Number(!project.hidden);
  }

  for (const button of filterButtons) {
    button.setAttribute("aria-pressed", String(button.dataset.filter === category));
  }

  count.textContent = `${visible} / ${projects.length} 个项目`;
  noResults.hidden = visible !== 0;
}

function revealLinkedProject() {
  const project = projects.find((item) => `#${item.id}` === location.hash);
  if (!project) return;

  const wasHidden = project.hidden;
  if (wasHidden) {
    category = "all";
    search.value = "";
    renderResults();
  }

  project.open = true;
  if (wasHidden) project.scrollIntoView();
}

filterForm.hidden = false;
filterForm.addEventListener("submit", (event) => event.preventDefault());
filterForm.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-filter]");
  if (!button) return;
  category = button.dataset.filter;
  renderResults();
});
search.addEventListener("input", renderResults);
window.addEventListener("hashchange", revealLinkedProject);
document.addEventListener("click", (event) => {
  const link = event.target.closest("a[href^='#project-']");
  if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  if (link.hash === location.hash) revealLinkedProject();
});
revealLinkedProject();
