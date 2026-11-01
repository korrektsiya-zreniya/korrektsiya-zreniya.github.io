#!/usr/bin/env python3
"""Строит контентный граф сайта из собранного public/ (sitemap = набор узлов).

Выходные файлы в static/graph/:
  graph.json      — узлы (url, title, раздел, degree) + рёбра (внутренние ссылки)
  adjacency.csv   — плотная матрица смежности N×N (строки/столбцы = id узлов из graph.json)
  graph.html      — D3-визуализация: force-граф + тепловая матрица (открывается с graph.json)

Запуск: python3 scripts/build_graph.py  (после hugo-сборки).
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from html import unescape
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
OUT = ROOT / "graph"  # НЕ static/ — не деплоится; граф только локальный

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S | re.I)
HREF_RE = re.compile(r"""href=(?:"([^"]*)"|'([^']*)'|([^\s">]+))""")
LOC_RE = re.compile(r"<loc>(.*?)</loc>")
SEC_RE = re.compile(r'article:section.{0,40}?content="?([^">\s]+)"?')
MAIN_RE = re.compile(r"<main\b.*?</main>", re.S | re.I)


def hrefs_of(html: str):
    for a, b, c in HREF_RE.findall(html):
        yield a or b or c


def norm(url: str) -> str | None:
    """Абсолютивный внутренний путь → каноничный вид sitemap ('/slug/')."""
    if url.startswith(("http://", "https://")):
        m = re.match(r"https?://[^/]+(/.*)?$", url)
        if not m:
            return None
        url = m.group(1) or "/"
    if url.startswith(("//", "mailto:", "tel:", "data:", "#", "javascript:")):
        return None
    if not url.startswith("/"):
        return None  # относительные ссылки не считаем
    url = url.split("#", 1)[0].split("?", 1)[0]
    url = unquote(url)
    if not url.endswith("/") and "." not in url.rsplit("/", 1)[-1]:
        url += "/"
    return url


def section_of(url: str) -> str:
    parts = [p for p in url.strip("/").split("/") if p]
    return parts[0] if len(parts) > 1 else "(root)"


def main() -> int:
    if not PUBLIC.is_dir():
        print("public/ не найден — сначала hugo", file=sys.stderr)
        return 1

    pages: list[tuple[str, Path]] = []
    sitemap = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8", errors="replace")
    for loc in LOC_RE.findall(sitemap):
        m = re.match(r"https?://[^/]+(/.*)?$", loc.strip())
        path = unquote(m.group(1) or "/") if m else None
        if not path:
            continue
        if not path.endswith("/"):
            path += "/"
        rel = "index.html" if path == "/" else path.lstrip("/") + "index.html"
        f = PUBLIC / rel
        if f.is_file():
            pages.append((path, f))
    pages.sort()

    urls = {u for u, _ in pages}
    idx = {u: i for i, (u, _) in enumerate(pages)}

    nodes, raw_links = [], []
    for url, path in pages:
        html = path.read_text(encoding="utf-8", errors="replace")
        m = TITLE_RE.search(html)
        title = unescape(m.group(1)).strip() if m else url
        title = title.split("|", 1)[0].strip()
        title = re.sub(
            r"\s*[|\-–—]\s*(ЛАЗЕРНАЯ КОРРЕКЦИЯ ЗРЕНИЯ|ВСЯ ПРАВДА|korrektsiya-zreniya).*$",
            "", title, flags=re.I,
        ).strip() or url
        out = set()
        sec_m = SEC_RE.search(html)
        node_section = sec_m.group(1) if sec_m else section_of(url)
        # контентные ссылки: только <main> — хедер/футер (навигация разделов)
        # иначе дают рёбра "все-ко-всем" и обесценивают degree
        m_body = MAIN_RE.search(html)
        for href in hrefs_of(m_body.group(0) if m_body else html):
            n = norm(href)
            if n and n in urls and n != url:
                out.add(n)
        nodes.append({
            "id": idx[url],
            "url": url,
            "title": title[:160],
            "section": node_section,
            "out": sorted(out),
        })
        raw_links.extend((url, t) for t in out)

    in_deg = Counter(t for _, t in raw_links)
    for n in nodes:
        n["inDegree"] = in_deg.get(n["url"], 0)
        n["outDegree"] = len(n["out"])

    # честный inDegree: входящие из ЛЮБОЙ страницы public/ (пагинация, теги,
    # листинги), alias-заглушки с meta refresh исключаются — иначе «сироты по
    # графу» (только <main> sitemap-страниц) расходятся с реальностью
    REFRESH_RE = re.compile(r'<meta http-equiv="?refresh', re.I)
    real_in: Counter = Counter()
    for f in PUBLIC.rglob("*.html"):
        html = f.read_text(encoding="utf-8", errors="replace")
        if REFRESH_RE.search(html[:400]):
            continue
        rel = f.parent.relative_to(PUBLIC).as_posix()
        page = "/" if rel == "." else "/" + rel + "/"
        for href in hrefs_of(html):
            n2 = norm(href)
            if n2 and n2 in urls and n2 != page:
                real_in[n2] += 1
    for n in nodes:
        n["inDegreeReal"] = real_in.get(n["url"], 0)

    # плотная матрица смежности
    N = len(nodes)
    adj = [[0] * N for _ in range(N)]
    for s, t in raw_links:
        adj[idx[s]][idx[t]] = 1

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "adjacency.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for row in adj:
            w.writerow(row)

    graph = {
        "generated": "scripts/build_graph.py",
        "count": N,
        "edges": len(raw_links),
        "sections": sorted({n["section"] for n in nodes}),
        "nodes": [{k: v for k, v in n.items() if k != "out"} for n in nodes],
        "links": [{"source": idx[s], "target": idx[t]} for s, t in raw_links],
    }
    (OUT / "graph.json").write_text(
        json.dumps(graph, ensure_ascii=False), encoding="utf-8"
    )

    # copy the visualiser (same dir → fetch('graph.json') работает)
    html = (OUT / "graph.html").read_text(encoding="utf-8") if (OUT / "graph.html").exists() else None
    if html is None:
        print("graph.html отсутствует — создайте его отдельно", file=sys.stderr)

    sizes = {p.name: p.stat().st_size for p in sorted(OUT.iterdir())}
    print(f"nodes={N} edges={len(raw_links)} sections={len(graph['sections'])}")
    for name, sz in sizes.items():
        print(f"  {name}: {sz} bytes")
    top_in = sorted(nodes, key=lambda n: n["inDegree"], reverse=True)[:5]
    for n in top_in:
        print(f"  top-in: {n['inDegree']:4d}  {n['url']}")
    orph = [n for n in nodes if n["inDegreeReal"] == 0]
    print(f"orphans(real)={len(orph)}")
    for n in orph[:10]:
        print(f"  orphan: {n['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
