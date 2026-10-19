# E-E-A-T разметка (внедрено 2026-10-19)

## Что работает автоматически

1. **JSON-LD `MedicalWebPage`** — `layouts/partials/head/schema-medical.html`.
   Подключается в `layouts/partials/head/custom.html` для медицинских разделов
   (`riski-i-posledstviya`, `oslozhneniya`, `pobochnye-effekty`, `faq`, `kliniki`,
   `issledovaniya`, `mify-o-lkz`, `alternativy-lkz`, `oborudovanie`,
   `radial-keratotomy`, `sudebnye-dela`, `kniga-pravda-o-lazernoj-korrekcii`,
   `lazernaya-koagulyaciya`, `kakoj-metod-lazernoj-korrekcii-luchshe`, `chto-delat-esli`,
   `zamena-hrustalika`). Для прочих разделов остаётся `Article`.

2. **`citation`** собирается из двух источников:
   - frontmatter `sources: [...]` (авторский контроль, с DOI);
   - сноски в теле вида `[^1]: Авторы. Название. Журнал. Год;том(вып):страницы. PMID: 12345678`.
   Дубли исключаются по PMID. Ничего дописывать в статьи не нужно — достаточно `PMID:`.

3. **Блок «Источники и рецензирование»** — `layouts/partials/sources-block.html`,
   выводится в `layouts/_default/single.html` после `.Content`. Свёрнут в `<details>`.
   Показывает число публикаций, дату последней проверки и список с PMID/DOI.

4. **sitemap.xml** — `xhtml:link rel="alternate" hreflang="ru"` + `x-default` на каждую
   страницу. При появлении `content/en/…` английские alternates подхватятся из `.Translations`.

## Формат `sources:` (опционально)

```yaml
sources:
  - authors: "Strohmaier C., et al."
    title: "Profile of corneal biomechanics after SMILE"
    journal: "Journal of Refractive Surgery"
    year: 2022
    volume: "38(4)"
    pages: "241-249"
    pmid: 35431098
    doi: "10.3928/1081597X-20220301-01"
```

## Стили
`assets/css/custom.css` → секция `.sources-block`.

## Ограничение
Полноценный hreflang (ru↔en) заработает только после появления английского зеркала.
Сейчас в sitemap самоссылка `ru` и `x-default` — это валидная разметка, но вес между
языками не передаётся, пока EN-версий нет.
