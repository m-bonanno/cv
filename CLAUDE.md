# CLAUDE.md

Repo del CV di Matteo Bonanno. Il sorgente è `cv.html`, il prodotto è `Matteo_Bonanno_CV.pdf`. Testi, commenti e documentazione sono in italiano.

## Comandi

```bash
.venv/bin/python build_pdf.py   # rigenera il PDF da cv.html (Playwright + Chromium)
pdfinfo Matteo_Bonanno_CV.pdf    # deve dire "Pages: 2"
pdffonts Matteo_Bonanno_CV.pdf   # devono esserci solo font MonoLisa incorporati
```

Se `node_modules/` non c'è: `npm install`, che installa commitlint e semantic-release e attiva l'hook. Se `.venv/` non c'è: `python3 -m venv .venv && .venv/bin/pip install playwright && .venv/bin/playwright install chromium`.

## Vincoli

- **Il CV deve stare in 2 pagine A4.** Ogni pagina è un `<div class="page">` a misura fissa, 794×1123 px, con `overflow: hidden`. Se il testo deborda viene tagliato senza errori, quindi dopo ogni modifica bisogna rigenerare il PDF e guardarlo (ad esempio con `pdftoppm -png`), non basta contare le pagine.
- **I font MonoLisa sono a licenza personale.** `fonts/` è in `.gitignore`: non va mai committata, pubblicata né caricata altrove. `cv.html` usa i woff2 in `fonts/`: MonoLisaCode e MonoLisaText, ciascuno in Regular, Medium e SemiBold (pesi 400, 500 e 600). Lo zip originale con tutti i pesi in TTF è in `fonts/MonoLisa.zip`.
- **La CI non costruisce il PDF**, perché lì i font non ci sono. Il workflow di release allega il PDF così com'è nel repo, quindi va rigenerato e committato insieme alla modifica.
- **Stile:** si usano le classi già definite nel `<style>` di `cv.html` (`.sec`, `.row`, `.when`, `.role`, `.bul`, `.stack`...). Per i colori si riusano quelli già presenti nel file, con il teal `#0F5F5F` come accento. Non vanno aggiunte dipendenze esterne né font esterni.

## Commit e release

- **Ogni commit segue Conventional Commits**, verificato da commitlint (`@commitlint/config-conventional`): in locale dall'hook husky `commit-msg`, in CI sul job `commitlint`. Il tipo e lo scope sono in inglese, la descrizione in italiano e minuscola, ad esempio `feat(cv): aggiungi esperienza in Acme`.
- **Le versioni le decide semantic-release** (`.releaserc.json`) a ogni push su `main`: niente tag manuali.
  - `feat` → minor
  - `fix`, `style(cv)`, `docs(cv)` → patch
  - `!` oppure `BREAKING CHANGE` → major
  - `chore`, `ci`, `docs`, `build` senza scope `cv` → nessuna release
- **Scegli il tipo pensando all'effetto sul CV:** una modifica che cambia il PDF deve rilasciare, una modifica che non lo cambia non deve.
- **Un commit che modifica `cv.html` deve includere anche il PDF rigenerato**, perché la Release allega il PDF del repo.
- Per controllare cosa verrebbe rilasciato: `npm run release:dry` (serve `GITHUB_TOKEN`, ad esempio `GITHUB_TOKEN=$(gh auth token)`).

Prima di fare commit o push, chiedi conferma.
