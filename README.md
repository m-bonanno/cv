# CV - Matteo Bonanno

Senior Back-end Developer · PHP/Laravel · Full Remote

**Ultima versione del CV (link fisso):**
https://github.com/m-bonanno/cv/releases/latest/download/Matteo_Bonanno_CV.pdf

## Contenuto

- `Matteo_Bonanno_CV.pdf`: il CV pronto da inviare (A4, 2 pagine)
- `cv.html`: il sorgente; aperto nel browser mostra le due pagine
- `build_pdf.py`: rigenera il PDF da `cv.html`
- `.github/workflows/release.yml`: controlla i commit con commitlint e, a ogni push su `main`, lascia decidere a semantic-release se pubblicare una nuova Release con il PDF allegato
- `commitlint.config.mjs`, `.releaserc.json`, `.husky/`: configurazione di commitlint, semantic-release e dell'hook `commit-msg`
- `fonts/`: MonoLisaCode e MonoLisaText. **Non sono nel repo** (licenza personale, esclusi da `.gitignore`): vanno copiati a mano in `fonts/` per rigenerare il PDF

## Setup

```bash
npm install                      # commitlint, semantic-release e hook commit-msg (husky)
python3 -m venv .venv
.venv/bin/pip install playwright
.venv/bin/playwright install chromium
```

## Aggiornare il CV

1. Modifica `cv.html`.
2. Rigenera il PDF (servono i font in `fonts/`) e controlla che sia ancora di 2 pagine:

   ```bash
   .venv/bin/python build_pdf.py
   ```

3. Fai commit di sorgente e PDF insieme, con un messaggio [Conventional Commits](https://www.conventionalcommits.org) (l'hook lo verifica):

   ```bash
   git add cv.html Matteo_Bonanno_CV.pdf
   git commit -m "feat(cv): aggiungi esperienza in Acme"
   ```

4. Fai push su `main`. Non servono tag manuali: è semantic-release a calcolare la versione, creare il tag e pubblicare la Release.

## Versioni

| Commit | Esempio | Release |
| --- | --- | --- |
| `feat` | nuova esperienza, progetto o sezione | minor (`v1.1.0`) |
| `fix` | correzione di contenuto, refuso, link | patch (`v1.0.1`) |
| `style(cv)`, `docs(cv)` | ritocchi di layout o di testo nel CV | patch |
| `feat!` / `BREAKING CHANGE:` | rifacimento completo del CV | major (`v2.0.0`) |
| `chore`, `ci`, `docs`, `build`... | tooling, README, CLAUDE.md | nessuna release |

Il PDF allegato è quello presente nel repo: in CI non viene rigenerato, perché i font non ci sono. Il link fisso qui sopra punta sempre all'ultima Release. La vecchia release `v2026.12` usa lo schema a data precedente e resta com'è; la prima release di semantic-release sarà `v1.0.0`.
