# Il mondo in guerra – dataviz Radar QN

Pagina indice con anteprime e codici per il Cms: https://antoniodelprete10-cloud.github.io/mondo-in-guerra/

| Dataviz | Indirizzo |
|---|---|
| Atlante storico delle guerre, 1945-2025 | https://antoniodelprete10-cloud.github.io/mondo-in-guerra/atlante/ |
| Il mondo in guerra nel 2026 | https://antoniodelprete10-cloud.github.io/mondo-in-guerra/mappamondo/ |
| Dieci milioni di morti in ottant'anni | https://antoniodelprete10-cloud.github.io/mondo-in-guerra/vittime/ |
| In guerra quasi da sempre | https://antoniodelprete10-cloud.github.io/mondo-in-guerra/paesi/ |
| Chi ha cominciato le guerre | https://antoniodelprete10-cloud.github.io/mondo-in-guerra/chi-comincia/ |
| I tre grafici sui dati storici in una pagina | https://antoniodelprete10-cloud.github.io/mondo-in-guerra/tutti/ |

## Struttura
- una cartella per dataviz con `index.html`, autonomo: testi, dati, caratteri e immagini sono dentro il file (l'atlante usa anche `atlante/mappe/`)
- `data/` – CSV con i dati dei tre grafici storici (separatore `;`)
- `assets/embed.min.js` – script per il Cms, da incollare intero dopo l'iframe
- `sorgenti/` – codice da cui sono generate le pagine, per le modifiche future

## Fonti
I link sono sotto ciascun grafico e nelle schede. Dati aggiornati al 31 dicembre 2026 per il mappamondo, al 2025 per i dati storici
- Ucdp/Prio, Prio Battle Deaths, Correlates of War 4.0, V-Dem 16
- Morti del 2026: Ucdp Candidate 26.01.26.09 e 26.0.10, gennaio-ottobre, dati provvisori, totali elaborati da DaveManuel.com
- In `data/chi-comincia.csv` i morti fino al 2007 sono solo militari (Cow), quelli successivi comprendono i civili (Ucdp)
- Mappe: DeepState (Ucraina), Frontlines (Etiopia), elaborazioni Radar da fonti indicate nelle schede (Sudan, Congo, Yemen, Libano, Myanmar). Per il Sudan motivi e fonti di ogni distretto sono in `data/sudan-controllo.csv`
- Confini: Natural Earth, geoBoundaries. Immagini satellitari: Nasa
