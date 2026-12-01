# CV - Matteo Bonanno

Senior Back-end Developer · PHP/Laravel · Full Remote

**Ultima versione del CV (link fisso):**
https://github.com/m-bonanno/cv/releases/latest/download/Matteo_Bonanno_CV.pdf

## Contenuto

- `Matteo_Bonanno_CV.pdf`: il CV pronto da inviare (A4, 2 pagine)
- `cv.html`: il sorgente; aperto nel browser mostra le due pagine
- `build_pdf.py`: rigenera il PDF da `cv.html`
- `.github/workflows/release.yml`: a ogni tag `v*` crea una GitHub Release con il PDF allegato
- `fonts/`: MonoLisaCode e MonoLisaText. **Non sono nel repo** (licenza personale, esclusi da `.gitignore`): vanno copiati a mano in `fonts/` per rigenerare il PDF

## Aggiornare il CV

1. Modifica `cv.html`.
2. Rigenera il PDF (servono i font in `fonts/`):

   ```bash
   pip install playwright
   playwright install chromium
   python build_pdf.py
   ```

3. Controlla che il PDF sia ancora di 2 pagine, poi fai commit:

   ```bash
   git add cv.html Matteo_Bonanno_CV.pdf
   git commit -m "docs(cv): aggiorna esperienze"
   ```

4. Crea un tag nel formato `vAAAA.MM` e fai push di commit e tag:

   ```bash
   git tag v2026.12
   git push origin main --tags
   ```

Il workflow crea la Release `vAAAA.MM` con allegato il PDF presente nel repo (in CI il PDF non viene rigenerato, perché i font non ci sono). Il link fisso qui sopra punta sempre all'ultima Release. Se nello stesso mese serve una seconda versione, usa un suffisso, ad esempio `v2026.12.1`.
