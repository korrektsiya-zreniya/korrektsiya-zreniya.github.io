# AGENTS.md — инструкции для ИИ-агентов

Проект: **korrektsiya-zreniya.net** — Hugo-сайт о рисках лазерной коррекции зрения (медицинская тематика, YMYL).

## Команда и стек

- **Сборка:** `hugo --gc --minify -d public` (Hugo extended 0.161+)
- **Прод:** Firebase Hosting (`public/`), деплой через GitHub Actions при пуше в `main`
- **Ветки:** `develop` — рабочая, `main` — прод (merge develop → main = деплой)
- **Тема:** mainroad (submodule в `themes/mainroad`)

## Критичные правила (не нарушать)

### Юридическая рамка (обязательно для всего контента)
- **ЗАПРЕЩЕНО:** слова «мошенничество», «разоблачение», «афера» (кроме прямой цитаты), дисклеймеры, блоки «Правовая заметка», «право на ответ», «миссия проекта», «умаление деловой репутации».
- Факты о клиниках/врачах — **только проверяемые** (ЕГРЮЛ, Росздравнадзор, суды) с источником.
- Мнения — маркировать: «по нашему мнению», «оценочное суждение», «по словам автора блога».
- Свидетельства пациентов — с атрибуцией («как сообщил автор блога»).
- Всё подаётся как **помощь пациентам**: чек-листы вопросов на приём, разборы, защита прав потребителей (ст. 29 Конституции, ст. 8/10 ЗоЗПП).

### Контент
- Статьи — только в существующих разделах: `riski-i-posledstviya`, `oslozhneniya`, `kliniki`, `otzyvy`, `novosti`, `sudebnye-dela`, `faq`, `pobochnye-effekty`, `oborudovanie`, `mify-o-lkz`, `pravo`, `chat`, `geografiya`, `kakoj-metod-lazernoj-korrekcii-luchshe`, `alternativy-lkz`, `chto-delat-esli`, `issledovaniya`, `kniga-pravda-o-lazernoj-korrekcii`, `lazernaya-koagulyaciya`, `zamena-hrustalika`, `special`, `calculator-riska-lazernoy-korrekcii-zreniya`, `soczialnyj-proekt-lazernaya-korrekcziya-zreniya-vsya-pravda`, `o-proekte`, `pisma`.
- Не выдумывать кейсы пациентов, цифры, исследования. Цифры — только с реальным источником (PubMed, FDA, исследования).
- Не удалять существующие title/description (CTR-пакет), не менять внутренние ссылки без проверки. Title/desc — только через согласование с владельцем.
- Не использовать LaTeX, не упоминать дозировки лекарств (только ссылки на исследования).

### Цитирование и сноски (формат утверждён 2026-08-26)
- Сноска внизу — чисто академическая: `[^N]: Author A.B., Author C.D., et al. *Title.* **Full Journal Name**, Year;Vol(Issue):pages. [PMID: XXXX](https://pubmed.ncbi.nlm.nih.gov/XXXX/).`
- Инициалы обязательны, журнал — полным названием (без сокращений).
- **Тип исследования указывается прямо в тексте** перед именем автора: «Лабораторное исследование Strohmaier (IOVS)…», «Клиническое сравнение Wang (BMC Ophthalmol)…», «Обзор эпидемиологии Bechrakis…».
- Тип статьи брать из PubMed esummary — не выдумывать.
- Сноски Hugo footnotes `[^1]` (Goldmark), `{{< faq-schema >}}` для FAQ-блоков.
- Блок «## Источники» — только академические цитаты.

### Длина и структура лонгридов
- Целевой объём: **1500–2500 слов** (не 800–1000). Короткие статьи не ранжируются по конкурентным запросам.
- Структура: H2-разделы по 200–350 слов, таблицы, FAQ, блок «что делать пациенту».
- Если тема не даёт 1500 слов — объединять смежные подтемы (симптомы+диагностика, причины+механизмы).

### Технические
- Не трогать `static/lasikcomplications/` — это копия, собирается из сабмодуля `lasikcomplications` (ветка `ru`) при деплое.
- Не редактировать `firebase.json` без проверки редиректов.
- URL-слаги — транслит, без дат, без кириллицы.
- Сборка после каждой правки: `hugo --gc --minify -d public`, проверять 0 ошибок и наличие файлов в `public/`.
- Раздел `lasikcomplications-archive-ru` — обёртка архива, ведёт на `/lasikcomplications/`.
- Sitemap: генерируется из `layouts/_default/sitemap.xml` — включает home + разделы + страницы; после добавления статей проверять `public/sitemap.xml`.

## Авторы и деанонимизация

- Git-автор: `Vasya T-1000 <vasya@t1000.net>` (фейковый, НЕ менять).
- Не публиковать реальные данные людей, связанных с проектом.
- Пуш: `unset GITHUB_TOKEN && gh auth token > /tmp/ghtok && git -c credential.helper='!f() { echo "username=babang1da"; echo "password=$(cat /tmp/ghtok)"; }; f' push origin develop && rm /tmp/ghtok`.

## Процесс

1. `git checkout develop` (рабочая ветка)
2. Правки контента → `hugo --gc --minify -d public` (0 ошибок)
3. Коммит `git -c user.name="Vasya T-1000" -c user.email="vasya@t1000.net" commit`
4. Пуш develop → merge в main → пуш main → GitHub Actions деплоит на Firebase

## Полезные ссылки

- Прод: https://korrektsiya-zreniya.net
- Sitemap: https://korrektsiya-zreniya.net/sitemap.xml
- Архив LASIKComplications: сабмодуль `lasikcomplications` → `static/lasikcomplications` → `/lasikcomplications/`