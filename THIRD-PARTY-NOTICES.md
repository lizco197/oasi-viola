# Componenti di terze parti

Il sito usa due componenti di terze parti. I file sono in `sorgenti/assets/`; il programma `scripts/sito.py` (comando `genera`) li **incorpora dentro `sito/index.html`**, la pagina pubblicata. Nessun file viene caricato da server esterni.

## GSAP 3.13.0 e ScrollTrigger 3.13.0

- File: `sorgenti/assets/js/gsap.min.js`, `sorgenti/assets/js/ScrollTrigger.min.js`
- Nel sito pubblicato: uniti, insieme a `site.js`, nell'unico `<script>` in fondo a `sito/index.html`, con le intestazioni di licenza intatte.
- Autore: GreenSock (https://gsap.com)
- Copyright 2025, GreenSock. All rights reserved.
- Licenza: GSAP Standard License ("no charge"), testo ufficiale su https://gsap.com/standard-license
  - Dalla versione 3.13 GSAP è gratuito, anche per uso commerciale, alle condizioni di quella licenza.
- L'intestazione di licenza all'inizio dei due file `.min.js` va lasciata intatta.
- Usati per le animazioni allo scorrimento (comparsa dei contenuti, citazioni, campo di lavanda animato, nastro scorrevole, wordmark gigante).

## Fraunces (carattere tipografico)

- File: `sorgenti/assets/fonts/fraunces-normal.woff2`, `sorgenti/assets/fonts/fraunces-italic.woff2`
  - Sono una versione ridotta (subset ai soli caratteri latini) dei file in `sorgenti/assets/fonts/originali/`, con gli assi variabili e la tabella dei nomi (copyright e indirizzo della licenza) invariati. I file in `originali/` non vengono inclusi nel sito.
- Nel sito pubblicato: incorporati nello stile di `sito/index.html`. Lo stile si apre con una nota che riporta copyright, nome e indirizzo della licenza e dove si trova il testo completo.
- Copyright 2020 The Fraunces Project Authors (https://github.com/undercasetype/Fraunces)
- Licenza: SIL Open Font License 1.1. Il testo completo è in `sorgenti/assets/fonts/OFL.txt` e deve restare accanto ai file del carattere.
  - La licenza permette di usare, modificare, incorporare e ridistribuire il carattere con il sito, anche per uso commerciale.
  - Non permette di vendere il carattere da solo.
  - Fraunces non dichiara alcun Reserved Font Name: la versione ridotta può mantenere il nome «Fraunces» e resta sotto la stessa licenza.

## Contenuti del sito

Testi, fotografie e marchio «Oasi Viola» appartengono alla titolare dell'attività e non sono coperti dalle licenze sopra.
