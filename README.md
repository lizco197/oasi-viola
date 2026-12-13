# Oasi Viola: sito vetrina

Questo pacchetto contiene il sito di **Oasi Viola, Il Lavandeto di Silvia**, pronto per essere pubblicato.

Il sito è **una pagina unica** che si legge scorrendo, divisa in sezioni: apertura, Chi sono, La mia storia, Come coltivo e distillo, L'olio (con l'idrolato), Contatto. L'informativa privacy è nella stessa pagina e compare cliccando «Privacy» nel piè di pagina. Il menu in alto porta alle sezioni.

È un sito **statico**: niente database, niente pannello di amministrazione, niente da installare sul server. Il sito non usa cookie, non traccia i visitatori e non carica nulla da servizi esterni. Il contatto principale è il profilo Instagram [@oasi.viola](https://www.instagram.com/oasi.viola/), presente solo come link; nel piè di pagina c'è anche l'email richiesta dalle note legali.

## Da dove iniziare

**Apri [GUIDA-MESSA-IN-PRODUZIONE.md](GUIDA-MESSA-IN-PRODUZIONE.md) e seguila nell'ordine.** La guida spiega:

- come far approvare alla titolare la nuova impaginazione (vedi [docs/modifiche-testi-one-page.md](docs/modifiche-testi-one-page.md));
- quali dati vanno inseriti prima di pubblicare (dominio, dati dell'attività, informativa privacy);
- come preparare e controllare il sito con il programma `scripts/sito.py`;
- come pubblicarlo sui servizi più comuni;
- cosa controllare dopo la pubblicazione e come modificarlo in futuro.

Prima di pubblicare, verifica i dati dell'attività, l'informativa e l'indirizzo pubblico. Il progetto usa ancora l'indirizzo di GitHub Pages nei metadati, nella sitemap e nell'informativa.

## Pubblicare su Cloudflare Workers da GitHub

Il file [wrangler.jsonc](wrangler.jsonc) configura il Worker `oasi-viola` per servire i file statici già generati in `sito/`. Il progetto usa HTML, CSS e JavaScript e non richiede la creazione di un nuovo progetto con C3.

1. Carica su GitHub `wrangler.jsonc` insieme al repository, inclusa la cartella `sito/`.
2. Nel pannello Cloudflare apri **Workers & Pages → Create application**, scegli **Import a repository** e seleziona il repository di Oasi Viola.
3. Imposta i campi della schermata di deploy.

   | Campo | Valore |
   |---|---|
   | Worker name | `oasi-viola`. Se ne scegli un altro, cambia anche `name` in `wrangler.jsonc`. |
   | Production branch | `main` |
   | Build command | Lascia vuoto. `sito/` è già generata e salvata in Git. |
   | Deploy command | `npx wrangler deploy` |
   | Path | `/`, la radice del repository |
   | Enable Preview builds | Puoi disattivarlo per il primo deploy. Con le anteprime disattivate, il campo Preview command non serve. |
   | Protect with Cloudflare Access | Per il sito pubblico lascia disattivato, oppure limita la protezione alle sole anteprime. |
   | API token | Lascia che Cloudflare lo crei. Se chiede un nome, usa `oasi-viola-deploy`. Il token rimane su Cloudflare. |

4. Avvia il deploy. Al termine apri l'indirizzo `workers.dev` mostrato da Cloudflare. Se usi un dominio tuo, collegalo dal progetto e usa quello come indirizzo definitivo.
5. Nelle sorgenti, sostituisci per intero `https://lizco197.github.io/oasi-viola` con il nuovo indirizzo senza barra finale in `sorgenti/index.html`, `sorgenti/robots.txt` e `sorgenti/sitemap.xml`. In questa migrazione va rimosso anche il percorso `/oasi-viola` del vecchio indirizzo. Aggiorna i riferimenti all'hosting nell'informativa e fai validare il testo.
6. Esegui `py scripts/sito.py genera` e `py scripts/sito.py controlla` su Windows, oppure usa `python3` al posto di `py`. Carica su GitHub le sorgenti aggiornate insieme a `sito/`. Cloudflare pubblica la nuova versione quando arriva su `main`.
7. Sul sito pubblicato verifica che la home si apra, che `/storia/` reindirizzi a `/#storia`, che il link Privacy apra l'informativa e che la risposta della home includa l'header `Content-Security-Policy`.

Per verificare Wrangler dal terminale senza effettuare un deploy, esegui `npx wrangler deploy --dry-run` dalla radice del progetto. [Configurazione Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/) · [Hosting di file statici](https://developers.cloudflare.com/workers/static-assets/binding/)

### Collegare Stripe Payment Links

Per attivare i pulsanti di acquisto servono i link pubblici di Stripe, uno per l'olio da 10 ml e uno per l'idrolato.

1. Nel pannello Stripe, apri **Payment Links** e crea un link di prova per ciascun prodotto con il prezzo approvato. Imposta la quantità selezionabile e, se spedisci, i paesi ammessi e le tariffe di spedizione. [Creare un link](https://docs.stripe.com/payment-links/create) · [Opzioni del checkout](https://docs.stripe.com/payment-links/customize)
2. Collega i due indirizzi ai pulsanti nella sezione `#olio` di `sorgenti/index.html` come normali link HTML. Il checkout si apre sul sito di Stripe. Prima di pubblicare, fai approvare i testi dei pulsanti e l'aggiornamento dell'informativa sui dati di acquisto.
3. Verifica in modalità di prova che ogni pulsante apra il prodotto giusto, che quantità, totale e spedizione corrispondano alla configurazione e che il pagamento di prova compaia nel pannello Stripe.
4. Quando il checkout è pronto, crea i link in modalità operativa e sostituisci quelli di prova nelle sorgenti. Rigenera e controlla `sito/`, poi carica entrambi su GitHub.


## Come è fatto

Il sito esiste in due forme:

- **`sorgenti/`**: i file **da modificare**, normali e leggibili (pagina, foglio di stile, animazioni, caratteri, foto).
- **`sito/`**: la cartella **da pubblicare**. Non si modifica a mano: la crea il programma `scripts/sito.py` partendo da `sorgenti/`.

Dentro `sito/` c'è un solo **`index.html` che contiene tutto**: testi, stile, carattere tipografico, animazioni e foto. Si può aprire con un **doppio clic** per vederlo sul computer, oppure mandarlo alla titolare perché lo apra dal telefono. Accanto ci sono solo file per i motori di ricerca (`robots.txt`, `sitemap.xml`), per le anteprime sui social (`og-image.jpg`), l'icona (`favicon.svg`) e le impostazioni di sicurezza per i vari hosting (`_headers`, `_redirects`, `vercel.json`, `.htaccess`).

**Dopo ogni modifica alle sorgenti va rilanciato `genera`**, altrimenti `sito/` resta alla versione precedente.

## Il programma `scripts/sito.py`

Serve **Python 3** (versione 3.8 o successiva), gratuito; non va installato nient'altro. La guida, al punto 2.5, spiega come installarlo su Windows e macOS e come aprire il terminale. Dalla cartella del pacchetto:

| Comando | A cosa serve |
|---|---|
| `python3 scripts/sito.py genera` | Crea (o ricrea) la cartella `sito/` dalle sorgenti e mostra quanto pesa. |
| `python3 scripts/sito.py dominio https://www.tuodominio.it` | Scrive il dominio definitivo nelle sorgenti. Dopo va lanciato `genera`. |
| `python3 scripts/sito.py controlla` | Controlla che `sito/` sia pronta da pubblicare. Si pubblica solo quando l'ultima riga dice «RISULTATO: OK». |
| `python3 scripts/sito.py anteprima` | Mostra il sito nel browser su `http://localhost:8000`, con le stesse impostazioni di sicurezza dell'hosting. `Ctrl+C` per fermare. |

Su Windows, al posto di `python3` di solito si scrive `py`.

## Struttura del pacchetto

```
README.md                         questo file
GUIDA-MESSA-IN-PRODUZIONE.md      la guida da seguire per pubblicare (inizia da qui)
THIRD-PARTY-NOTICES.md            licenze dei componenti di terze parti
wrangler.jsonc                    configurazione Cloudflare Workers per pubblicare sito/
AGENTS.md, CLAUDE.md              regole per chi modifica il sito con un assistente AI
.gitignore, .gitattributes        impostazioni per Git (servono se il pacchetto va su Git)
.github/workflows/                pubblicazione su GitHub Pages (si avvia a mano)

sorgenti/                         <- I FILE DA MODIFICARE
  index.html                      la pagina, con tutti i testi e l'informativa privacy
  assets/css/site.css             il foglio di stile
  assets/js/                      le animazioni (site.js) e la libreria GSAP
  assets/fonts/                   il carattere tipografico Fraunces e la sua licenza
  assets/img/                     le foto usate dal sito (formato WebP)
  assets/img-originali/           le foto di partenza in JPG (non finiscono nel sito)
  og-image.jpg favicon.svg robots.txt sitemap.xml

sito/                             <- L'UNICA CARTELLA DA PUBBLICARE (generata, non modificarla a mano)
  index.html                      tutto il sito in un file
  og-image.jpg favicon.svg robots.txt sitemap.xml
  _headers _redirects vercel.json .htaccess   impostazioni di sicurezza e redirect per i diversi hosting

scripts/
  sito.py                         genera, dominio, controlla, anteprima

docs/
  modifiche-testi-one-page.md     testi tolti o spostati per la pagina unica: da far approvare alla titolare
  verifica-sicurezza-e-privacy.md riepilogo delle verifiche di sicurezza e privacy
  progettazione/                  brief, design system e istruzioni per assistenti AI
```

Si pubblica **solo il contenuto della cartella `sito/`**. Gli altri file servono a te e a chi ti aiuta: non vanno caricati sul sito.

`.htaccess` è un file "nascosto" e su Mac non si vede nel Finder: premi `Cmd + Maiusc + .` per mostrarlo. La guida spiega quando serve.

## Avvertenza

Il sito viene consegnato **senza servizio di manutenzione**. Pubblicazione, aggiornamenti e verifiche periodiche sono a carico di chi lo riceve. Per i dettagli vedi il punto 12 della guida.
