#!/usr/bin/env python3
"""Помечает noindex,follow все страницы статического зеркала /lasikcomplications/.

Зеркало — копия живого внешнего сайта (lasikcomplications.com) с обрезанными именами
файлов, поэтому канонический адрес к оригиналу не восстановить. Без canonical Google
считает эти страницы дублями и пишет в Search Console «Страница является копией.
Канонический вариант не выбран пользователем». noindex,follow убирает их из индекса,
оставляя доступными людям и передавая вес по ссылкам.

Запускается после `hugo` и до деплоя. Идемпотентен.
"""
import glob
import re
import sys

TAG = '<meta name="robots" content="noindex, follow">'
HEAD_RE = re.compile(r'<head[^>]*>', re.I)


def main(root: str = "public/lasikcomplications") -> int:
    changed = 0
    for path in glob.glob(f"{root}/**/*.html", recursive=True):
        with open(path, encoding="utf-8", errors="ignore") as fh:
            html = fh.read()
        if "noindex" in html:
            continue
        m = HEAD_RE.search(html)
        if not m:
            continue
        html = html[: m.end()] + TAG + html[m.end():]
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(html)
        changed += 1
    print(f"lasikcomplications: noindex добавлен на {changed} страниц")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
