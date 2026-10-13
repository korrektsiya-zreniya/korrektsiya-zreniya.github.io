# ПУЛ 4 — ЗАДАНИЕ АГЕНТУ (выполнить целиком)

> Это единое задание. Выполни его **полностью и без остановок**: дописать статью → проверить `faq-schema` → перелинковка → билд Hugo → коммит в `develop` → merge в `main` → push (деплой). Не запрашивай подтверждений между шагами.
> Отчёт в конце: список URL опубликованных статей + результат билда.

## 0. Контекст
- Репо: `/home/openclaw/korrektsiya-zreniya`. Ветка `develop` (рабочая) → `main` (прод).
- Сайт: https://korrektsiya-zreniya.net (Hugo → GitHub Actions → Firebase Hosting).
- Пулы 1–3 (11 лонгридов) уже на проде. **Пул 4 = 4 статьи**, отобраны по базе жалоб `lkz_knowledge.db` (2 607 жалоб) + аудит существующих статей, **каннибализация 0 %**.
- Правила проекта — в `AGENTS.md` (читать перед работой). Ключевые — продублированы в §4 ниже.

## 1. Состояние на 2026-10-13 (проверено)
Написаны в рабочей копии, **не закоммичены**:
- [x] `content/oslozhneniya/oshibka-osi-astigmatizma-ciklotorsiya-posle-korrekcii/index.md` (~1773 слова)
- [x] `content/oslozhneniya/recidiviruyushchaya-eroziya-rogovicy-posle-lazernoy-korrekcii/index.md` (~1691 слово)
- [x] `content/riski-i-posledstviya/lazernaya-korrekciya-pri-vysokoj-miopii-riski/index.md` (изменён, +127/−33)

**НЕ написана:**
- [ ] Статья № 4 (см. §3).

`faq-schema` в трёх файлах **уже в правильном строчном виде** `items="Вопрос %% Ответ || Вопрос %% Ответ"` — блокер «shortcode does not evaluate .Inner … a closing tag was provided» снят. Перепроверить, что нигде не осталось блочной формы `{{< faq-schema >}}…{{< /faq-schema >}}`.

## 2. План работ (по порядку)
1. Написать статью № 4.
2. Проверить `faq-schema` во всех 4 файлах: строчный вид, пары `Вопрос %% Ответ`, разделитель ` || ` (два пробела-пайпа).
3. Перелинковка: добавить контекстные ссылки на новые статьи из 2–3 смежных существующих статей (текстовый анкор с ключом) — новые страницы не должны быть «сиротами».
4. Билд: `hugo --gc --minify -d public` → **0 ошибок**, новые страницы присутствуют в `public/`, обновлён `public/sitemap.xml`.
5. Обновить `.ai/TODO.md`: перенести 4 статьи Пула 4 в раздел «✅ Опубликовано (Пул 4)».
6. Коммит → `develop` → merge `main` → push (см. §5).

## 3. Статья № 4 — написать
- **Тема:** «Лазерная коррекция дальнозоркости (гиперметропии) и регресс»
- **Раздел / Slug:** `riski-i-posledstviya` / `lazernaya-korrekciya-dalnozorkosti-gipermetropii-riski-regress`
- **Путь:** `content/riski-i-posledstviya/lazernaya-korrekciya-dalnozorkosti-gipermetropii-riski-regress/index.md`
- **Поисковые маркеры:** лазерная коррекция дальнозоркости; коррекция гиперметропии регресс; докоррекция дальнозоркости; вернулся плюс после коррекции; коррекция дальнозоркости после 40.
- **Клиническая суть (раскрыть):** при гиперметропии абляция **расширяет** центр роговицы (периферия уплощается, центральная зона становится круче) — обратный профиль по сравнению с миопией; поэтому результат по «плюсу» менее стабилен и чаще регрессирует. Раскрыть: малый запас стромы на периферии, сферическую аберрацию, кризис аккомодации в 40–45 лет (пресбиопия маскирует/усугубляет), гиперметропический сдвиг со временем, ограничения докоррекции и её риски.
- **Источники:** только реальный PubMed (PMID + полное название журнала, см. §4). Тип исследования указывать в тексте. Кейсы/цифры — из `lkz_knowledge.db` и PubMed, **не выдумывать**.
- **Front matter:** как у соседних статей — `title`, `slug`, `aliases` (оба варианта пути: `/slug/` и `/riski-i-posledstviya/slug/`), `type: post`, `date`, `description`, `keywords[]`, `tags[]`.
- **Объём 1500–2500 слов.** Структура: H2-разделы по 200–350 слов, таблица, FAQ-блок через `{{< faq-schema items="…" >}}`, финальный блок «Что делать пациенту».

## 4. Редполитика (обязательно, из AGENTS.md)
- **Запрещены слова:** «мошенничество», «разоблачение», «афера» (кроме прямой цитаты); дисклеймеры; блоки «Правовая заметка», «право на ответ», «миссия проекта».
- Факты о клиниках/врачах — только проверяемые (ЕГРЮЛ, Росздравнадзор, суды) с источником. Мнения — «по нашему мнению» / «оценочное суждение».
- Тон — **помощь пациентам**: чек-листы вопросов на приём, разборы, защита прав (ст. 29 Конституции, ст. 8/10 ЗоЗПП).
- Не использовать LaTeX, не упоминать дозировки лекарств.
- **Сноски (формат 2026-08-26):** `[^N]: Author A.B., Author C.D., et al. *Title.* **Full Journal Name**, Year;Vol(Issue):pages. [PMID: XXXX](https://pubmed.ncbi.nlm.nih.gov/XXXX/).` — инициалы обязательны, журнал полным названием. Тип исследования — прямо в тексте перед автором. Блок «## Источники» — только академические цитаты.
- Не трогать `static/lasikcomplications/`, `firebase.json`, submodule темы. URL-слаги — транслит, без дат/кириллицы.

## 5. Сборка и деплой (команды)
```bash
cd /home/openclaw/korrektsiya-zreniya
git checkout develop

# билд
hugo --gc --minify -d public   # 0 ошибок; проверить новые страницы в public/

# коммит (git-автор фиксирован)
git add -A
git -c user.name="Vasya T-1000" -c user.email="vasya@t1000.net" commit -m "feat(content): add pool 4 of 4 expert articles (ciclotorison, RCES, high myopia, hyperopia regression)"

# push develop
unset GITHUB_TOKEN && gh auth token > /tmp/ghtok && \
git -c credential.helper='!f() { echo "username=babang1da"; echo "password=$(cat /tmp/ghtok)"; }; f' push origin develop && \
rm /tmp/ghtok

# merge в main (= деплой через GitHub Actions → Firebase)
git checkout main && git merge --no-ff develop -m "Merge branch 'develop' into main: add pool 4 of 4 expert articles" && \
unset GITHUB_TOKEN && gh auth token > /tmp/ghtok && \
git -c credential.helper='!f() { echo "username=babang1da"; echo "password=$(cat /tmp/ghtok)"; }; f' push origin main && \
rm /tmp/ghtok
```

## 6. Критерий готовности
- 4 статьи Пула 4 существуют, `faq-schema` валиден (строчный), билд Hugo — 0 ошибок, новые страницы в `public/` и `public/sitemap.xml`.
- Коммит в `develop`, merge и push в `main`. Каждая страница отдаёт HTTP 200 на прод-домене.
- `.ai/TODO.md` обновлён.
- Отчёт: 4 URL + результат билда.
