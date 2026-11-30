"""Render the portfolio from projects.json using Python's standard library."""

from html import escape
from pathlib import Path
import json
import re
import unicodedata
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://learningcathd.github.io/"
CATEGORIES = {
    "agents": "智能体",
    "inference": "模型推理",
    "robotics": "机器人",
    "research": "研究与工程",
    "products": "应用工具",
}

DIAGRAMS = {
    "cooragent": ('多智能体工作流', '任务', '规划器', '智能体'),
    "telos": ('前缀复用', '固定', '折叠', '移除'),
    "heat": ('三级规划', '全局路线', '房间调度', '施工动作'),
}


def source_links(project):
    return "".join(
        f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'
        for label, url in project["links"]
    )


def featured_card(project):
    slug = project["id"]
    caption, *steps = DIAGRAMS[slug]
    diagram = "".join(f"<span>{escape(step)}</span>" for step in steps)
    return f'''
        <article class="feature feature-{slug}">
          <div class="feature-graphic" aria-hidden="true">
            <span class="graphic-caption">{caption}</span>
            <div class="graphic-flow">{diagram}</div>
          </div>
          <div class="feature-content">
            <p class="eyebrow">{CATEGORIES[project["category"]]} <span class="separator">/</span> {escape(project["role"])}</p>
            <h3>{escape(project["name"])}</h3>
            <p>{escape(project["headline"])}</p>
            <a class="feature-link" href="./p/{slug}/" aria-label="查看 {escape(project["name"])} 详情">查看详情</a>
          </div>
        </article>'''


def project_row(project):
    slug = project["id"]
    name = escape(project["name"])
    category = project["category"]
    keywords = " ".join(
        [project["name"], project["headline"], project["role"], CATEGORIES[category]]
        + project["tags"] + project["highlights"]
    )
    keywords = escape(unicodedata.normalize("NFKC", keywords).lower(), quote=True)
    return f'''
        <details class="project" id="project-{slug}" data-project data-category="{category}" data-search="{keywords}">
          <summary>
            <span class="project-main">
              <span class="project-name" role="heading" aria-level="3">{name}</span>
              <span class="project-headline">{escape(project["headline"])}</span>
            </span>
            <span class="project-category {category}">{CATEGORIES[category]}</span>
            <span class="project-expand" aria-hidden="true"></span>
          </summary>
          <div class="project-body">
{project_body(project, f'<a href="./p/{slug}/">项目页</a>')}
          </div>
        </details>'''


def project_body(project, project_link=""):
    highlights = "".join(f"<li>{escape(item)}</li>" for item in project["highlights"])
    tags = "".join(f"<li>{escape(tag)}</li>" for tag in project["tags"])
    return f"""            <p class="project-role">{escape(project["role"])}</p>
            <ul class="project-highlights">{highlights}</ul>
            <ul class="project-tags" aria-label="相关技术">{tags}</ul>
            <div class="source-links" aria-label="公开资料">{source_links(project)}{project_link}</div>"""


def project_page(project, template):
    slug = project["id"]
    return (
        template.replace("<!-- URL -->", f"{SITE_URL}p/{slug}/")
        .replace("<!-- NAME -->", escape(project["name"]))
        .replace("<!-- CATEGORY -->", CATEGORIES[project["category"]])
        .replace("<!-- HEADLINE -->", escape(project["headline"]))
        .replace("<!-- DETAIL -->", project_body(project))
    )


def validate(projects):
    ids = set()
    for project in projects:
        slug = project["id"]
        if slug in ids or not re.fullmatch(r"[a-z0-9-]+", slug):
            raise ValueError(f"Invalid or duplicate project ID: {slug}")
        ids.add(slug)
        if project["category"] not in CATEGORIES:
            raise ValueError(f"Unknown category for {slug}")
        if not project["links"] or not project["highlights"]:
            raise ValueError(f"Project {slug} is missing highlights or sources")
        for _, url in project["links"]:
            parsed = urlparse(url)
            if parsed.scheme != "https" or not parsed.hostname:
                raise ValueError(f"Expected a public HTTPS URL for {slug}")


def main():
    projects = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    validate(projects)
    template = (ROOT / "index.template.html").read_text(encoding="utf-8")
    filters = "".join(
        f'<button type="button" data-filter="{category}" aria-pressed="false">{label}</button>'
        for category, label in CATEGORIES.items()
    )
    page = (
        template.replace("<!-- FEATURED -->", "".join(featured_card(p) for p in projects if p.get("featured")))
        .replace("<!-- FILTERS -->", filters)
        .replace("<!-- COUNT -->", str(len(projects)))
        .replace("<!-- PROJECTS -->", "".join(project_row(p) for p in projects))
    )
    (ROOT / "docs" / "index.html").write_text(page, encoding="utf-8")
    detail_template = (ROOT / "project.template.html").read_text(encoding="utf-8")
    urls = [SITE_URL]
    for project in projects:
        directory = ROOT / "docs" / "p" / project["id"]
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_text(project_page(project, detail_template), encoding="utf-8")
        urls.append(f'{SITE_URL}p/{project["id"]}/')
    sitemap = '\n'.join(f"  <url><loc>{url}</loc></url>" for url in urls)
    (ROOT / "docs" / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sitemap}\n</urlset>\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
