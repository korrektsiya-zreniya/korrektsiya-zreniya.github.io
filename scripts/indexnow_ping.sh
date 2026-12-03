#!/usr/bin/env bash
# IndexNow: пинг новых/изменённых URL после деплоя.
# Берёт URL из diff коммита (content/**/*.md) + один раз может пингануть весь sitemap.
set -e
KEY=$(cat static/indexnow-*.txt 2>/dev/null | head -1)
HOST="korrektsiya-zreniya.net"
KEYFILE_URL="https://$HOST/indexnow-$KEY.txt"
BASE="https://api.indexnow.org"

if [ -z "$KEY" ]; then echo "нет ключа IndexNow"; exit 0; fi

# 1) URLs из git diff HEAD~1 (изменённые .md в content/)
URLS=$(git diff --name-only HEAD~1 HEAD -- 'content/' 2>/dev/null | grep 'index.md$' | while read -r f; do
  # slug из frontmatter или директории
  slug=$(grep -m1 '^slug:' "$f" 2>/dev/null | sed 's/slug:[[:space:]]*//;s/"//g' | tr -d '[:space:]')
  dir=$(basename "$(dirname "$f")")
  if [ -n "$slug" ]; then echo "$slug"; else echo "$dir"; fi
done | sort -u | head -200)

# 2) если diff пуст (первый запуск) — весь sitemap (до 10000)
if [ -z "$URLS" ]; then
  URLS=$(curl -s "https://$HOST/sitemap.xml" | grep -o '<loc>[^<]*</loc>' | sed 's/<\/\?loc>//g' | head -10000)
fi

# собираем urlList (полные URL)
LIST=""
for u in $URLS; do
  case "$u" in
    https://*) LIST="$LIST $u" ;;
    /*) LIST="$LIST https://$HOST$u" ;;
    *) LIST="$LIST https://$HOST/$u/" ;;
  esac
done

python3 - "$KEY" "$HOST" "$LIST" <<'PYEOF'
import sys, json, urllib.request
key, host, urls = sys.argv[1], sys.argv[2], sys.argv[3].split()
urls=[u for u in urls if u.startswith('https://')][:10000]
if not urls:
    print('IndexNow: пустой список'); sys.exit(0)
payload=json.dumps({'host':host,'key':key,'keyLocation':f'https://{host}/indexnow-{key}.txt','urlList':urls}).encode()
req=urllib.request.Request('https://api.indexnow.org', data=payload, headers={'Content-Type':'application/json; charset=utf-8'})
try:
    r=urllib.request.urlopen(req, timeout=30)
    print(f'IndexNow: отправлено {len(urls)} URL, HTTP {r.status}')
except urllib.error.HTTPError as e:
    print(f'IndexNow: HTTP {e.code} — допустимо (200/202 ок); отправлено {len(urls)}')
PYEOF
