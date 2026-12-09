# Verifica di sicurezza e privacy: rapporto di consegna

Questo rapporto riassume le verifiche di sicurezza e di conformità privacy (GDPR) fatte sul sito Oasi Viola prima della consegna. Indica:

- cosa è stato controllato;
- cosa è stato corretto;
- i rischi che restano;
- cosa spetta al committente dopo la consegna.

Le istruzioni operative sono in `GUIDA-MESSA-IN-PRODUZIONE.md`.

> Questo documento non è un parere legale. Le valutazioni normative sono indicazioni da confermare con un consulente privacy e con il commercialista.

## 1. Oggetto e metodo

**Oggetto.** La cartella `sito/` del pacchetto, cioè quello che viene pubblicato. È generata dal programma `scripts/sito.py` a partire da `sorgenti/` e contiene:

- `index.html`: la pagina unica del sito, con l'informativa privacy, e dentro **tutto** quello che serve (stile, carattere tipografico, script delle animazioni, foto);
- `og-image.jpg`, `favicon.svg`, `robots.txt`, `sitemap.xml`: file per social, icona e motori di ricerca;
- `_headers`, `_redirects`, `vercel.json`, `.htaccess`: impostazioni di sicurezza e redirect per i diversi hosting.

Sono stati controllati anche le sorgenti e il programma che genera `sito/`.

**Metodo.**

- **Analisi del codice.**
  - HTML, CSS e JavaScript delle sorgenti e della pagina generata.
  - Librerie incluse (GSAP 3.13.0 e ScrollTrigger 3.13.0).
  - File dei caratteri e metadati delle foto.
  - Ricerca di segreti (password, chiavi, token) in tutto il materiale.
- **Prove nel browser** (Chromium automatizzato) sulla pagina generata, sia servita con gli stessi header e redirect dell'hosting (comando `anteprima`) sia aperta direttamente dal file, a larghezza desktop (1440 px) e telefono (390 px), con e senza «riduci movimento». Ogni prova ha compreso lo scorrimento completo, il passaggio del mouse sui pulsanti, l'apertura e la chiusura dell'informativa e i vecchi indirizzi. È stato misurato:
  - cookie e memoria del browser (localStorage, sessionStorage);
  - richieste di rete, e in particolare quelle verso domini diversi dal sito;
  - errori in console;
  - violazioni della Content-Security-Policy;
  - funzionamento di animazioni, caratteri, foto e ancore.
- **Prove degli header di sicurezza** con il server locale del comando `anteprima`, che applica gli stessi header e redirect scritti in `_headers`, `vercel.json` e `.htaccess`.
- **Confronto visivo.** La pagina generata è identica, pixel per pixel, alla versione delle sorgenti (a 1440 e 390 px, compresa l'informativa). I blocchi ripresi dalle vecchie pagine hanno la stessa impaginazione di prima.
- **Prove del programma `scripts/sito.py`** su una copia del pacchetto: casi corretti; domini non validi; segnaposto rimasti; `sito/` non rigenerata, modificata a mano o con file in più; file mancanti; stili e script scritti nella pagina, risorse esterne; file con gli a capo di Windows; risultato identico a ogni esecuzione.

**Limiti.**

- Il file `.htaccess` non è stato provato su un server Apache reale: è stato verificato solo leggendolo.
- I redirect con il simbolo `#` nella destinazione non sono stati provati su Cloudflare Pages, Netlify e Vercel reali, solo con il server locale: vanno controllati dopo la pubblicazione (guida, punto 4.2).
- HSTS ha effetto solo in HTTPS, quindi in locale ne è stata verificata solo la sintassi.
- Il comportamento dell'hosting scelto (cookie propri, log, compressione, pagina per gli indirizzi inesistenti) si potrà verificare solo dopo la pubblicazione.

## 2. Esito in sintesi

**Nessuna vulnerabilità sfruttabile.** Il sito è statico e non ha:

- moduli, account, database o aree riservate;
- input da parte dei visitatori;
- cookie o servizi di terzi.

Tutti i rilievi erano di gravità bassa o informativa e sono stati corretti o documentati.

**Privacy: conforme per costruzione sul fronte cookie e tracciamento.** Il banner cookie **non serve**. Mancavano gli elementi informativi obbligatori: informativa privacy, dati del titolare e note legali. Sono stati aggiunti come segnaposto da compilare.

## 3. Sicurezza: cosa è stato controllato e corretto

| # | Rilievo | Gravità | Stato |
|---|---|---|---|
| S1 | Nessun header HTTP di sicurezza e nessuna configurazione per l'hosting. | Bassa | **Corretto.** Sette header, generati da un unico elenco in `scripts/sito.py` e scritti identici in tre formati: `_headers` (Cloudflare Pages, Netlify), `vercel.json` (Vercel), `.htaccess` (Apache). |
| S2 | Attributi di stile e script scritti dentro le pagine impedivano una Content-Security-Policy rigorosa. | Bassa | **Corretto.** Stili in classi del foglio di stile. Nella pagina generata c'è un solo `<style>` e un solo `<script>`, ammessi dalla CSP tramite la loro impronta (hash sha256), senza `'unsafe-inline'`: 0 violazioni. `genera` rifiuta script e stili scritti nella pagina; `controlla` segnala `style=`, gestori `on…=` e `javascript:` nelle sorgenti. |
| S3 | Il README originale era rivolto a chi lavorava al sito e sarebbe finito online se si fosse pubblicata la cartella principale. | Bassa | **Corretto.** Le parti da pubblicare sono separate nella cartella `sito/`, generata; il README è stato riscritto. |
| S4 | Sitemap, robots e indirizzi della pagina puntavano all'indirizzo provvisorio. | Bassa | **Corretto.** Ora puntano al dominio segnaposto, che il comando `dominio` sostituisce. URL assoluti per anteprime social, canonical e dati strutturati. |
| S5 | Su un hosting tradizionale si potevano esporre cartelle nascoste (es. `.git`) e l'elenco dei file. | Informativa | **Corretto.** Pacchetto consegnato senza `.git`. `.htaccess` blocca file nascosti, file di configurazione degli altri hosting ed elenco dei file. `controlla` segnala come errore una cartella `.git` dentro `sito/`. |
| S6 | GSAP 3.13.0 incluso nel sito. | Informativa | **Nessuna azione.** Licenza in regola, nessuna vulnerabilità nota alla data della consegna, nessuna chiamata di rete nelle librerie. |
| S7 | Uso di `innerHTML` in `site.js`. | Informativa | **Corretto.** Non è più usato: il nastro scorrevole viene duplicato copiando gli elementi (`cloneNode`). |
| S8 | Link che aprono una nuova scheda. | Informativa | **Nessuna azione.** Tutti hanno `rel="noopener"`. La Referrer-Policy fa sapere ai siti esterni solo il dominio di provenienza. |
| S9 | Il carattere Fraunces era distribuito senza il testo della licenza. | Informativa | **Corretto.** `sorgenti/assets/fonts/OFL.txt` e `THIRD-PARTY-NOTICES.md`; nella pagina generata lo stile si apre con una nota su copyright e licenza. Fraunces non ha Reserved Font Name. |
| S10 | Metadati di foto, caratteri e commenti nel codice. | Informativa | **Nessuna azione.** Nessun dato EXIF o GPS nelle 9 foto WebP del sito, in `og-image.jpg` e nei JPG di partenza; nessuna informazione interna nei file. |
| S11 | Inserimento del sito in pagine altrui (clickjacking). | Informativa | **Corretto.** `frame-ancestors 'none'` e `X-Frame-Options: DENY` negli header. |
| S12 | Segreti (password, chiavi API, token) nel materiale consegnato. | – | **Nessuno trovato.** Il sito non ne ha bisogno. |
| S13 | Passaggio a pagina unica: i vecchi indirizzi `/storia/`, `/metodo/`, `/olio/`, `/privacy/` non esistono più. | Informativa | **Corretto.** Redirect permanenti (301) alle sezioni in `_redirects`, `vercel.json` e `.htaccess`, con e senza barra finale. GitHub Pages non li supporta. |
| S14 | Pagina generata a partire dalle sorgenti: rischio che la cartella pubblicata non corrisponda ai file modificati. | Informativa | **Corretto.** `controlla` rigenera il sito in una cartella temporanea e lo confronta byte per byte con `sito/`; il workflow di GitHub Pages esegue `controlla` e non pubblica se fallisce. |

**Content-Security-Policy della pagina.** Viene calcolata da `genera` a ogni esecuzione e non si scrive a mano:

```
default-src 'none'; script-src 'sha256-…'; style-src 'sha256-…'; img-src data:; font-src data:;
base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests
```

- `script-src` e `style-src` contengono l'impronta sha256 dell'unico script e dell'unico stile della pagina: qualsiasi altro script o stile, anche inserito di nascosto, viene bloccato. L'impronta cambia a ogni modifica di stile o animazioni e `genera` la ricalcola.
- `img-src data:` e `font-src data:`: immagini e caratteri funzionano solo se incorporati nella pagina; nessun altro server può essere contattato (`default-src 'none'` blocca anche le connessioni).
- Il blocco di dati strutturati per Google (`application/ld+json`) non è uno script eseguibile e resta com'è.
- La stessa regola è nel `<meta http-equiv="Content-Security-Policy">` di `sito/index.html`, che funziona anche sugli hosting senza header (es. GitHub Pages), e negli header HTTP, dove si aggiunge `frame-ancestors 'none'` (i browser non la accettano dentro la pagina).

**Header di sicurezza consegnati** (identici in `_headers`, `vercel.json` e `.htaccess`):

| Header | Valore | A cosa serve |
|---|---|---|
| Content-Security-Policy | La regola sopra, più `frame-ancestors 'none'` | Permette solo lo script e lo stile della pagina e le risorse incorporate. Blocca script iniettati, contenuti di terzi e moduli verso l'esterno. |
| Strict-Transport-Security | `max-age=31536000; includeSubDomains` | Il browser usa solo HTTPS per un anno, anche sui sottodomini. |
| X-Content-Type-Options | `nosniff` | Il browser non «indovina» il tipo dei file. |
| Referrer-Policy | `strict-origin-when-cross-origin` | Ai siti esterni arriva solo il dominio di provenienza, non la pagina. |
| Permissions-Policy | `camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()` | Disattiva funzioni del browser che il sito non usa. |
| X-Frame-Options | `DENY` | Impedisce l'inserimento del sito in pagine altrui, anche sui browser meno recenti. |
| Cross-Origin-Opener-Policy | `same-origin` | Isola la pagina dalle finestre di altri siti. |

**Redirect consegnati** (in `_redirects`, `vercel.json` e `.htaccess`): `/storia/` → `/#storia`, `/metodo/` → `/#metodo`, `/olio/` → `/#olio`, `/privacy/` → `/#privacy`, tutti permanenti (301), anche senza barra finale.

**Esito delle prove nel browser** con queste impostazioni, alle 2 larghezze, con e senza «riduci movimento», servita e aperta da file:

- 0 violazioni CSP;
- 0 errori JavaScript;
- 0 richieste fallite;
- 0 richieste oltre alla pagina stessa, quindi 0 verso domini esterni;
- 0 cookie, localStorage e sessionStorage vuoti;
- 0 immagini mancanti;
- animazioni, caratteri, campo di lavanda animato, ancore, apertura e chiusura dell'informativa e redirect funzionanti.
- tutti i link raggiungibili con il tasto Tab e visibili quando ricevono il focus; titoli e testi presenti per i lettori di schermo anche prima di scorrere la pagina (le comparse animate non usano `visibility: hidden`);
- link del piè di pagina e voci del menu con un'area cliccabile di almeno 44 px;
- informativa senza scorrimento orizzontale a 375 px anche con un indirizzo internet lungo scritto nel testo; stampando `/#privacy` si stampa solo l'informativa.

## 4. Privacy (GDPR) e obblighi informativi

| Tema | Stato alla consegna |
|---|---|
| Cookie e strumenti di tracciamento (art. 122 Codice Privacy, Linee guida Garante 10/06/2021) | **Conforme.** 0 cookie, memoria del browser vuota, nessun pixel, analytics o contenuto incorporato. Il banner non serve. |
| Dati verso terzi | **Nessuno** dal sito. Caratteri, librerie e foto sono dentro la pagina. Instagram è solo un link: il sito non invia alcun dato prima del clic. |
| Informativa privacy (artt. 13-14 GDPR) | **Aggiunta** nella stessa pagina (sezione `#privacy`), aperta dal link «Privacy» del piè di pagina e raggiungibile direttamente da `/#privacy` o dal vecchio indirizzo `/privacy/`. Copre i log dell'hosting, l'assenza di cookie, il link a Instagram, contatti e ordini via Instagram o email, destinatari, trasferimenti, diritti e reclamo al Garante. **Contiene segnaposto da compilare.** |
| Dati di contatto del titolare non dipendenti da Instagram (art. 12-13 GDPR) | **Predisposto:** segnaposto per l'email nell'informativa e nel piè di pagina. |
| Note legali (D.Lgs. 70/2003) e partita IVA (art. 35 DPR 633/1972) | **Predisposte:** riga legale nel piè di pagina, con nome, sede, partita IVA, REA ed email da compilare. |
| Minimizzazione dei dati | **Conforme.** Nessun modulo né account. Le foto sono senza GPS. I dati strutturati non contengono dati personali. |
| Hosting e fornitore della casella email come responsabili del trattamento (art. 28) e trasferimenti fuori UE (artt. 44-49) | **A carico del committente**: dipende dall'hosting e dal fornitore email scelti. Le opzioni sono già predisposte nelle sezioni 6 e 7 dell'informativa. |
| Contitolarità con Meta (statistiche del profilo Instagram) | **Da verificare** in base al tipo di account. Il paragrafo nell'informativa è da tenere o eliminare. |
| DPO, valutazione d'impatto, rappresentante UE | **Non applicabili** a questa attività, secondo la valutazione svolta. |

## 5. Rischi residui

1. **Il sito non va pubblicato senza compilare i segnaposto.** Se si pubblica senza compilare informativa e note legali, il sito resta senza gli elementi informativi obbligatori. `python3 scripts/sito.py controlla` blocca se rimane un `[DA COMPILARE` o il dominio di prova, e il workflow di GitHub Pages non pubblica in quel caso.
2. **`sito/` modificata a mano o non rigenerata.** Le modifiche vanno fatte solo in `sorgenti/`, seguite da `genera`. `controlla` segnala ogni differenza, ma chi carica i file senza lanciarlo può pubblicare una versione vecchia.
3. **Hosting senza header.** Su hosting che non permettono di impostare header, come GitHub Pages, resta attiva solo la CSP dentro la pagina. Mancano HSTS, la protezione contro l'inserimento in pagine altrui e i redirect dai vecchi indirizzi. Rischio basso, perché il sito non ha azioni da far compiere al visitatore.
4. **HSTS con `includeSubDomains`.** Dopo la prima visita, i browser rifiutano per un anno i sottodomini senza HTTPS. Va valutato prima di pubblicare (guida, punto 3.7).
5. **`.htaccess` non provato su un server reale.** Se l'hosting risponde «500», va disattivata la riga `Options -Indexes` nel programma che genera il file (guida, punto 3.5). Il redirect a HTTPS è disattivato di proposito: va attivato solo se l'hosting non lo fa già.
6. **Redirect dai vecchi indirizzi non provati sugli hosting reali.** Vanno controllati dopo la prima pubblicazione (guida, punto 4.2).
7. **Indirizzi inesistenti.** Il sito non ha una pagina «non trovata» propria: compare quella dell'hosting, e Cloudflare Pages mostra la pagina principale. Nessun rischio di sicurezza.
8. **Cookie dell'hosting.** Alcuni hosting o CDN impostano cookie propri, ad esempio di protezione anti-bot. Va controllato dopo la pubblicazione e, se presenti, i cookie vanno descritti nell'informativa.
9. **Indirizzo provvisorio.** Finché resta online, esiste una copia vecchia del sito su un account non controllato dal committente. Il trasferimento o lo spegnimento viene comunicato alla consegna (guida, punto 5).
10. **Link esterni.**
    - Il profilo Instagram è il contatto principale: se non è visibile da browser, ai visitatori resta solo l'email del piè di pagina.
    - Il link del credito di realizzazione nel piè di pagina porta a un sito esterno non gestito dal committente. Se in futuro non fosse più attivo, va rimosso.
11. **Modifiche future.** Ogni nuovo servizio (statistiche, contenuti incorporati, moduli, newsletter, vendita online) annulla le condizioni verificate qui. Prima di attivarlo vanno aggiornate informativa, consenso, CSP e programma di generazione (guida, punto 6.5).
12. **Testi nuovi non validati.** Il testo dell'informativa è una bozza e va fatto rileggere a un consulente. I testi tolti o spostati nel passaggio a pagina unica, e il link «Torna al sito», vanno approvati dalla titolare (`docs/modifiche-testi-one-page.md`).
13. **Temi legali fuori dal sito.** Restano da chiarire con commercialista e consulente regolatorio (guida, punto 7):
    - inquadramento fiscale;
    - vendita a distanza tramite messaggi;
    - regime del prodotto ed etichetta;
    - claim;
    - handle stampato sul packaging.

## 6. Responsabilità del committente dopo la consegna

Il sito è consegnato **senza manutenzione**. Dalla consegna sono a carico del committente:

- compilare i dati legali e l'informativa e farli verificare;
- far approvare alla titolare l'impaginazione a pagina unica;
- impostare il dominio con il comando `dominio`;
- prima di ogni pubblicazione, rigenerare `sito/` con `genera` e verificarla con `controlla`;
- scegliere un hosting adatto all'uso commerciale, firmare il DPA e indicare nell'informativa fornitore, conservazione dei log e trasferimenti;
- intestare dominio, hosting e Instagram all'attività, con autenticazione a due fattori;
- dopo la pubblicazione, controllare header, HTTPS, redirect e assenza di cookie (guida, punto 4);
- seguire la soluzione comunicata alla consegna per l'indirizzo provvisorio e aggiornare il link nella bio di Instagram;
- togliere i dati GPS e EXIF da ogni nuova foto;
- non inserire claim terapeutici;
- non modificare a mano `sito/`, la CSP o gli header: si rigenerano con `genera`;
- rivedere l'informativa almeno una volta l'anno e a ogni cambiamento di hosting, servizi o modalità di vendita;
- gestire le richieste privacy degli interessati entro un mese;
- se lo indica il consulente, tenere un semplice registro dei trattamenti.
