# Регламент дистрибуции документированных историй на внешние площадки

Дополняет `daily_story_pipeline.md` (конвейер поиска и публикации историй на сайте).
Правило честности: **никаких выдуманных отзывов** — только документированные кейсы
с атрибуцией («по свидетельству пациента», «по отзыву») и ссылкой на первоисточник;
непроверяемое помечается явно.

## Работающие площадки (автоматизируются агентом, без почты/телефона)

### 1. Telegraph — api.telegra.ph (главная)

- Аккаунт: `createAccount` (анонимно). Токен: `/home/openclaw/telegraph_token.json`
  (НЕ хранить в `~/.hermes/cache/scratch` — чистится через 24ч, уже теряли токен).
- Публикация: `createPage` с content-нодами `[{tag,children:[...]}]`, ссылки —
  нода `{"tag":"a","attrs":{"href":...}}`. Страницы: список в
  `/home/openclaw/telegraph_pages.json`.
- Правка: `editPage` (нужно передать полный content заново).
- Просмотры: `getViews/<path>?year=Y&month=M&day=D`.
- **Риск: страницы исчезают** (наш первый выпуск от 12.12 стал 404 без нашего участия —
  вероятно, жалоба/модерация). Держать токен, уметь переиздать. Раз в месяц проверять
  200-статусы всех страниц из `telegraph_pages.json`.
- Тактика: одна страница = один кластер запросов из GSC. Покрыто 6 кластеров:
  программист Сбера / smilepro.moscow отзывы / Глазные болезни Зоологическая /
  клиника Пожарицкого / неудачная ЛКЗ / СМАЙЛ ПРО отзывы.

### 2. Rentry — rentry.co (Google-индексация, кастомные slugи)

- Анонимный `POST /api/new` (Referer: https://rentry.co), поля: text (markdown),
  edit_code, url (кастомный slug с ключевиками).
- **Редактирование `/api/edit` заблокировано Cloudflare** с датацентрового IP —
  страницы создавать сразу с правильными ссылками. Edit-коды:
  `/home/openclaw/rentry_pages.json`.
- Проверять curl-ом с UA `Mozilla/5.0` (python urllib без UA получает 403).

### 3. Nostr (децентрализованный, живёт вечно на релеях)

- `pip install coincurve pynostr`; ключ генерируется, аккаунтов нет.
- Kind **30023** (лонгформ): теги `d`, `title`, `summary`, `published_at`, `t`.
- Отправка `["EVENT", ev]` на релеи; принимают: `relay.damus.io`, `nos.lol`,
  `relay.primal.net`, `nostr.mom`. `nostr.wine` 403, `relay.nostr.band` таймаутит,
  но агрегирует с остальных.
- Читалка: `https://habla.news/a/<naddr>`; профиль: `https://nostr.band/<npub>`.
- Ключ: `/home/openclaw/nostr_key.json`.
- Аудитория RU мала — площадка «про запас» и для перманентности.

## Проверено и отсеяно (не тратить время)

| Площадка | Причина |
|---|---|
| Write.as | анонимный API отвечает `contentisblocked` |
| justpaste.it | нет анонимного API (404 на /api/articles) |
| controlc.com | 403 Cloudflare |
| Wayback SPN2 | `error` с датацентрового IP, снапшоты не создаются |
| Reddit r/Lasiksupport | 403 датацентровый IP |
| txt.fyi | нет индексации |
| dpaste и аналоги | авто-экспирация/noindex |

## Требуют пользователя (по убыванию ценности)

1. **Дзен через RSS сайта** (главный канал Яндекса): канал + подтверждение домена +
   10 подписчиков; фид `/index.xml` уже отдаётся. После включения вся автопубликация
   (в т.ч. cron-конвейер) уходит в Дзен автоматически.
2. Почта → Teletype.in, VC.ru, ЖЖ, Секреты Т-Банка, Substack, Medium, WordPress.com.
3. Телефон → Пикабу. 4. Карма → Хабр. 5. VK-группа Романа (платные посты).

## Правило ссылок

Все внешние страницы ссылаются на сайт-разбор (хаб) + первоисточники:
`korrektsiya-zreniya.net/smilepro-moscow-otzyvy/`, `dzen.ru/lasik`,
`t.me/lasik_chat`, `korrektsiya-zreniya.net/pozharitsky-md-otzyvy/`
(правильный slug Пожарицкого; старый `pozharickij-m-d-...` закрыт 301 в firebase.json).

## Мониторинг

Раз в месяц: `curl -o /dev/null -w %{http_code}` по всем URL из
`telegraph_pages.json` + `rentry_pages.json`; пропавшее (404) — переиздать с тем же
content, обновить манифест.
