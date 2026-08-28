# Эстафета korrektsiya-zreniya.net (2026-08-28 15:40)

## Статус репо
- Путь: ~/korrektsiya-zreniya, ветка develop = main (всё запушено и задеплоено)
- Деплой: GitHub Actions hugo.yml (main → Firebase Hosting), последний [ok] 33188510717
- ⚠️ НЕЗАКОММИЧЕНО в static/images: demo-street-normal.webp, demo-street-halo.webp (пара для демо слайдера на главной)
- Рабочие файлы извлечённых отзывов: /tmp/dzen_art1-5.txt, /tmp/dzen_reviews.py, /tmp/build_dzen_pages.py, /tmp/dzen_sources.py (tmp чистится при ребуте!)

## Что сделано в этой сессии (всё на проде)
1. SEO-план сентября (.hermes/seo-plan-2026-09.md): алкоголь-склейка (301), Киров 1098 сл, SmartSight 1491 сл, FDA-петиция, псих.здоровье хаб, кератопатия+фото, врастание+кейс, 7 блоков «Из книги Уэкслера»
2. YouTube-конвейер: yt-dlp+CDP chromium (порт 9222, флаг --remote-allow-origins='*') → статьи:
   - /suizidy-posle-lasik-rassledovanie-oz/ (Доктор Оз)
   - /intervyu-mkkej-lasik-katastrofa/ (Маккей интервью)
   - /lekcziya-mkkej-rogovica-lasik/ (лекция: 5 лазеров, лоскут 2-3%, данные FDA 60/50/40)
   - /podkast-doc-malik-mkkej-lasik/ (отрицание, склеральные линзы)
   - /podkast-cynthia-mackay-md-odin-govorit/ (70% нестабильность, 44% регресс)
   - /sdelala-lazernuyu-korrekcziyu-i-pozhalel-istoriya-yulii/ (Майчук, iframe видео)
3. /chislo-operaczij-lasik-snizhaetsya-mir-otkazyvaetsya/ — 1880 сл, 15 источников (США -50%, Япония 400К→100К, армия, FDA guidance 2022, Cureus 2025: 69.4% негодны)
4. 5 частей отзывов из Дзена Егора (/neudachnaya-lazernaya-korrekciya-otzyvy-chast-1..5/, 38 историй дословно, ~10К слов):
   - ⚠️ Дзен НЕ упоминать (его блог приватен) — источники только Pikabu/форумы/СМИ, 32 кликабельные ссылки
   - Скрипты извлечения в /tmp (см. выше)
5. Статья /vozhdenie-posle-lkz-nochyu/: 7 иллюстраций (сгенерированы), раздел «5 советов» УДАЛЁН по просьбе
6. Конфиг Hermes: compression.context_timeout_seconds=300, context_total_ceiling_seconds=600

## В РАБОТЕ (Егор подтвердил идею, делаем)
Задача: слайд-шоу эффектов на главной. Егор выбрал требование «чтобы на мобилке норм было».
План-фаворит: гибрид = большой интерактивный before/after слайдер (тач-friendly) сверху блока side-effects + существующие 5 карточек card-split ниже.
- Пара для слайдера ГОТОВА: /images/demo-street-normal.webp (54KB) + /images/demo-street-halo.webp (48KB) — сцена с вывеской АПТЕКА (image-to-image, композиция совпадает)
- Shortcode card-split в layouts/shortcodes/card-split.html (статичный до/после)
- Слайдер надо сделать: layouts/shortcodes/before-after-slider.html + JS/CSS с touchmove (не забыть touch-action: none на ручке), авто-высота, alt-тексты
- Демо-страница для проверки с телефона: content/otzyvy/... нет — просто demo page /demo-sliders/ (headless? нет — Егору смотреть; потом noindex или удалить)
- Опционально новые эффекты: мошки, радужный гало, туман (генерить парами image-to-image)

## Дашборды GSC (обработаны)
- Алиса AI: 13/18 запросов #1 (хейз-кластер, SMILE vs PRO, Пункт назначения, зрачки)
- 5 отсутствуем: schwind atos, красить волосы, после ФРК вблизи, ПН-5 лазер, регресс миопии
- Страницы: обработаны точки роста (ОМС, вблизи, Pentacam +PMID)

## Ограничения/приёмы
- Дзен: curl не работает (SSO), нужен chromium headless + CDP websocket (origin='http://localhost:9222'), PUT /json/new?url
- webp: PIL Image.resize(1400) → quality=82 method=6
- Коммиты: feat/fix, пуш в develop, в main только по команде «пуш»
- Модель компрессии НЕ ставить явно (Егор просил базовую)
