# Guida alla messa in produzione: sito Oasi Viola

Questa guida spiega come mettere online il sito e come gestirlo in seguito. È scritta per chi **non** fa questo di mestiere. Le parti segnate **«Per il tecnico»** si possono affidare a una persona di fiducia con un minimo di esperienza (chi gestisce l'hosting, un amico informatico).

> **Importante:** il sito è consegnato **senza manutenzione**. Da qui in poi pubblicazione, aggiornamenti e verifiche sono a carico tuo o di chi sceglierai (vedi il punto 12).

**Indice**

1. [Cosa c'è nel pacchetto](#1-cosa-cè-nel-pacchetto)
2. [Prima di pubblicare: checklist](#2-prima-di-pubblicare-checklist)
3. [Pubblicare il sito](#3-pubblicare-il-sito)
4. [Dopo la pubblicazione](#4-dopo-la-pubblicazione)
5. [L'indirizzo provvisorio oasi-viola.vercel.app](#5-lindirizzo-provvisorio-oasi-violavercelapp)
6. [Manutenzione e modifiche](#6-manutenzione-e-modifiche)
7. [Note legali e di business](#7-note-legali-e-di-business-da-verificare)
8. [Punti aperti consigliati](#8-punti-aperti-consigliati)
9. [Prestazioni](#9-prestazioni)
10. [Sicurezza e privacy già in atto](#10-sicurezza-e-privacy-già-in-atto)
11. [Licenze di terze parti](#11-licenze-di-terze-parti)
12. [Consegna senza manutenzione](#12-consegna-senza-manutenzione)

---

## 1. Cosa c'è nel pacchetto

Il sito è **una pagina unica** divisa in sezioni, che si legge scorrendo: apertura con la foto del campo, Chi sono, La mia storia, Come coltivo e distillo, L'olio (con l'idrolato), Contatto. Il menu in alto porta direttamente alle sezioni. L'**informativa privacy** è nella stessa pagina: resta nascosta e compare cliccando «Privacy» nel piè di pagina.

Il pacchetto contiene il sito in **due forme**:

- **`sorgenti/`**: i file **da modificare**, normali e leggibili.
- **`sito/`**: la cartella **da pubblicare**. La crea il programma `scripts/sito.py` partendo da `sorgenti/` (comando `genera`, vedi 2.8). **Non si modifica mai a mano:** viene riscritta ogni volta.

| Elemento | Cos'è | Va pubblicato? |
|---|---|---|
| `sito/index.html` | **Tutto il sito in un solo file**: testi, informativa privacy, stile, carattere tipografico, animazioni e foto. | **Sì** |
| `sito/robots.txt`, `sito/sitemap.xml` | Indicazioni per i motori di ricerca. | Sì |
| `sito/og-image.jpg` | L'immagine che compare quando il link del sito viene condiviso (social, WhatsApp). | Sì |
| `sito/favicon.svg` | L'icona del sito (è anche già dentro `index.html`). | Sì |
| `sito/_headers`, `sito/_redirects` | Impostazioni di sicurezza e redirect per Cloudflare Pages e Netlify. | Sì, insieme al resto di `sito/` |
| `sito/vercel.json` | Le stesse impostazioni per Vercel. | Sì, insieme al resto di `sito/` |
| `sito/.htaccess` | Le stesse impostazioni per gli hosting tradizionali (Apache). È un file nascosto. | Sì, insieme al resto di `sito/` |
| `sorgenti/` | I file da modificare: la pagina (`index.html`), il foglio di stile, le animazioni, il carattere tipografico, le foto. | No |
| `scripts/sito.py` | Il programma che crea `sito/`, inserisce il dominio, controlla il pacchetto e mostra l'anteprima (vedi 2.5). | No |
| `.github/workflows/pubblica-github-pages.yml` | Istruzioni per pubblicare su GitHub Pages (vedi 3.2). Le usa GitHub, non vanno caricate sul sito. | No |
| `GUIDA-MESSA-IN-PRODUZIONE.md` | Questa guida. | No |
| `README.md` | Presentazione del pacchetto. | No |
| `THIRD-PARTY-NOTICES.md` | Licenze dei componenti di terze parti (vedi punto 11). | No |
| `docs/modifiche-testi-one-page.md` | Elenco dei testi tolti o spostati per passare alla pagina unica, da far approvare alla titolare (vedi 2.1). | No |
| `docs/verifica-sicurezza-e-privacy.md` | Riepilogo delle verifiche di sicurezza e privacy fatte prima della consegna. | No |
| `docs/progettazione/` | Brief, design system e istruzioni pronte per chi modificherà il sito, anche con un assistente AI. | No |
| `AGENTS.md`, `CLAUDE.md` | Regole che un assistente AI di programmazione legge da solo quando lavora su questo progetto. | No |
| `.gitignore`, `.gitattributes` | Servono solo se il pacchetto viene messo su Git (vedi 3.1 e 3.2). | No |

**`sito/index.html` è autosufficiente.** Contiene tutto quello che serve per mostrare il sito e non scarica nulla da altri server. Per questo:

- si può **aprire con un doppio clic** per vedere il sito sul computer, senza installare nulla;
- si può **mandare alla titolare** (per esempio via email o WhatsApp) perché lo veda dal telefono prima della pubblicazione. Alcune app del telefono mostrano un'anteprima semplificata, per esempio senza animazioni: il contenuto resta comunque tutto leggibile, e aprendo il file nel browser si vede come sarà online.

Accanto a `index.html`, in `sito/`, ci sono solo i file per motori di ricerca, social e hosting elencati sopra.

**Il sito è statico.** Niente database, niente pannello di amministrazione, niente da installare sul server: i file di `sito/` si caricano così come sono. L'unico programma serve sul **tuo** computer, per preparare `sito/` dopo ogni modifica: è `scripts/sito.py` e richiede Python 3 (vedi 2.5). Il sito **non usa cookie** e non carica nulla da servizi esterni.

**Conviene pubblicare il sito alla radice di un dominio**, cioè su `https://www.tuodominio.it/` e non su `https://www.tuodominio.it/oasi/`: i motori di ricerca cercano `robots.txt` solo lì e i redirect dai vecchi indirizzi (vedi 3, «Regole valide per tutti») funzionano solo lì. La pagina in sé funziona ovunque, anche aperta con un doppio clic.

---

## 2. Prima di pubblicare: checklist

Segui i passi nell'ordine e spunta ogni voce.

- [ ] 2.1 Nuova impaginazione approvata dalla titolare (`docs/modifiche-testi-one-page.md`)
- [ ] 2.2 Decisioni da prendere (anche con il commercialista)
- [ ] 2.3 Dominio acquistato e intestato all'attività
- [ ] 2.4 Hosting scelto, con un account intestato all'attività
- [ ] 2.5 Python 3 installato e terminale aperto nella cartella del pacchetto
- [ ] 2.6 Tutti i segnaposto `[DA COMPILARE: ...]` compilati o eliminati, in `sorgenti/index.html`
- [ ] 2.7 Dominio definitivo inserito (comando `dominio`)
- [ ] 2.8 Cartella `sito/` generata (comando `genera`)
- [ ] 2.9 Controllo finale superato (comando `controlla`: «RISULTATO: OK»)
- [ ] 2.10 Sito provato sul computer (comando `anteprima`, oppure doppio clic su `sito/index.html`)

> **Regola d'oro:** ogni volta che cambi qualcosa in `sorgenti/` (un dato, un testo, una foto, il dominio), rilancia **`genera`** e poi **`controlla`**. Se non lo fai, `sito/` resta alla versione precedente e `controlla` lo segnala.

### 2.1 Far approvare la nuova impaginazione

Il sito, prima diviso in più pagine, è diventato una pagina unica. **Nessun testo è stato riscritto**, ma alcuni testi sono stati tolti perché diventati doppioni (per esempio i link «Leggi la storia →») o spostati, ed è stato aggiunto il link «← Torna al sito» nell'informativa.

L'elenco completo, con il prima e il dopo, è in **`docs/modifiche-testi-one-page.md`**. Va letto e **approvato dalla titolare prima della pubblicazione**: per ogni punto c'è una casella «va bene» o «da cambiare». Per farle vedere il risultato basta mandarle `sito/index.html` (vedi punto 1).

Se la titolare chiede di cambiare qualcosa, la modifica si fa in `sorgenti/index.html` (vedi 6.2) e poi si rilancia `genera`.

### 2.2 Decisioni da prendere prima di tutto

1. **Dominio:** quale nome (es. `oasiviola.it`) e se usare la versione con `www` o senza. Ne serve una sola principale: l'altra la reindirizzerà l'hosting.
2. **Hosting:** quale servizio usare (vedi 2.4).
3. **Email di contatto per la privacy e le note legali:** è obbligatoria fin dal primo giorno, anche se Instagram resta il canale principale. Una casella dedicata va benissimo. Compare nel piè di pagina e nell'informativa, quindi chi scrive lì va gestito come descritto nell'informativa (sezione 5). Il fornitore della casella va indicato nell'informativa (vedi 2.4, «Anche per l'email»).
4. **Dati fiscali dell'attività:** partita IVA, eventuale numero REA, inquadramento dell'attività. Da chiarire con il commercialista (vedi punto 7).

### 2.3 Scegliere e acquistare il dominio

- Acquista il dominio da un registrar, cioè una società che vende domini. Molti hosting lo vendono insieme al servizio. Il costo è indicativamente di 10-15 € l'anno.
- **Intesta il dominio alla titolare** e usa un'email che controlli tu.
- Attiva il **rinnovo automatico**: se il dominio scade, il sito sparisce e il nome può essere comprato da altri.
- Proteggi l'account del registrar con una password robusta e con l'**autenticazione a due fattori**.

### 2.4 Scegliere l'hosting

Il sito funziona su qualsiasi hosting di siti statici. Queste sono le strade previste dal pacchetto, **in ordine di preferenza**. Le condizioni dei piani cambiano spesso: quelle riportate qui vanno sempre **verificate sulle condizioni aggiornate del piano** prima di scegliere.

| Hosting | Come si pubblica | Impostazioni di sicurezza e redirect | Condizioni (da verificare) |
|---|---|---|---|
| **1. Cloudflare Pages** (consigliato) | Caricando la cartella `sito` nel pannello, oppure da Git | Sì: file `_headers` e `_redirects` | Il piano gratuito si può usare anche per un'attività e ha banda illimitata. |
| **2. GitHub Pages** | Da un repository GitHub, con il comando manuale già pronto | **No**: restano solo la protezione scritta nella pagina e l'HTTPS di GitHub; niente redirect | Il piano gratuito richiede un repository **pubblico**. I termini di GitHub escludono l'uso come hosting per gestire un'attività commerciale online: per un sito vetrina è una zona grigia, da valutare. |
| **3. Vercel** | Da Git o da riga di comando | Sì: file `vercel.json` | Il piano gratuito «Hobby» è riservato per contratto all'uso personale non commerciale: per un'attività serve il piano Pro, a pagamento. |
| **4. Netlify** | Trascinando la cartella `sito` nel pannello, oppure da Git | Sì: file `_headers` e `_redirects` | Alternativa simile a Cloudflare Pages. |
| **5. Hosting tradizionale** (FTP, server Apache) | Caricando i file via FTP | Sì: file `.htaccess` | Spesso è un'azienda italiana o europea: semplifica la privacy (vedi sotto). |

Prima di scegliere, verifica tre cose:

1. **Uso commerciale consentito.** Alcuni piani gratuiti sono riservati a progetti personali (vedi la tabella). Leggi le condizioni aggiornate del piano che scegli.
2. **Dove stanno i dati.** Cloudflare, GitHub, Vercel e Netlify sono società statunitensi. Con un hosting che ha sede e server nell'Unione europea (Spazio Economico Europeo) la parte privacy sui trasferimenti di dati è più semplice. Questa scelta decide cosa scrivere nella sezione 7 dell'informativa (vedi 2.6).
3. **Accordo sul trattamento dei dati (DPA).** L'hosting registra gli indirizzi IP dei visitatori, che sono dati personali. Scarica e conserva il DPA del fornitore: spesso è incluso nei termini di servizio; per i piani gratuiti verifica che sia previsto. Annota denominazione e sede del fornitore e per quanto tempo conserva i log: servono per l'informativa.
   - **Se il DPA non c'è**, o se il fornitore dichiara di usare i log dei visitatori anche per finalità proprie (per esempio la sicurezza del servizio o obblighi di legge), per quei dati il fornitore è almeno in parte un **titolare autonomo**, non un responsabile: la frase dell'informativa che lo descrive come responsabile del trattamento va cambiata (vedi 2.6, riga 335) e il testo va fatto verificare al consulente.
   - È il caso da controllare con **GitHub Pages**: la documentazione di GitHub indica che l'indirizzo IP di chi visita un sito Pages viene registrato e conservato per motivi di sicurezza, e per un account gratuito un DPA non è scontato. Verifica le condizioni attuali. Anche per questo conviene preferire Cloudflare Pages, Netlify o un hosting europeo con DPA.

**Anche per l'email.** Il fornitore della casella email scelta al punto 2.2 (es. il servizio di posta dell'hosting o del registrar, Google Workspace, Microsoft 365) tratta per tuo conto i messaggi di chi ti scrive. Anche di lui scarica e conserva il DPA e annota denominazione, sede e se i dati restano nell'Unione europea: servono per le sezioni 6 e 7 dell'informativa. Le caselle gratuite per uso personale spesso non prevedono un DPA: per un'attività conviene una casella professionale, **da verificare con il consulente**.

Apri gli account **a nome dell'attività**, con autenticazione a due fattori.

### 2.5 Python 3 e il programma `scripts/sito.py`

Per preparare la cartella `sito/` serve **Python 3**, versione **3.8 o successiva**: è gratuito e non serve installare nient'altro.

**Installare Python**

- **Windows:** scarica Python da [python.org/downloads](https://www.python.org/downloads/) e installalo, oppure cerca «Python» nel Microsoft Store. Se l'installazione propone la casella «Add python.exe to PATH», spuntala. Su Windows il comando si chiama di solito **`py`**; se `py` non funziona, prova `python`.
- **macOS:** apri il Terminale (Applicazioni → Utility → Terminale) e scrivi `python3 --version`. Se il Mac propone di installare gli «strumenti per sviluppatori da riga di comando», accetta: contengono Python 3. In alternativa scaricalo da [python.org/downloads](https://www.python.org/downloads/).
- **Linux:** di solito è già installato.

Per controllare: `python3 --version` (su Windows `py --version`) deve rispondere con `Python 3.` seguito dal numero di versione.

**Aprire il terminale nella cartella del pacchetto**

Tutti i comandi vanno scritti nel terminale **aperto nella cartella del pacchetto** (quella che contiene `README.md`, `sorgenti/`, `sito/` e `scripts/`).

- **Con Visual Studio Code** (l'editor consigliato al punto 2.6): *File → Apri cartella…* e scegli la cartella del pacchetto, poi *Terminale → Nuovo terminale*. Il terminale si apre già nella cartella giusta, su Windows, Mac e Linux.
- **Windows, senza VS Code:** apri la cartella del pacchetto in Esplora file, clicca sulla barra dell'indirizzo, scrivi `cmd` e premi Invio.
- **Mac, senza VS Code:** apri il Terminale, scrivi `cd ` (con lo spazio finale), trascina la cartella del pacchetto nella finestra e premi Invio.

**I quattro comandi**

| Comando (su Windows: `py` al posto di `python3`) | Cosa fa | Quando |
|---|---|---|
| `python3 scripts/sito.py dominio https://www.tuodominio.it` | Scrive il dominio definitivo nelle sorgenti. | Una volta, quando hai il dominio (2.7). |
| `python3 scripts/sito.py genera` | Crea (o ricrea) la cartella `sito/` dalle sorgenti e mostra quanto pesano pagina e foto. | **Dopo ogni modifica** alle sorgenti (2.8). |
| `python3 scripts/sito.py controlla` | Controlla che `sito/` sia pronta da pubblicare ed elenca cosa sistemare. | Prima di ogni pubblicazione (2.9). |
| `python3 scripts/sito.py anteprima` | Mostra il sito nel browser su `http://localhost:8000`. | Per provare il sito (2.10). |

Scritto senza nessun comando (`python3 scripts/sito.py`), il programma mostra queste istruzioni in breve.

### 2.6 Compilare i segnaposto `[DA COMPILARE: ...]`

Nel sito ci sono **30 segnaposto** con la scritta `[DA COMPILARE: ...]`, **tutti nel file `sorgenti/index.html`**: 5 nella riga legale del piè di pagina e 25 nell'informativa privacy. Ognuno spiega tra le parentesi cosa scrivere. Vanno sostituiti tutti, **parentesi quadre comprese**, con il dato vero, oppure eliminati quando la nota lo dice. Poi va lanciato `genera`.

#### Come modificare il file

- Usa un **editor di testo per programmatori**, gratuito: [Visual Studio Code](https://code.visualstudio.com) su Windows e Mac, oppure Notepad++ su Windows. **Non usare Word**, Pages o TextEdit in modalità testo formattato: rovinano i file.
- Modifica **`sorgenti/index.html`**, **mai** `sito/index.html`: quest'ultimo viene riscritto a ogni `genera` e le modifiche andrebbero perse.
- Cambia solo il testo, **non i simboli tra `<` e `>`**: quelli sono i comandi della pagina.
- Nel file trovi codici come `&rsquo;` (apostrofo tipografico ’), `&laquo;` e `&raquo;` (virgolette « »). Lasciali come sono. Nel testo nuovo puoi scrivere normalmente, anche con le lettere accentate.
- Salva sempre in formato **UTF-8**, che è l'impostazione predefinita di questi editor.

**Trova e sostituisci.** Alcuni dati compaiono più volte: per esempio `[DA COMPILARE: indirizzo email]` è nel piè di pagina e due volte nell'informativa.

- **Visual Studio Code:** apri `sorgenti/index.html`, poi *Modifica → Sostituisci* (`Ctrl+H`, su Mac `Cmd+Alt+F`). Nel primo campo incolla il testo da cercare, nel secondo il testo nuovo, lascia **spento** il pulsante `.*` (espressioni regolari) e premi «Sostituisci tutto». Poi salva.
- **Notepad++:** *Cerca → Sostituisci…* (`Ctrl+H`), modalità di ricerca **Normale**, poi «Sostituisci tutto».

Il modo più sicuro per non sbagliare è **copiare il segnaposto da questa guida**, parentesi comprese, e incollarlo nel campo di ricerca.

I numeri di riga indicati sotto sono quelli del file come lo ricevi e cambiano man mano che lo modifichi. Non serve ricordarli: **`controlla` elenca ogni volta i segnaposto rimasti con il numero di riga aggiornato** di `sorgenti/index.html` (vedi 2.9).

#### A) Riga legale nel piè di pagina: 5 segnaposto (riga 282)

| Segnaposto (da copiare) | Cosa scrivere |
|---|---|
| `[DA COMPILARE: nome e cognome della titolare o ditta]` | Nome e cognome della titolare, oppure il nome della ditta come risulta al Registro imprese. |
| `[DA COMPILARE: indirizzo della sede]` | Indirizzo della sede o del domicilio dell'attività (via, numero civico, CAP, comune, provincia). |
| `[DA COMPILARE: partita IVA]` | Numero di partita IVA. Se la titolare non ce l'ha, chiedi al commercialista cosa indicare. Per togliere la voce, cerca ` · P.IVA [DA COMPILARE: partita IVA]` e sostituiscilo con niente. |
| `[DA COMPILARE: numero REA, oppure eliminare questa voce se non iscritta]` | Numero REA, cioè l'iscrizione al Registro imprese, se c'è. Se non c'è, cerca ` · REA [DA COMPILARE: numero REA, oppure eliminare questa voce se non iscritta]` e sostituiscilo con niente. |
| `[DA COMPILARE: indirizzo email]` | L'email di contatto scelta al punto 2.2. Lo stesso segnaposto compare anche due volte nell'informativa (righe 318 e 435): con «Sostituisci tutto» li compili tutti e 3. |

Esempio di risultato, con dati inventati: *Oasi Viola di Nome Cognome · Sede: Via Esempio 1, 00000 Comune (XX) · P.IVA 00000000000 · Email: info@tuodominio.it · Privacy*

#### B) Informativa privacy: 25 segnaposto

L'informativa è la parte finale di `sorgenti/index.html`, dalla riga che contiene `id="privacy"`. Per ritrovare un punto, cerca con `Ctrl+F` la scritta `DA COMPILARE` e passa da un risultato al successivo con Invio, oppure usa i numeri di riga che `controlla` stampa per ogni segnaposto (vedi 2.9). La colonna «Segnaposto» qui sotto ne riassume il contenuto ma non è il testo esatto: nel file gli apostrofi sono scritti come `&rsquo;` (per esempio `dell&rsquo;ultimo aggiornamento`), quindi cercando le parole con l'apostrofo digitato da tastiera non si trova nulla. Se hai già compilato l'email con «Sostituisci tutto», i 2 segnaposto «indirizzo email» delle righe 318 e 435 sono già a posto.

| Riga | Sezione | Segnaposto | Cosa scrivere o fare |
|---|---|---|---|
| 299 | In alto | data dell'ultimo aggiornamento | La data in cui pubblichi l'informativa, es. «1 dicembre 2026». Va aggiornata a ogni modifica dell'informativa. |
| 314 | 1. Titolare | nome e cognome della titolare oppure denominazione della ditta | Come nel piè di pagina. |
| 316 | 1. Titolare | indirizzo completo | Indirizzo della sede o del domicilio. |
| 317 | 1. Titolare | partita IVA oppure, se assente, codice fiscale | Partita IVA; se non c'è, il codice fiscale. |
| 318 | 1. Titolare | indirizzo email | Email per le richieste privacy. |
| 333 | 2. Dati di navigazione | periodo di conservazione dei log | Per quanto tempo l'hosting conserva i log: lo trovi nella documentazione o nel DPA del fornitore. |
| 335 | 2. Dati di navigazione | denominazione e sede del fornitore di hosting | Ragione sociale e indirizzo del fornitore di hosting, come nel contratto o nel DPA. **Se il fornitore non offre un DPA o dichiara di trattare i log dei visitatori anche per finalità proprie** (vedi 2.4, punto 3; è il caso da verificare con GitHub Pages), la frase «che agisce come responsabile del trattamento per conto del Titolare (art. 28 GDPR), sulla base di un accordo sul trattamento dei dati» non è corretta: sostituiscila con una formula da titolare autonomo, ad esempio «che tratta questi dati anche come titolare autonomo, secondo la propria informativa privacy», aggiungendo il link all'informativa del fornitore; adegua allo stesso modo, nella sezione 6, la voce «Fornitore di hosting del Sito: responsabile del trattamento». Il testo va fatto verificare al consulente. |
| 347 | 3. Cookie | paragrafo sui cookie tecnici dell'hosting | **Elimina l'intero paragrafo**, da `<p>[DA COMPILARE: solo se...` fino a `</p>`. Dopo la pubblicazione fai il controllo del punto 4.5: se compaiono cookie, aggiungi un paragrafo che li descrive (nome, chi li imposta, a cosa servono, durata). |
| 360 | 5. Contatti e ordini | numero di telefono per il corriere | Se chiedi il telefono per la spedizione, scrivi «numero di telefono per il corriere». Altrimenti elimina la voce, compresa la virgola che la segue. |
| 360 | 5. Contatti e ordini | modalità di pagamento accettate | Es. «bonifico bancario». |
| 385 | 5. Per quanto tempo | conversazioni ed email non legate a ordini | Per quanto tempo tieni le chat e le email che non hanno portato a un ordine, es. «fino a 12 mesi dall'ultimo messaggio». |
| 387 | 5. Per quanto tempo | dati degli ordini | Per quanto tempo tieni i dati degli ordini, es. «26 mesi dalla consegna». Da decidere, eventualmente con il consulente. |
| 394 | 5. Il ruolo di Meta | nota sulle statistiche Instagram | Secondo il punto 8 @oasi.viola ha una categoria professionale: **di norma il paragrafo va tenuto**. Elimina solo la nota tra parentesi quadre e aggiungi alla fine del paragrafo una frase con un **link**, come gli altri dell'informativa, ad esempio: `Il contenuto essenziale dell'accordo tra il Titolare e Meta è disponibile nel <a href="https://…" target="_blank" rel="noopener">documento di Meta sulla contitolarità</a>.` mettendo l'indirizzo della pagina di Meta al posto di `https://…`, tra le virgolette. Non incollare l'indirizzo come testo semplice: un indirizzo lungo si legge male, soprattutto sul telefono. La frase e il testo del link sono una proposta, da far approvare. Il documento si trova nel centro privacy o nelle condizioni di Meta, cercando «Page Insights Controller Addendum» o «Informazioni sui dati di Insights». Verifica con il consulente che copra anche gli account professionali Instagram. Solo se l'account è **personale** (senza statistiche): elimina l'intero paragrafo e togli anche, nella sezione 6, la parentesi «(contitolare limitatamente alle eventuali statistiche Insights)». |
| 400 | 6. Destinatari | nome e sede del fornitore della casella email | Ragione sociale e indirizzo del fornitore della casella email scelta al punto 2.2 (vedi 2.4, «Anche per l'email»). |
| 402 | 6. Destinatari | nome dei corrieri utilizzati | Es. «Poste Italiane». |
| 403 | 6. Destinatari | banca o servizio di pagamento | Es. il nome della banca. |
| 404 | 6. Destinatari | commercialista: nome o studio | Nome o studio del commercialista. |
| 404 | 6. Destinatari | commercialista: ruolo privacy | Scrivi «responsabile del trattamento» oppure «titolare autonomo», secondo l'incarico. Chiedilo al commercialista o al consulente. |
| 410 | 7. Trasferimenti fuori UE | nota «tenere solo l'opzione corretta tra A e B» (hosting) | Elimina la nota e l'opzione sbagliata, e davanti alla frase che tieni togli anche la scritta «Opzione A:» o «Opzione B:» (da `<em>` a `</em>` compreso). **Opzione A:** hosting con server nell'UE e nessun accesso dall'estero. **Opzione B:** fornitore statunitense o con accesso dagli USA (es. Cloudflare, GitHub, Vercel, Netlify). |
| 413 | 7. Opzione B (hosting) | nome | Nome del fornitore di hosting (solo se tieni l'opzione B). |
| 413 | 7. Opzione B (hosting) | quale delle due basi si applica | Controlla se il fornitore è nell'elenco ufficiale del Data Privacy Framework (www.dataprivacyframework.gov). Se c'è, tieni la frase sul «Data Privacy Framework»; se non c'è, tieni quella sulle «clausole contrattuali tipo». Poi elimina la nota. |
| 415 | 7. Email | nota «tenere solo l'opzione corretta tra A e B» (email) | Come per l'hosting, ma per il fornitore della casella email. **Opzione A:** server nell'UE e nessun accesso dall'estero. **Opzione B:** fornitore statunitense o con accesso dagli USA. Elimina la nota e l'opzione sbagliata, e togli anche la scritta «Opzione A:» o «Opzione B:» (da `<em>` a `</em>` compreso) davanti alla frase che tieni. |
| 418 | 7. Opzione B (email) | quale delle due basi si applica | Come per l'hosting (riga 413), controllando il fornitore della casella email. Poi elimina la nota. |
| 435 | 9. I tuoi diritti | indirizzo email | Email per le richieste privacy, la stessa della sezione 1. |
| 439 | 10. Sicurezza | breve descrizione delle misure | Come proteggi i dati degli ordini, es. «telefono e account protetti da password e autenticazione a due fattori, accesso riservato alla titolare». |

Il testo dell'informativa è una **bozza ragionata, non un parere legale**: prima di pubblicarla falla rileggere a un consulente privacy o al commercialista.

### 2.7 Inserire il dominio definitivo

Nelle sorgenti c'è un dominio di prova, `https://il-tuo-dominio.example`, ripetuto **12 volte in 3 file**: 10 in `sorgenti/index.html` (indirizzi per Google e per i social, dati strutturati e la prima frase dell'informativa), 1 in `robots.txt` e 1 in `sitemap.xml`. Va sostituito con il dominio **principale** scelto al punto 2.2, quello che deve restare nella barra degli indirizzi (con o senza `www`).

Nel terminale aperto nella cartella del pacchetto (vedi 2.5):

```sh
python3 scripts/sito.py dominio https://www.tuodominio.it
```

(su Windows: `py scripts/sito.py dominio https://www.tuodominio.it`)

- Scrivi il dominio con `https://` e senza percorsi; la barra finale viene tolta da sola.
- Il programma risponde con le sostituzioni fatte (10, 1 e 1) e ricorda di lanciare `genera`.
- Se lo rilanci con lo stesso dominio risponde «niente da fare». Se ti sei sbagliato, rilancialo con il dominio giusto: sostituisce quello inserito prima.
- Indirizzi che iniziano con `http://` o che contengono un percorso (es. `/oasi`) vengono rifiutati.

### 2.8 Generare il sito

```sh
python3 scripts/sito.py genera
```

Il programma ricrea `sito/` da `sorgenti/` e mostra un riepilogo: il peso di `index.html` e delle sue parti (foto, caratteri, script, stile), i file accanto e il peso delle foto rispetto al limite previsto (vedi punto 9). Se compare una riga che inizia con `ATTENZIONE`, le foto sono troppo pesanti (vedi 6.3).

Se le sorgenti contengono qualcosa che il sito non può includere (per esempio una foto presa da un altro sito, o un file che manca), il programma scrive `ERRORE:` con il file e la riga, e lascia `sito/` com'era.

**Va rilanciato dopo ogni modifica alle sorgenti.**

### 2.9 Controllo finale

```sh
python3 scripts/sito.py controlla
```

Il programma controlla:

- che in `sorgenti/index.html` non ci siano stili o script scritti dentro la pagina, che le impostazioni di sicurezza bloccherebbero;
- che il sito si generi senza errori e che **`sito/` corrisponda esattamente alle sorgenti**: se hai modificato le sorgenti senza rilanciare `genera`, o se qualcuno ha toccato a mano un file in `sito/`, lo segnala;
- che ci siano tutti i file essenziali in `sito/`;
- che non sia rimasto nessun `[DA COMPILARE` e nemmeno il dominio di prova, elencando le righe da sistemare in `sorgenti/`;
- che la protezione di sicurezza della pagina (CSP) corrisponda allo script e allo stile incorporati;
- il peso delle foto (solo un avviso);
- che non ci sia una cartella `.git` dentro `sito/`.

Si pubblica solo quando l'ultima riga dice **«RISULTATO: OK. La cartella sito/ e' pronta da pubblicare.»** Se dice «RISULTATO: NON PRONTO», correggi quanto elencato, rilancia `genera` se hai cambiato le sorgenti, e rilancia `controlla`.

Un messaggio `ATTENZIONE` su un file nascosto, come `.DS_Store` o la cartella `.vercel`, è solo un avviso, non un errore: questi file non servono al sito e non vengono pubblicati dagli hosting. Se ti dà fastidio, cancellali.

### 2.10 Provare il sito sul tuo computer

Due modi:

- **Doppio clic su `sito/index.html`.** Il sito si apre nel browser con grafica, foto e animazioni. È il modo più semplice, anche per mandarlo alla titolare.
- **Con l'anteprima del programma**, che mostra il sito come lo vedrà il visitatore, con le stesse impostazioni di sicurezza e gli stessi redirect dell'hosting:

  ```sh
  python3 scripts/sito.py anteprima
  ```

  Poi apri `http://localhost:8000` nel browser. Per fermarla, premi `Ctrl+C` nel terminale. Se la porta 8000 è occupata, aggiungi per esempio `--porta 8001` e apri `http://localhost:8001`.

**Per il tecnico:** `python3 scripts/sito.py anteprima sorgenti` mostra invece i file di `sorgenti/` così come sono, utile mentre si lavora su stile e animazioni. Il file `sorgenti/index.html` aperto con un doppio clic appare **senza grafica**, perché i suoi collegamenti partono dalla radice del sito: è normale. L'aspetto finale va sempre controllato su `sito/`, dopo `genera`.

---

## 3. Pubblicare il sito

Regole valide per tutti gli hosting:

- Si pubblica **il contenuto della cartella `sito/`**: in cima allo spazio pubblicato deve esserci direttamente `index.html`, non una cartella `sito`.
- Prima di ogni pubblicazione: `genera` e poi `controlla`, con «RISULTATO: OK».
- **Non serve nessun comando di build** o di compilazione sull'hosting: `sito/` è già pronta. Se il pannello lo chiede, lascia il campo vuoto.
- Non pubblicare mai la cartella del pacchetto intero, né `sorgenti/`.
- **Vecchi indirizzi.** Prima il sito aveva pagine separate. Chi apre un vecchio indirizzo viene portato alla sezione giusta con un redirect permanente: `/storia/` → `/#storia`, `/metodo/` → `/#metodo`, `/olio/` → `/#olio`, `/privacy/` → `/#privacy`. È previsto su Cloudflare Pages, Netlify (file `_redirects`), Vercel (`vercel.json`) e Apache (`.htaccess`), ma sugli hosting reali va verificato dopo la pubblicazione (punto 4.2); **non** funziona su GitHub Pages. Il browser scorre fino alla sezione solo quando la pagina è arrivata tutta: su una connessione lenta si vede prima l'apertura del sito e, qualche secondo dopo, la pagina scende da sola alla sezione.
- **Pagina inesistente.** Il sito non ha una pagina «non trovata» propria. Su Vercel, GitHub Pages e Apache compare la pagina di errore dell'hosting; Cloudflare Pages, se manca una pagina di errore, mostra la pagina principale.

I nomi di menu e pulsanti dei pannelli cambiano spesso. Se non trovi esattamente le voci indicate, cerca quelle con un significato simile.

### 3.1 Cloudflare Pages (consigliato)

I file usati sono `sito/_headers` (impostazioni di sicurezza) e `sito/_redirects` (vecchi indirizzi), letti automaticamente. Verifica le condizioni aggiornate del piano: oggi il piano gratuito si può usare anche per un'attività e ha banda illimitata.

**Strada A: caricamento diretto** (la più semplice)

1. Crea un account Cloudflare intestato all'attività.
2. Dal pannello: *Workers & Pages → Create*, poi la scheda o il collegamento *Pages* e l'opzione per caricare file (*Upload assets*, «Direct Upload»).
3. Dai un nome al progetto. Poi **trascina la cartella `sito`**, oppure carica uno zip con il **contenuto** di `sito/`: dentro lo zip `index.html` deve stare in cima, non in una sottocartella.
4. Premi *Deploy*. Il sito è online su un indirizzo provvisorio `….pages.dev`.
5. Per pubblicare una nuova versione (dopo `genera` e `controlla`): dal progetto, *Create new deployment*, e carica di nuovo la cartella.

Come creare lo zip del contenuto di `sito/`:

- **Windows:** apri la cartella `sito`, seleziona tutto (`Ctrl+A`), poi tasto destro → *Invia a → Cartella compressa*.
- **Mac:** apri la cartella `sito`, seleziona tutto (`Cmd+A`), poi tasto destro → *Comprimi*.
- **Attenzione:** su Windows e su Mac lo zip viene creato **dentro** la cartella `sito`. Spostalo fuori, per esempio sulla Scrivania, prima di caricarlo, e non lasciarlo in `sito/`: altrimenti, la volta dopo, verrebbe pubblicato insieme al sito e `controlla` lo segnalerebbe come file in più. Se puoi, trascina direttamente la cartella `sito` invece di caricare uno zip.
- **Terminale**, dalla cartella del pacchetto:

  ```sh
  cd sito && zip -r ../sito-da-caricare.zip .
  ```

  Lo zip viene creato nella cartella del pacchetto. Con `cd ..` torni alla cartella del pacchetto.

**Strada B: da Git** (ogni modifica caricata su Git ripubblica il sito da sola)

1. Carica **l'intero pacchetto**, compresa la cartella `sito/` già generata, in un repository Git **privato** (GitHub o GitLab) dell'attività. I file `.gitignore` e `.gitattributes` sono già pronti.
2. In Cloudflare: *Workers & Pages → Create → Pages → Connect to Git* e scegli il repository.
3. Nelle impostazioni di build:
   - **Framework preset:** `None`;
   - **Build command:** vuoto;
   - **Build output directory:** `sito`.
4. Premi *Save and Deploy*.

Con Git l'hosting pubblica la `sito/` che trova nel repository: prima di caricare una modifica rilancia **sempre** `genera` e `controlla` sul tuo computer, e carica insieme sorgenti e `sito/`.

**Dominio senza `www`:** di solito Cloudflare chiede di affidargli la gestione del dominio (cambio dei nameserver). Il pannello lo spiega passo per passo; prima controlla che i record della posta (MX, TXT) vengano ricopiati (vedi 3.7, punto 6).

### 3.2 GitHub Pages

Verifica le condizioni aggiornate di GitHub:

- il piano gratuito pubblica il sito solo da un repository **pubblico**: tutto il pacchetto diventa leggibile da chiunque, comprese questa guida e le note in `docs/`. Non contiene segreti, ma valuta se ti va bene;
- i termini di GitHub escludono l'uso di GitHub Pages come hosting per gestire un'attività commerciale online: per un sito vetrina come questo è una **zona grigia, da valutare**;
- GitHub Pages **non legge** `_headers`, `_redirects`, `vercel.json` e `.htaccess`. Restano attive la protezione scritta dentro la pagina (la Content-Security-Policy) e l'HTTPS di GitHub; mancano gli altri header di sicurezza (vedi 3.6) e **i redirect dai vecchi indirizzi**: `/storia/` e gli altri mostrano la pagina di errore di GitHub.

Come si pubblica (il pacchetto contiene già il file `.github/workflows/pubblica-github-pages.yml`, che fa tutto da solo ma **parte solo a mano**):

1. Crea un account GitHub intestato all'attività, con autenticazione a due fattori.
2. Crea un repository **pubblico** e caricaci **l'intero pacchetto**, compresa la cartella `sito/` già generata e la cartella nascosta `.github/`.
3. Nel repository: *Settings → Pages → Build and deployment → Source:* **GitHub Actions**.
4. Scheda *Actions* → «Pubblica su GitHub Pages» → *Run workflow*.
5. Il workflow prima esegue `controlla`: se restano dati da compilare, il dominio di prova o una `sito/` non rigenerata, **si ferma e non pubblica**. Se va tutto bene, pubblica la cartella `sito/` e mostra l'indirizzo del sito.
6. Per il dominio: *Settings → Pages → Custom domain*, poi imposta i record DNS indicati da GitHub e attiva *Enforce HTTPS*.
7. Per pubblicare una nuova versione: `genera` e `controlla` sul tuo computer, carica sorgenti e `sito/` aggiornate nel repository, poi di nuovo *Run workflow*.

**Per il tecnico:** sul sito pubblicato restano scaricabili come file normali `_headers`, `_redirects` e `vercel.json`: contengono solo impostazioni, niente di riservato. Le versioni delle action usate dal workflow vanno verificate alla prima esecuzione: se GitHub ne segnala una superata, aggiornala nel file.

### 3.3 Vercel

Il file usato è `sito/vercel.json` (impostazioni di sicurezza e redirect). Viene letto automaticamente solo se Vercel considera `sito` come cartella principale del progetto: per questo serve l'impostazione **Root Directory = `sito`**.

Verifica le condizioni aggiornate: il piano gratuito «Hobby» è riservato per contratto all'uso personale non commerciale. **Per un'attività serve il piano Pro**, a pagamento.

**Strada A: da Git** (ogni modifica caricata su Git ripubblica il sito da sola)

1. Crea un account Vercel intestato all'attività, con un piano che consenta l'uso commerciale.
2. Carica **l'intero pacchetto**, compresa la cartella `sito/` già generata, in un repository Git **privato** (GitHub, GitLab o Bitbucket) dell'attività.
3. In Vercel: *Add New… → Project* e importa il repository.
4. Nelle impostazioni del progetto:
   - **Framework Preset:** `Other`;
   - **Root Directory:** `sito` (pulsante *Edit*, poi scegli la cartella `sito`);
   - **Build Command**, **Output Directory** e **Install Command:** vuoti, cioè nessun comando.
5. Premi *Deploy*. Vercel assegna un indirizzo provvisorio `….vercel.app`, utile per una prima prova.

Come per Cloudflare, Vercel pubblica la `sito/` presente nel repository: prima di caricare una modifica rilancia `genera` e `controlla`.

**Strada B: da riga di comando (per il tecnico)**

Serve Node.js (versione LTS) installato sul computer. Dalla cartella del pacchetto:

```sh
cd sito
npx vercel login
npx vercel
npx vercel --prod
```

- `npx vercel` pubblica una prima versione di prova. Alle domande:
  - scegli l'account dell'attività;
  - crea un **nuovo** progetto;
  - alla domanda sulla cartella del codice rispondi `./` (sei già dentro `sito`);
  - accetta le impostazioni proposte: nessun comando di build.
- `npx vercel --prod` pubblica il sito definitivo.

In questa strada **non** impostare Root Directory nel pannello: la cartella pubblicata è già `sito`. Il comando crea una cartella nascosta `sito/.vercel` con il collegamento al progetto. È normale: `genera` non la tocca e `controlla` la segnala solo come avviso.

### 3.4 Netlify

I file usati sono `sito/_headers` e `sito/_redirects`, letti automaticamente. Verifica le condizioni aggiornate del piano scelto.

1. Crea un account Netlify intestato all'attività e accedi.
2. Dal pannello: *Add new project* (o *Add new site*), poi *Deploy manually*.
3. **Trascina la cartella `sito`** nell'area indicata. Trascina la cartella stessa, non lo zip del pacchetto intero.
4. Dopo qualche secondo il sito è online su un indirizzo provvisorio `….netlify.app`.
5. Per pubblicare una nuova versione: apri il progetto nel pannello, poi la sezione *Deploys*, e trascina di nuovo la cartella `sito` aggiornata.

In alternativa, Netlify può collegarsi a un repository Git, come Cloudflare Pages. In quel caso imposta **Publish directory:** `sito` e lascia vuoto **Build command**.

### 3.5 Hosting tradizionale (FTP, server Apache)

Il file usato è `sito/.htaccess` (impostazioni di sicurezza, redirect dai vecchi indirizzi, compressione). È un file **nascosto**: su Mac, nel Finder, lo vedi premendo `Cmd + Maiusc + .`.

1. Dal pannello dell'hosting, **attiva il certificato HTTPS** per il dominio. Spesso si chiama «Let's Encrypt» ed è gratuito.
2. Collegati allo spazio web con un programma FTP o SFTP, ad esempio FileZilla (gratuito), usando i dati di accesso forniti dall'hosting.
3. In FileZilla attiva *Server → Forza visualizzazione file nascosti*, altrimenti `.htaccess` non si vede e non viene caricato.
4. Apri la cartella pubblica dell'hosting: di solito si chiama `public_html`, `httpdocs`, `www` o `htdocs`. Se contiene una pagina di benvenuto dell'hosting (`index.html`, `index.php` o simili), eliminala.
5. Carica **il contenuto** di `sito/`, non la cartella stessa. Alla fine, nella cartella pubblica devono esserci direttamente `index.html`, `.htaccess`, `og-image.jpg`, `robots.txt`, `sitemap.xml` e gli altri file.
6. Controlla che **`.htaccess` sia presente sul server**.
7. Apri il sito.
   - Se compare **«500 Internal Server Error»**, l'hosting non accetta una delle impostazioni. **Per il tecnico:** in `scripts/sito.py`, nel testo del file `.htaccess` (funzione `testo_htaccess`), metti un `#` all'inizio della riga `Options -Indexes`; poi `genera`, `controlla` e ricarica `.htaccess`. Non modificare a mano `sito/.htaccess`: verrebbe riscritto al prossimo `genera` e `controlla` lo segnalerebbe come diverso.
8. **Redirect a HTTPS.** Apri `http://tuodominio.it`, senza la «s».
   - Se l'indirizzo diventa da solo `https://`, sei a posto.
   - Altrimenti cerca nel pannello dell'hosting un'opzione come «Forza HTTPS» e attivala.
   - Se l'opzione non esiste, **per il tecnico:** in `scripts/sito.py`, funzione `testo_htaccess`, ci sono 5 righe già pronte ma disattivate, da `# <IfModule mod_rewrite.c>` a `# </IfModule>`, sotto il commento «Redirect forzato da HTTP a HTTPS». Togli `# ` all'inizio di ognuna (lascia i `%%` come sono: nel file generato diventano `%`), poi `genera`, `controlla` e ricarica `.htaccess`.
   - Fallo solo **dopo** aver attivato il certificato HTTPS. Se il browser dice «troppi reindirizzamenti», rimetti i `#` e rigenera.
   - Queste righe portano solo da `http` a `https`, non da `www` a senza `www` o viceversa: per quello vedi 3.7, punto 3.

I file `vercel.json`, `_headers` e `_redirects` su Apache non servono. Puoi caricarli o no: `.htaccess` li rende comunque non raggiungibili.

**Per il tecnico:** `.htaccess` funziona solo su server Apache o compatibili, come LiteSpeed. Le impostazioni di sicurezza richiedono `mod_headers`, i redirect `mod_rewrite`, la compressione `mod_deflate` e `mod_filter` (se mancano, quelle righe vengono ignorate). Su un server **nginx** il file viene ignorato: header e redirect vanno configurati dal pannello o chiesti all'assistenza dell'hosting, copiando i valori da `sito/_headers` e `sito/_redirects`.

### 3.6 Altri hosting

Su hosting che non permettono di impostare gli header di sicurezza (come GitHub Pages), il sito funziona lo stesso. Resta attiva la protezione inserita nella pagina (la Content-Security-Policy dentro `index.html`). Mancano invece:

- la forzatura di HTTPS nel browser (HSTS);
- la protezione contro l'inserimento del sito in pagine altrui (X-Frame-Options e frame-ancestors);
- gli altri header descritti al punto 10;
- i redirect dai vecchi indirizzi.

Per un sito come questo il rischio è basso, ma conviene una delle strade che leggono gli header (Cloudflare Pages, Vercel, Netlify, Apache).

### 3.7 Collegare il dominio e attivare HTTPS

1. Nel pannello dell'hosting cerca la sezione dedicata ai domini (*Domains*, *Custom domains* o simili) e aggiungi sia `tuodominio.it` sia `www.tuodominio.it`.
2. Il pannello ti dice quali **record DNS** impostare dal registrar: record A, CNAME, oppure il cambio dei nameserver. Copiali **esattamente** nel pannello DNS del registrar.
3. Imposta come principale la versione scelta al punto 2.2, cioè quella usata con il comando `dominio`, e fai reindirizzare l'altra a quella. Su Vercel e Netlify di solito si fa nella stessa sezione dei domini. Su Cloudflare, GitHub Pages e sugli hosting tradizionali cerca nel pannello voci come «redirect dominio», «reindirizzamento» o «alias»: se non le trovi, chiedi all'assistenza dell'hosting di reindirizzare l'altra versione al dominio principale.
4. L'attivazione richiede da pochi minuti a 24-48 ore.
5. **HTTPS:** su Cloudflare Pages, GitHub Pages, Vercel e Netlify il certificato si attiva da solo quando il dominio è collegato (su GitHub Pages attiva anche *Enforce HTTPS*). Sugli hosting tradizionali si attiva dal pannello (vedi 3.5).
6. Se hai, o vuoi, un'email sul dominio (es. `info@tuodominio.it`), **non cancellare** i record DNS di tipo MX o TXT già presenti: servono alla posta.

> **Attenzione all'impostazione HSTS.** Il sito dice ai browser di usare **solo HTTPS per un anno, anche su tutti i sottodomini** (`includeSubDomains`). È più sicuro. Però, se sul dominio esistono o esisteranno sottodomini che funzionano solo senza HTTPS (es. una webmail o un pannello del registrar senza certificato), quei sottodomini smetteranno di aprirsi per chi ha già visitato il sito.
>
> Se non sei sicuro, **prima di pubblicare** (per il tecnico): in `scripts/sito.py`, nell'elenco `HEADER_FISSI`, cambia la riga `"Strict-Transport-Security": "max-age=31536000; includeSubDomains",` in `"Strict-Transport-Security": "max-age=31536000",`, poi `genera` e `controlla`. Il cambiamento finisce da solo in `_headers`, `vercel.json` e `.htaccess`. Una volta pubblicata, l'impostazione resta memorizzata nei browser dei visitatori fino a un anno.

---

## 4. Dopo la pubblicazione

- [ ] **4.1 Giro della pagina.** Apri il sito da computer e da telefono. Controlla che:
  - le voci del menu in alto (sul computer) portino alle sezioni «La mia storia», «Come coltivo e distillo» e «L'olio»;
  - foto e animazioni funzionino, scorrendo fino in fondo;
  - nel piè di pagina compaiano i dati compilati;
  - il link «Privacy» del piè di pagina apra l'informativa e «← Torna al sito» la richiuda;
  - sul telefono il bottone «Instagram» fisso in basso a destra sia visibile.
- [ ] **4.2 Vecchi indirizzi** (non su GitHub Pages). Apri `https://www.tuodominio.it/storia/`: devi arrivare alla sezione «La mia storia», con l'indirizzo che finisce con `/#storia`. Prova anche `/metodo/`, `/olio/` e `/privacy/`.
  - **Per il tecnico:** `curl -sI https://www.tuodominio.it/storia/` deve rispondere `301` con `location: /#storia` (su Apache la `location` è l'indirizzo completo, `https://www.tuodominio.it/#storia`: va bene lo stesso).
- [ ] **4.3 HTTPS.** Apri `http://tuodominio.it`, senza «s» e senza `www`: deve diventare da solo `https://` e arrivare sul dominio principale.
- [ ] **4.4 Impostazioni di sicurezza.**
  - Inserisci l'indirizzo del sito su [securityheaders.com](https://securityheaders.com) e su [Mozilla Observatory](https://developer.mozilla.org/en-US/observatory). Il voto dovrebbe essere alto (A o superiore); su GitHub Pages sarà più basso, perché mancano gli header (vedi 3.6).
  - Se il risultato dice che mancano gli header, l'hosting non ha letto il file di sicurezza:
    - su Cloudflare Pages o Netlify controlla che `_headers` sia nella cartella pubblicata;
    - su Vercel controlla Root Directory = `sito`;
    - su Apache controlla che `.htaccess` sia presente sul server.
  - **Per il tecnico:** `curl -sI https://www.tuodominio.it/` deve mostrare, tra gli altri, `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`, `X-Frame-Options` e `Cross-Origin-Opener-Policy`.
- [ ] **4.5 Nessun cookie.**
  - In Chrome, sul sito, premi `F12`, apri la scheda *Application* (*Applicazione*), poi *Cookies*: l'elenco del tuo dominio deve essere vuoto.
  - Nella scheda *Console* non devono comparire errori in rosso.
  - Se trovi dei cookie, li ha impostati l'hosting: descrivili nella sezione 3 dell'informativa (vedi 2.6, riga 347), rilancia `genera` e `controlla` e ripubblica.
- [ ] **4.6 Google Search Console.**
  - Vai su [search.google.com/search-console](https://search.google.com/search-console) e aggiungi il sito, con uno di questi due modi:
    - **consigliato:** proprietà «Dominio», che si verifica con un record TXT da aggiungere nel pannello DNS del registrar;
    - in alternativa: proprietà «Prefisso URL» con il metodo **«Tag HTML»**. Google ti dà una riga che inizia con `<meta name="google-site-verification"`: incollala in **`sorgenti/index.html`**, nella parte alta del file, subito dopo la riga `<meta name="viewport" …>`. Poi `genera`, `controlla`, ripubblica e premi *Verifica*. Questa riga non è bloccata dalle impostazioni di sicurezza.
  - **Non usare il metodo «File HTML»** (un file `google….html` da caricare nel sito): `genera` lo cancellerebbe da `sito/` e `controlla` lo segnala come file in più.
  - Nella sezione *Sitemap* invia `https://www.tuodominio.it/sitemap.xml`.
  - Facoltativo: con *Controllo URL* chiedi l'indicizzazione della pagina.
- [ ] **4.7 Anteprima sui social.**
  - Incolla l'indirizzo del sito nel [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/) (serve un account Facebook) e premi *Scrape Again*: devono comparire titolo, descrizione e foto di anteprima.
  - Puoi anche inviare il link a te stesso su WhatsApp per vedere l'anteprima.
- [ ] **4.8 Link nella bio di Instagram.**
  - *Modifica profilo → Link*: sostituisci l'indirizzo provvisorio con il nuovo dominio (vedi punto 5).
  - Conviene rendere facile da trovare anche l'informativa (`https://www.tuodominio.it/#privacy`, che la apre direttamente), ad esempio inviandola nel primo messaggio di risposta agli ordini.
- [ ] **4.9 Instagram da computer.** Apri `instagram.com/oasi.viola` da un browser **senza** aver fatto l'accesso e controlla che il profilo si veda. È il contatto principale del sito (vedi punto 8).
- [ ] **4.10 Copia di sicurezza.** Conserva una copia della cartella del pacchetto **con i dati compilati**: sarà la base per le modifiche future.

---

## 5. L'indirizzo provvisorio oasi-viola.vercel.app

Oggi il link nella bio di Instagram punta a un indirizzo provvisorio, **https://oasi-viola.vercel.app**. Quell'indirizzo è **ospitato sull'account dello sviluppatore**, non sul tuo:

- non lo controlli;
- non verrà aggiornato;
- contiene una versione precedente del sito, senza informativa privacy e senza dati legali.

**Le soluzioni possibili sono due. Al momento della consegna lo sviluppatore ti comunica quale adotta e, in caso di dismissione, la data:**

- **A. Trasferimento del progetto al tuo account Vercel.** Vercel permette di trasferire un progetto da un account all'altro e l'indirizzo `oasi-viola.vercel.app` segue il progetto: link vecchi, post e codici QR continuano a funzionare.
  - Dopo il trasferimento ripubblica su quel progetto la versione nuova di questo pacchetto (vedi 3.3, Root Directory = `sito`), oppure collega allo stesso progetto il tuo dominio. Eventuali vecchi link a `/storia/`, `/metodo/`, `/olio/` o `/privacy/` dovrebbero essere portati alla sezione giusta dai redirect di `vercel.json`: verificalo dopo la pubblicazione (punto 4.2).
  - Per un'attività su Vercel serve il piano Pro (vedi 2.4).
  - Se possibile, fai reindirizzare l'indirizzo `.vercel.app` al dominio definitivo.
  - In ogni caso la pagina indica già ai motori di ricerca il tuo dominio come indirizzo principale (tag «canonical»).
- **B. Dismissione.** L'indirizzo provvisorio viene spento a una **data comunicata alla consegna**: pubblica il sito sul tuo dominio prima di quella data. Da quella data `oasi-viola.vercel.app` smetterà di funzionare.

In entrambi i casi, **appena il nuovo sito è online**:

- aggiorna il link nella bio di Instagram (punto 4.8);
- aggiorna l'indirizzo ovunque compaia: post, storie in evidenza, materiale stampato, codici QR.

---

## 6. Manutenzione e modifiche

### 6.1 Come si fa ogni modifica

1. Modifica i file in **`sorgenti/`** (mai in `sito/`).
2. `python3 scripts/sito.py genera`
3. `python3 scripts/sito.py controlla`, fino a «RISULTATO: OK».
4. Prova: doppio clic su `sito/index.html` oppure `python3 scripts/sito.py anteprima`.
5. Pubblica la cartella `sito/` (punto 3). Se usi Git, carica insieme sorgenti e `sito/`.

### 6.2 Modificare i testi

Tutti i testi sono in **`sorgenti/index.html`**, in un solo file: menu, piè di pagina e riga legale compaiono una volta sola. Per trovare una parte, cerca con `Ctrl+F`:

| Parte della pagina | Cosa cercare in `sorgenti/index.html` |
|---|---|
| Titolo e descrizione per Google e per le condivisioni | in alto: `<title>`, `name="description"`, `og:title`, `og:description` |
| Apertura con la foto del campo («Essenza di natura.») | `class="hero"` |
| Chi sono | `Chi sono` |
| Nastro scorrevole | `marquee-track` |
| La mia storia | `id="storia"` |
| Come coltivo e distillo | `id="metodo"` |
| L'olio e l'idrolato | `id="olio"` |
| Contatto | `id="contatto"` |
| Piè di pagina e riga legale | `class="site-footer"` |
| Informativa privacy | `id="privacy"` |
| Dati per Google (nome, descrizione del prodotto) | `application/ld+json` |

- Usa un editor di testo per programmatori (vedi 2.6) e cambia solo il testo tra i comandi.
- Il titolo grande «Essenza di natura.» è scritto **due volte**: nell'attributo `aria-label="…"` (per chi usa un lettore di schermo) e parola per parola nei `<span>`, che servono all'animazione. Se lo cambi, cambia entrambi e tieni una parola per `<span class="w-mask"><span class="w">…</span></span>`.
- **Non aggiungere** attributi `style="..."`, gestori come `onclick="..."` né `<script>` o `<style>` scritti dentro la pagina: le impostazioni di sicurezza li bloccano. `genera` rifiuta script e stili scritti nella pagina, `controlla` segnala gli altri casi con il numero di riga. Gli stili vanno nel file `sorgenti/assets/css/site.css`.
- I testi sono stati **approvati dalla titolare**: un testo nuovo va fatto approvare prima di pubblicarlo. Attenzione ai claim sul prodotto: vedi punto 7.
- Dopo ogni modifica: `genera`, `controlla`, prova e nuova pubblicazione (6.1).

### 6.3 Sostituire o aggiungere foto

Le foto usate dal sito sono in `sorgenti/assets/img/`, in formato **WebP**. Le foto di partenza in JPG sono in `sorgenti/assets/img-originali/`: non finiscono nel sito, servono come riserva. Il modo più semplice per cambiare una foto è **sostituire il file mantenendo lo stesso nome e le stesse proporzioni**: così non serve toccare la pagina.

| File | Dove si vede | Dimensioni (pixel) | Peso attuale |
|---|---|---|---|
| `hero-campo.webp` | Apertura, immagine grande in alto | 1440 × 1083 | 157,6 KB |
| `storia-casetta.webp` | La mia storia | 900 × 1200 | 94,1 KB |
| `cesta-alba.webp` | La mia storia, foto rotonda | 720 × 720 | 72,0 KB |
| `piante-fioritura.webp` | Come coltivo e distillo, passo 1 | 560 × 420 | 70,7 KB |
| `raccolta-cassetta.webp` | Come coltivo e distillo, passo 2 | 560 × 420 | 51,5 KB |
| `flacone-sacchetti.webp` | Come coltivo e distillo, passo 4 | 560 × 560 | 40,4 KB |
| `prodotto-scatola-flacone.webp` | L'olio, in apertura | 900 × 1195 | 73,9 KB |
| `etichetta-dettaglio.webp` | L'olio, scheda del prodotto | 720 × 720 | 17,1 KB |
| `idrolato-spray.webp` | L'olio, idrolato | 720 × 720 | 37,1 KB |
| `sorgenti/og-image.jpg` (JPG) | Anteprima quando il link viene condiviso (social, WhatsApp) | 1200 × 630 | 160,2 KB |

Regole:

- **Formato WebP** per le foto del sito (non AVIF: i telefoni Apple con iOS precedente alla 16.4 non lo leggono). Solo `og-image.jpg` resta JPG.
- **Dimensioni:** come in tabella. Non serve di più: sono già il doppio della dimensione massima a cui la foto si vede, per gli schermi ad alta definizione. Una sola versione per foto.
- **Peso:** tutte le foto insieme al massimo **700 KB**, la foto grande dell'apertura al massimo **170 KB**. `genera` stampa il totale e scrive `ATTENZIONE` se si supera il limite.
- Se cambi le proporzioni, aggiorna in `sorgenti/index.html` i valori `width` e `height` del tag `<img>`, con le dimensioni reali del file.
- Se aggiungi una foto, scrivi sempre un testo alternativo (`alt`) che descriva cosa si vede, e per le foto sotto l'apertura lascia `loading="lazy" decoding="async"` come nelle altre.
- Se cambi `og-image.jpg`, ripeti il punto 4.7.
- Conserva sempre gli originali delle foto (per esempio in `sorgenti/assets/img-originali/`), anche come prova di paternità.
- Dopo il cambio: `genera`, `controlla`, prova e nuova pubblicazione.

**Come preparare una foto, nel browser:** [Squoosh](https://squoosh.app) lavora sul tuo computer, senza caricare la foto da nessuna parte, e il file salvato non contiene i dati EXIF.

1. Apri squoosh.app e trascina la foto originale.
2. A destra scegli il formato **WebP**.
3. Attiva *Resize* e scrivi la larghezza indicata in tabella.
4. Regola la qualità guardando l'anteprima ingrandita: il peso deve stare vicino a quello in tabella, ma la foto deve restare nitida e con i colori giusti. Attenzione al viola dei fiori: a qualità troppo basse diventa grigio. Se tra le impostazioni avanzate di WebP c'è l'opzione «Sharp YUV» (conversione dei colori più accurata), attivala: a parità di peso tiene meglio il viola dei fiori piccoli.
5. Scarica il file, dagli **esattamente** il nome della tabella e mettilo in `sorgenti/assets/img/` al posto del vecchio.

**Togli sempre i dati nascosti (EXIF), soprattutto la posizione GPS.** Le foto scattate col telefono possono rivelare dove si trovano il campo o la casa. Squoosh li toglie da solo; per conservare un originale senza posizione:

- **Windows:** tasto destro sul file → *Proprietà → Dettagli → Rimuovi proprietà e informazioni personali*, poi *Crea una copia rimuovendo tutte le proprietà possibili*.
- **Mac:** in Anteprima apri la finestra delle informazioni (*Strumenti*, icona «i»), scheda *GPS*, e scegli *Rimuovi info sulla posizione*. Le voci possono variare con la versione di macOS.
- **Per il tecnico**, con ImageMagick (ridimensiona a 560 pixel di larghezza, toglie tutti i metadati, converte in WebP):

  ```sh
  convert originale.jpg -auto-orient -strip -resize '560x>' -quality 60 -define webp:method=6 -define webp:use-sharp-yuv=true raccolta-cassetta.webp
  ```

  Cambia larghezza e nome secondo la tabella e regola `-quality` controllando il risultato a occhio. Con ImageMagick 7 il comando si chiama `magick` invece di `convert`.

### 6.4 Aggiungere una sezione

**Per il tecnico.** In `sorgenti/index.html` copia un blocco `<section class="capitolo" id="..." aria-labelledby="...">` esistente, con la sua intestazione (`header.section-head`, scritta piccola e titolo `h2`), e dagli un `id` nuovo. Se serve, aggiungi la voce nel menu in alto (`<nav class="site-nav">`) con `href="#nuovo-id"`; sotto i 640 pixel di larghezza il menu non compare. La sitemap non va toccata: il sito resta un solo indirizzo. Poi `genera`, `controlla` e prova. I dettagli sono in `AGENTS.md`, nella sezione «Sezione nuova». Un testo nuovo va approvato dalla titolare.

### 6.5 Aggiungere servizi esterni: prima leggi qui

Oggi il sito **non ha cookie, non usa servizi di terzi e non ha moduli**: per questo non serve il banner dei cookie. **Ogni aggiunta cambia la situazione.** Prima di attivarla:

1. aggiorna l'informativa privacy e, se serve, prevedi il consenso preventivo con un banner;
2. aggiorna le impostazioni di sicurezza, cioè la CSP, e il programma `scripts/sito.py` (vedi sotto);
3. fai verificare la parte privacy a un consulente.

| Cosa vuoi aggiungere | Cosa cambia per privacy e cookie | Cosa cambia nella CSP (indicativo) |
|---|---|---|
| **Statistiche di visita** (es. Google Analytics) | Serve un **banner di consenso**. Le Linee guida del Garante del 10 giugno 2021 prevedono un comando X che chiude il banner senza dare il consenso e dicono che lo scorrimento della pagina non vale come consenso. Come buona prassi, aggiungi un pulsante «Rifiuta» con la stessa evidenza di «Accetta». Da verificare con il consulente. Vanno aggiornati informativa e DPA, e va verificato il trasferimento negli USA. Alcuni strumenti configurati in modo da raccogliere solo dati anonimi e aggregati possono non richiedere il consenso: **da verificare caso per caso con il consulente.** | Aggiungere i domini del servizio a `script-src`, `connect-src` e spesso `img-src`. |
| **Post o feed Instagram dentro il sito**, ma anche mappe, video YouTube o Vimeo, widget di recensioni | Lo script di terzi raccoglie dati appena si apre la pagina: serve il **consenso preventivo**, va aggiornata l'informativa (ruolo di Meta o del fornitore) e va considerato il trasferimento negli USA. Alternative senza banner: una foto statica con link al post, oppure un riquadro che carica il contenuto **solo dopo un clic** del visitatore. | Per Instagram almeno `script-src` e `frame-src https://www.instagram.com`, più i domini delle immagini indicati nella documentazione del servizio. |
| **Caratteri tipografici da Google Fonts** o librerie da CDN | Trasmettono a terzi l'indirizzo IP dei visitatori: **da evitare**. Tieni tutto dentro il sito, come oggi: un carattere nuovo va in `sorgenti/assets/fonts/` e `genera` lo incorpora. | `style-src`, `font-src` o `script-src` con i domini del servizio. |
| **Modulo di contatto** | Serve un'informativa breve vicino al pulsante di invio. Su un sito statico serve un servizio esterno per l'invio: DPA, trasferimento dei dati, tempi di conservazione dei messaggi. Evita reCAPTCHA di Google, che richiede il consenso. | `form-action` con il dominio del servizio, ed eventualmente `connect-src`. |
| **Newsletter** | Consenso specifico, meglio con doppia conferma via email; DPA con il fornitore; link di disiscrizione in ogni invio; informativa aggiornata, anche sul tracciamento di aperture e clic. | Come per il modulo di contatto. |
| **Vendita online** (carrello, pagamenti) | Cambiamento importante: condizioni di vendita, diritto di recesso, prezzi, obblighi del Codice del Consumo e sulla sicurezza dei prodotti, pagamenti, eventuali obblighi di accessibilità. Spesso conviene una piattaforma dedicata. **Da rivalutare interamente con un consulente.** | Da rifare in base alla piattaforma. |
| **Pulsante WhatsApp** (solo link) | Si pubblica un numero di telefono e WhatsApp diventa un canale di contatto: aggiornare l'informativa (sezioni 1 e 5). | Nessuna, se è un semplice link. |
| **Cambio di hosting**, o aggiunta di una CDN come Cloudflare davanti al sito | Aggiornare le sezioni 2, 6 e 7 dell'informativa, firmare il nuovo DPA, ripetere il controllo dei cookie (4.5). | Nessuna: i file per i diversi hosting sono già tutti in `sito/`. |
| **Cambio della casella email** (es. passaggio a un'email sul dominio) | Il fornitore della casella è un responsabile del trattamento (vedi 2.4, «Anche per l'email»): aggiornare l'informativa (sezioni 1, 6 e 7) e il piè di pagina, conservare il DPA del nuovo fornitore. | Nessuna. |

**Come funziona la CSP (per il tecnico).** La regola di sicurezza «Content-Security-Policy» viene **calcolata da `genera` a ogni esecuzione e non va mai scritta a mano**. Il programma:

- unisce i tre file JavaScript in un solo `<script>` e il foglio di stile, con i caratteri, in un solo `<style>`, e ne calcola l'impronta (hash `sha256`);
- scrive la regola nel `<meta http-equiv="Content-Security-Policy">` di `sito/index.html` e, con in più `frame-ancestors 'none'` (che funziona solo come header), in `sito/_headers`, `sito/vercel.json` e `sito/.htaccess`. Le quattro copie sono sempre identiche.

Oggi la regola è: `default-src 'none'; script-src 'sha256-…'; style-src 'sha256-…'; img-src data:; font-src data:; base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests`. Funzionano solo lo script e lo stile con quell'impronta; immagini e caratteri solo se incorporati nella pagina; nessun collegamento ad altri server. Per questo, dopo una modifica allo stile o alle animazioni, l'impronta cambia e basta rilanciare `genera`.

Per un servizio nuovo, oltre a informativa e consenso:

- la regola è scritta nella funzione `csp_per_meta` di `scripts/sito.py`: aggiungi il dominio del servizio solo alle voci necessarie, ad esempio `frame-src https://www.instagram.com`;
- gli altri header (HSTS, X-Frame-Options ecc.) sono nell'elenco `HEADER_FISSI` dello stesso file, i redirect nell'elenco `REDIRECT`;
- oggi `genera` **rifiuta** ogni script, foglio di stile o immagine presi da un altro server: per un servizio esterno va adattato anche il programma;
- aggiorna anche il `<meta http-equiv="Content-Security-Policy">` di `sorgenti/index.html`, che serve solo per l'anteprima delle sorgenti;
- poi `genera`, `controlla` e `anteprima`, e apri la *Console* del browser (`F12`): ogni blocco compare come errore «Content Security Policy», con la voce e l'indirizzo da aggiungere;
- **non aggiungere mai** `'unsafe-inline'`, `'unsafe-eval'` o `*`.

### 6.6 Farsi aiutare da un assistente AI

Il pacchetto contiene già le istruzioni per lavorare con un assistente AI di programmazione:

- `AGENTS.md` contiene le regole del progetto: si modifica solo `sorgenti/`, poi si lancia `genera`; testi validati, nessun claim terapeutico, zero cookie, CSP automatica, foto WebP senza GPS e altro. Molti assistenti lo leggono da soli quando lavorano sui file, e `CLAUDE.md` lo richiama;
- `docs/progettazione/` contiene il brief, il design system e istruzioni pronte da incollare per i ruoli di designer, copywriter, SEO e revisore di sicurezza e privacy. Vedi `docs/progettazione/README.md`.

Chiedi sempre all'assistente di elencare i file che ha modificato. Prima di pubblicare, rilancia tu `genera` e `controlla`.

### 6.7 Aggiornamenti e controlli periodici

- **Libreria delle animazioni (GSAP 3.13.0):** è inclusa nel sito e non ha vulnerabilità note alla data della consegna. Il sito non ha parti «attive» lato server, quindi aggiornarla non è urgente. Se un tecnico la aggiorna, deve:
  - sostituire **entrambi** i file `sorgenti/assets/js/gsap.min.js` e `sorgenti/assets/js/ScrollTrigger.min.js` con la stessa versione;
  - lasciare intatta l'intestazione di licenza;
  - rilanciare `genera` (la CSP si aggiorna da sola) e `controlla`;
  - verificare che le animazioni funzionino.
- **Una volta l'anno**, o a ogni cambiamento dell'attività:
  - rileggi l'informativa e aggiorna la data;
  - controlla rinnovo del dominio e dell'hosting;
  - verifica che il link Instagram funzioni;
  - ripeti i controlli 4.4 e 4.5.
- Tieni attiva l'**autenticazione a due fattori** su dominio, hosting, Git (se usato) e Instagram.

---

## 7. Note legali e di business (da verificare)

> Le indicazioni che seguono **non sono un parere legale o fiscale**. Sono punti emersi durante la preparazione del sito, da **verificare con il commercialista e, per il prodotto, con un consulente regolatorio**. Riferimenti normativi e importi vanno confermati con loro.

1. **Partita IVA e inquadramento dell'attività.**
   - Se la titolare ha una partita IVA, la normativa fiscale (art. 35 DPR 633/1972) ne prevede l'indicazione nella home del sito: per questo c'è la riga legale nel piè di pagina.
   - Va chiarito come è inquadrata la vendita di olio e idrolato: attività agricola connessa, artigianale, commerciale o altro. Da questo dipendono partita IVA, REA, dati da pubblicare e fatturazione.
   - Un sito che invita a ordinare rende difficile considerare le vendite occasionali: **da valutare con il commercialista.**
2. **Note legali sul sito.** Per i siti che promuovono un'attività economica, la normativa sul commercio elettronico (D.Lgs. 70/2003) richiede dati identificativi: nome o ditta, sede, email, eventuale REA, partita IVA. La riga del piè di pagina serve a questo. **Verifica con il commercialista** che sia completa.
3. **Informativa privacy.** È pronta come bozza nella sezione «Informativa privacy» di `sorgenti/index.html`. Va completata (vedi 2.6) e fatta rileggere.
   - Serve un recapito diverso da Instagram per le richieste privacy.
   - Con l'hosting va firmato il DPA (vedi 2.4).
   - Per un'attività che gestisce ordini con continuità può essere opportuno tenere un semplice **registro dei trattamenti**, anche su un foglio di calcolo: **da verificare con il consulente.**
4. **Vendite tramite messaggi Instagram.** Gli ordini via messaggio con spedizione sono in genere **contratti a distanza** con consumatori (Codice del Consumo). Possono richiedere informazioni prima dell'ordine e una conferma scritta: identità, prezzo totale con spedizione, pagamento, consegna, diritto di recesso, garanzia.
   - Conviene preparare un messaggio standard da incollare in chat, **con l'aiuto del consulente.**
   - Da valutare con il consulente anche la dicitura «prezzo su richiesta» presente sul sito.
   - In chat chiedi solo i dati necessari a spedizione e fattura, mai informazioni sulla salute.
5. **Regime del prodotto ed etichetta.** Gli obblighi cambiano molto a seconda dell'uso dichiarato.
   - Un olio essenziale proposto **per l'uso sulla pelle** può rientrare nella disciplina dei **cosmetici**: persona responsabile, valutazione di sicurezza, notifica, etichetta con ingredienti e allergeni.
   - Uno proposto **per la profumazione d'ambiente** può rientrare nella disciplina sulle **sostanze e miscele pericolose** (CLP): pittogrammi e avvertenze in etichetta e negli annunci.
   - Sul sito oggi si legge «per la profumazione e il benessere quotidiano», una formula ambigua. **L'uso previsto va definito con un consulente regolatorio**, poi va verificata l'etichetta completa del flacone e dell'astuccio: produttore, lotto, scadenza, avvertenze, ingredienti.
6. **Claim sugli oli essenziali.** Nella sezione «L'olio» c'è già il riquadro «Nessuna finalità terapeutica», ed è positivo. Da rivedere con il consulente:
   - «per non perdere alcun principio attivo» (sezione «Come coltivo e distillo», passo 3): ha un suono farmaceutico. Un'alternativa possibile è «per conservarne intatto il profumo»;
   - «benessere quotidiano» (sezione «L'olio»): valutare una formula neutra;
   - «100% puro» (dati del prodotto per Google, nella pagina, ed etichetta): conviene avere un'analisi di laboratorio che lo dimostri;
   - nome della specie: il nome botanico corretto è *Lavandula angustifolia*, mentre sito ed etichetta riportano «Angustifoglia». Va confermato cosa sia la varietà «Boscomare».

   Su Instagram usa gli stessi criteri: **mai** indicazioni curative.
7. **Handle stampato sul packaging.** Sulle scatole c'è «@oasiviola» senza punto, ma il profilo è **@oasi.viola**. L'handle senza punto appartiene a un altro account: i clienti potrebbero scrivere, e mandare dati d'ordine, a un estraneo. Correggilo nelle prossime stampe.
8. **Marchio (facoltativo).** Prima di investire su etichette e dominio, valuta con un consulente una ricerca di anteriorità sul nome «Oasi Viola» ed eventualmente la registrazione del marchio.

---

## 8. Punti aperti consigliati

**Prima della messa online (bloccanti)**

- [ ] **Nuova impaginazione** approvata dalla titolare, punto per punto, in `docs/modifiche-testi-one-page.md` (2.1).
- [ ] **Dominio** scelto e acquistato, poi inserito con il comando `dominio` (punti 2.3 e 2.7).
- [ ] **Hosting** su un account intestato all'attività, con un piano che consenta l'uso commerciale (2.4). L'indirizzo provvisorio usato finora non resterà attivo né gestito (punto 5).
- [ ] **Link nella bio di Instagram** aggiornato al nuovo dominio appena è online.
- [ ] **Profilo Instagram visibile da browser.** Apri `instagram.com/oasi.viola` da un computer **senza** aver fatto l'accesso. In passato da web compariva «Something went wrong», per una categoria professionale non più valida.
  - Correzione dall'app: *Modifica profilo → Categoria* e scegline una attuale, oppure passa ad account personale e torna a professionale.
  - Poi ricontrolla.
  - È critico, perché Instagram è il contatto principale del sito.
- [ ] **Informativa privacy** compilata e riletta, con un recapito email per le richieste privacy (2.6).
- [ ] **Dati dell'attività** (partita IVA, REA) verificati con il commercialista e inseriti nel piè di pagina.
- [ ] **`controlla`** con «RISULTATO: OK» subito prima della pubblicazione (2.9).

**Contenuti e brand**

- [ ] **Handle sul packaging:** nelle prossime etichette scrivi «@oasi.viola», con il punto. Nel campo *Nome* del profilo usa «Oasi Viola» (il nome non è un link).
- [ ] **Varietà «Boscomare»:** conferma miscela e provenienza della lavanda e decidi se raccontare il legame con il territorio.
- [ ] **Formulazioni** «principio attivo» e «100% puro»: rivedile con il consulente (punto 7).
- [ ] **Ripetizione vicina** nella sezione «L'olio»: «10 ml di un anno di lavoro…» e, poco sotto, la citazione «Dieci millilitri, un anno di lavoro.». La titolare decide se tenerle entrambe (vedi `docs/modifiche-testi-one-page.md`, «Da valutare»).
- [ ] **Slogan e nome:** conferma «Essenza di natura» come slogan definitivo e la gerarchia tra «Oasi Viola» (principale) e «Il Lavandeto di Silvia» (secondario).
- [ ] **Logo:** oggi il sito usa come logo un testo in corsivo. Se vuoi, fai realizzare una versione vettoriale (SVG) del corsivo stampato sul packaging, per sito, icona del browser e immagine di anteprima.
- [ ] **Nuovi prodotti** (olio di origano, elicriso, sacchetti di lavanda essiccata): aggiungili solo quando sono pronti ed etichettati.

**Foto**

- [ ] **Foto mancante:** il distillatore in funzione, per il passo 3 del metodo. Facoltativo un ritratto della titolare, solo se lo desidera.
- [ ] Usa foto **originali** non compresse (non passate da app di messaggistica), orizzontali per l'immagine grande dell'apertura e **senza posizione GPS** (6.3).

**Evoluzioni future (non urgenti)**

- [ ] **Galleria Instagram nel sito:** solo con anteprima statica che carica Instagram al clic (6.5).
- [ ] **Email sul dominio, modulo di contatto, WhatsApp, newsletter, vendita online:** ognuno richiede di aggiornare l'informativa e, se servono cookie o servizi di terzi, il consenso (6.5).
- [ ] **Accessibilità dei pulsanti:** il contrasto del testo chiaro sui pulsanti lilla (4,29:1) è leggermente sotto la soglia consigliata (4,5:1). Il colore alternativo suggerito è indicato in `docs/progettazione/brief-e-design-system.md`.
- [ ] **Menu su telefono:** sotto i 640 pixel di larghezza il menu in alto non compare: si naviga scorrendo la pagina. Valuta se aggiungerne uno.
- [ ] **Pagina «non trovata»:** il sito non ne ha una propria (vedi 3, «Regole valide per tutti»). Se la vuoi, va prevista nel programma `scripts/sito.py`.

---

## 9. Prestazioni

Il sito è pensato per caricarsi bene anche da telefono, con una connessione normale.

**Tutto in una richiesta.** Il browser scarica un solo file, `index.html`, e non chiede nient'altro a nessun server (l'immagine `og-image.jpg` la scaricano solo i social quando il link viene condiviso). Il file pesa **1182,4 KB**; gli hosting di norma lo comprimono durante l'invio, e compresso arriva a **circa 834 KB**. Su Apache la compressione la attiva `.htaccess`, se l'hosting ha i moduli necessari: senza compressione, su una rete lenta, le animazioni allo scorrimento partono circa 2 secondi più tardi.

| Parte di `index.html` | Peso nel file |
|---|---|
| Foto (9 foto, 614,5 KB come file, codificate dentro la pagina) | 819,5 KB |
| Carattere tipografico Fraunces (2 file) | 192,4 KB |
| Animazioni (GSAP, ScrollTrigger e script del sito) | 124,1 KB |
| Stile | 14,8 KB |
| Testi e resto | 30,7 KB |

`genera` stampa queste cifre ogni volta: se aggiungi o cambi foto, controlla lì il nuovo peso.

**L'ordine conta.** Il browser mostra la pagina man mano che arriva. Per questo, nel file, vengono prima lo stile e il carattere (finiscono a circa 209 KB), poi i testi dell'apertura e subito dopo la foto grande (finisce a circa 422 KB), poi il bottone Instagram fisso e il resto dei contenuti; lo script delle animazioni è in fondo (da circa 1058 KB). Così titolo e testi dell'apertura compaiono senza aspettare la foto, e sul telefono il bottone Instagram compare insieme all'apertura. L'animazione d'ingresso dell'apertura (il titolo che sale parola per parola, i testi che salgono, lo zoom della foto) è fatta solo con lo stile e parte subito, senza aspettare lo script. Le animazioni allo scorrimento partono quando il file è arrivato tutto: prima di allora il contenuto è già visibile, fermo.

**Foto.** Le 9 foto sono in formato WebP: in tutto **614,5 KB contro 1121,4 KB dei JPG di partenza (-45%)**; la foto grande dell'apertura pesa **157,6 KB**. Ognuna ha la dimensione massima a cui si vede, raddoppiata per gli schermi ad alta definizione (le miniature dei passi sono passate a 560 pixel), e una qualità scelta foto per foto: la più bassa che resta fedele all'originale (indice di somiglianza SSIM almeno 0,95), con controllo a occhio dei colori. Per la foto dei fiori del passo 1, piena di piccoli dettagli viola, è stata usata una conversione dei colori più accurata («sharp YUV»), che a parità di peso tiene il viola dei fiori. Non contengono dati EXIF o GPS. Il limite è 700 KB in tutto e 170 KB per la foto grande: `genera` e `controlla` avvisano se viene superato.

**Carattere tipografico.** Fraunces è ridotto ai soli caratteri latini (144,3 KB per normale e corsivo, contro 145,3 KB: i file di partenza erano già quasi ridotti), con tutte le varianti di peso e la licenza nei metadati. È incorporato con `font-display: block`: nei pochi decimi di secondo in cui il browser lo prepara, i testi in Fraunces restano invisibili invece di comparire per un attimo in un altro carattere.

**Misure di laboratorio** (Chromium, telefono simulato largo 390 pixel, processore rallentato 4 volte, rete simulata, compressione brotli, mediana di 3-9 caricamenti), confrontando il file unico con la versione a più file delle sorgenti:

| Rete simulata | Versione | Primo contenuto visibile | Foto grande visibile | Animazioni allo scorrimento attive |
|---|---|---|---|---|
| 4G lenta | file unico | 1,07 s | 1,87 s | 4,9 s |
| 4G lenta | più file (sorgenti) | 0,81 s | 2,75 s | 2,4 s |
| 4G | file unico | 0,38 s | 0,51 s | 1,3 s |
| 4G | più file (sorgenti) | 0,54 s | 0,63 s | 1,1 s |

Con il file unico la foto grande, cioè l'elemento principale della pagina, compare prima; su rete lenta il primo testo arriva un po' più tardi, perché prima deve arrivare il carattere tipografico, e le animazioni allo scorrimento partono solo quando è arrivato tutto il file (i vecchi indirizzi come `/olio/` portano alla sezione in quel momento, vedi punto 3). Durante il caricamento la pagina non «salta»: spostamento del layout pari a 0 sul telefono simulato e circa 0,002 (al massimo 0,007) a larghezza computer, perché il titolo grande va a capo allo stesso modo prima e dopo l'arrivo del carattere (la soglia considerata buona è 0,1).

Sono misure indicative, fatte prima della consegna: dopo la pubblicazione si possono controllare sul sito vero con [PageSpeed Insights](https://pagespeed.web.dev).

---

## 10. Sicurezza e privacy già in atto

Il dettaglio delle verifiche è in `docs/verifica-sicurezza-e-privacy.md`. In sintesi:

- **Nessun cookie e nessuna memoria nel browser:** verificato scorrendo tutta la pagina.
- **Nessun servizio di terzi:** carattere tipografico, librerie delle animazioni e foto sono dentro la pagina stessa. Instagram è solo un link: il sito non invia alcun dato a Meta finché il visitatore non clicca.
- **Nessun modulo, nessun database, nessuna area riservata:** non c'è nulla da «bucare» lato server.
- **Impostazioni di sicurezza pronte** per Cloudflare Pages, Netlify, Vercel e Apache, generate automaticamente da `genera`. Sono sette:
  - Content-Security-Policy, che permette solo lo script e lo stile della pagina (riconosciuti dalla loro impronta) e immagini e caratteri incorporati, e blocca tutto il resto;
  - HSTS, solo HTTPS;
  - protezione contro l'inserimento del sito in pagine altrui;
  - blocco del cosiddetto «MIME sniffing»;
  - Referrer-Policy, che a Instagram fa sapere solo il dominio di provenienza, non la pagina;
  - disattivazione di fotocamera, microfono, posizione e pagamenti;
  - isolamento dalle finestre di altri siti.
- In più, la protezione principale (CSP) è **scritta dentro la pagina**: funziona anche su hosting che non permettono impostazioni, come GitHub Pages.
- **Redirect permanenti** dai vecchi indirizzi delle pagine alle sezioni (tranne su GitHub Pages).
- **Foto senza dati di posizione:** nessuna delle foto contiene dati EXIF o GPS.
- **Nessun segreto nel pacchetto:** nessuna password, chiave o token. Il sito non ne ha bisogno.
- **Blocco dell'elenco dei file e dei file nascosti** su Apache.
- **Informativa privacy** (art. 13 GDPR) e **riga legale** nel piè di pagina, da compilare (2.6).
- **Link esterni sicuri:** tutti i link che aprono una nuova scheda hanno la protezione `rel="noopener"`. I link esterni portano solo a Instagram, alle pagine privacy di Instagram e del Garante, e al sito indicato nel credito di realizzazione nel piè di pagina.

---

## 11. Licenze di terze parti

Il dettaglio è in `THIRD-PARTY-NOTICES.md`.

- **GSAP 3.13.0 e ScrollTrigger 3.13.0** (animazioni), di GreenSock: file in `sorgenti/assets/js/`, inclusi da `genera` nello script di `sito/index.html`.
  - Sono distribuiti con la «GSAP Standard License», gratuita anche per uso commerciale alle condizioni indicate su https://gsap.com/standard-license.
  - L'intestazione di licenza all'inizio dei file va lasciata intatta: `genera` la conserva anche nella pagina pubblicata.
- **Fraunces** (carattere tipografico): file in `sorgenti/assets/fonts/`, inclusi da `genera` nello stile di `sito/index.html`.
  - Licenza SIL Open Font License 1.1: si può usare e distribuire con il sito, anche per uso commerciale, ma non vendere da solo.
  - Il testo della licenza, `sorgenti/assets/fonts/OFL.txt`, deve restare accanto ai file del carattere. Nella pagina pubblicata lo stile si apre con una nota su autori e licenza, e i file del carattere conservano copyright e indirizzo della licenza nei loro dati interni.
  - I file usati sono una versione ridotta ai caratteri latini; Fraunces non ha «nomi riservati», quindi la versione ridotta può chiamarsi ancora Fraunces.
- **Testi, foto e marchio «Oasi Viola»** appartengono alla titolare e non sono coperti dalle licenze sopra.

---

## 12. Consegna senza manutenzione

- Il sito viene consegnato **così com'è**, nello stato descritto in questa guida e in `docs/verifica-sicurezza-e-privacy.md`. **Non è previsto un servizio di manutenzione, assistenza o aggiornamento.**
- Da qui in avanti sono a carico della titolare, o di chi sceglierà:
  - pubblicazione;
  - dominio e hosting;
  - completezza e correttezza dei dati legali e dell'informativa;
  - verifiche legali e fiscali (punto 7);
  - aggiornamenti dei contenuti e dei componenti;
  - controlli periodici (6.7);
  - ogni modifica futura e le sue conseguenze su privacy e sicurezza (6.5).
- Le verifiche di sicurezza e privacy descritte valgono per il sito **come consegnato**. Ogni modifica, nuovo servizio o cambio di hosting va rivalutato.
- Nel piè di pagina c'è il credito di realizzazione del sito, con un link esterno.
- Per affidare il sito a una nuova persona o a un altro professionista, basta consegnare questo pacchetto, con i dati compilati, e indicare questa guida e `AGENTS.md`.
