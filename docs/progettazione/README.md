# Kit di progettazione — Oasi Viola

Questa cartella raccoglie ciò che è servito a progettare il sito: il brief, le regole sui contenuti e il design system così com'è implementato. Serve a chi farà evolvere il sito (una persona o un assistente AI) per restare coerente con quanto già fatto.

| File | A cosa serve |
|---|---|
| `brief-e-design-system.md` | Brief (obiettivo, vincoli, struttura della pagina, tono, regole sui contenuti), design system reale (colori, font, layout, componenti, animazioni), generazione del sito, sicurezza, privacy e punti aperti. |
| `istruzioni-ai/designer.md` | Istruzioni di ruolo per modifiche grafiche e di layout. |
| `istruzioni-ai/copywriter.md` | Istruzioni di ruolo per scrivere o rivedere testi. |
| `istruzioni-ai/seo.md` | Istruzioni di ruolo per meta, dati strutturati, sitemap e prestazioni. |
| `istruzioni-ai/revisore-sicurezza-privacy.md` | Istruzioni di ruolo per controllare sicurezza e GDPR prima di pubblicare. |

Collegato: `docs/modifiche-testi-one-page.md` elenca i testi tolti o spostati nel passaggio da più pagine a pagina unica, in attesa di approvazione della titolare.

## Come usarlo con un assistente AI
1. Se l'assistente lavora direttamente sui file del progetto, legge da solo `AGENTS.md` nella radice (o `CLAUDE.md`, che lo richiama). Lì ci sono le regole non negoziabili, a partire da questa: **si modifica solo `sorgenti/`**, mai `sito/`.
2. Per un compito specifico, incolla nella conversazione il blocco "Istruzioni" del file di ruolo adatto e allega `brief-e-design-system.md`.
3. Descrivi la modifica che vuoi. Chiedi sempre all'assistente di elencare i file toccati e di non cambiare i testi esistenti senza dirlo.
4. Prima di pubblicare: `python3 scripts/sito.py genera`, poi `python3 scripts/sito.py controlla` e un giro sul sito con `python3 scripts/sito.py anteprima` (vedi `AGENTS.md`, «Controlli da eseguire»). Su Windows `py` al posto di `python3`.

I file sono in italiano e funzionano con qualsiasi assistente. Le istruzioni sono specifiche per questo sito: per un progetto diverso non vanno riusate così come sono.
