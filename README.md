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

Prima di pubblicare, verifica i dati dell'attività, l'informativa e l'indirizzo pubblico. L'indirizzo definitivo del progetto è https://oasiviola.com/.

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

4. Aggiungi **oasiviola.com** allo stesso account Cloudflare del Worker e copia i nameserver assegnati. Dopo l'attivazione del dominio su Aruba, imposta quei nameserver da **Gestione DNS e Name Server**. Se usi posta sul dominio, controlla prima che i relativi record siano presenti anche su Cloudflare. [Configurazione DNS di Cloudflare](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/) · [Cambio nameserver su Aruba](https://guide.aruba.it/hosting-e-domini/gestione-dns/gestione-name-server-e-record/gestire-name-server)
5. Quando la zona **oasiviola.com** risulta **Active** in Cloudflare, carica su GitHub le modifiche a `wrangler.jsonc`, `sorgenti/` e `sito/`. Il deploy da `main` collega il dominio dichiarato in `wrangler.jsonc` al Worker. L'indirizzo `workers.dev` resta disponibile durante il passaggio. [Domini personalizzati di Workers](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/)
6. Su `https://oasiviola.com/` verifica che si aprano la home, l'informativa e `/sitemap.xml`, che `/storia/` porti a `/#storia` e che la home includa l'header `Content-Security-Policy`.
7. Nel pannello Stripe Live aggiorna l'indirizzo del sito e dell'informativa pubblica (`https://oasiviola.com/#privacy`). Se usi il ritorno automatico dopo il pagamento, aggiorna **After payment** a `https://oasiviola.com/#olio`. Verifica il dominio in Search Console e invia `sitemap.xml`. [Ritorno dopo il pagamento](https://docs.stripe.com/payment-links/post-payment) · [Sitemap in Search Console](https://support.google.com/webmasters/answer/7451001)

Per verificare Wrangler dal terminale senza effettuare un deploy, esegui `npx wrangler deploy --dry-run` dalla radice del progetto. [Configurazione Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/) · [Hosting di file statici](https://developers.cloudflare.com/workers/static-assets/binding/)

Aggiorna `lastmod` in `sorgenti/sitemap.xml` con la data reale quando cambi in modo significativo la pagina o i suoi dati strutturati.

### Collegare Stripe Payment Links

I pulsanti **Acquista** nella testata e nella sezione `#olio` collegano l'olio da 10 ml al checkout Stripe in modalità operativa. L'idrolato si presenta nella stessa sezione con il contatto Instagram. Se cambia il prezzo dell'olio o la tariffa di spedizione, aggiorna Stripe e la scheda visibile in `sorgenti/index.html`. Nei dati per Google, aggiorna `offers.price` quando cambia il prezzo e `hasShippingService.shippingConditions.shippingRate.value` quando cambia la tariffa. Se l'olio si esaurisce, aggiorna la scheda visibile e imposta `offers.availability` a `https://schema.org/OutOfStock`, in accordo con la disponibilità su Stripe.

1. In Stripe, apri il link dell'olio in **Payment Links → ⋯ → Edit**. In **Options**, abilita **Collect customer addresses → Billing and shipping addresses**. Scegli i paesi in cui spedisci e aggiungi l'eventuale tariffa. [Indirizzi e spedizione](https://docs.stripe.com/payment-links/customize#collect-customer-addresses-and-phone-numbers)
2. **Acquista** apre Stripe in una nuova scheda. Se vuoi anche un ritorno automatico dopo il pagamento, nella scheda **After payment** imposta il reindirizzamento all'indirizzo pubblico del sito con `#olio`. [Conferma e reindirizzamento](https://docs.stripe.com/payment-links/post-payment)
3. Apri `sito/index.html` o avvia `py scripts/sito.py anteprima` e vai a `http://localhost:8000/#olio`. Verifica prodotto, prezzo, quantità e spedizione sul checkout che si apre. Per simulare un pagamento, apri invece il link dell'olio nella sandbox e usa la carta di prova **4242 4242 4242 4242**, una scadenza futura e un CVC di tre cifre. Controlla che il pagamento simulato compaia nel pannello Stripe in modalità Test. [Test Stripe](https://docs.stripe.com/testing)
4. In modalità Test Stripe non invia automaticamente la ricevuta al cliente. Per i pagamenti reali abilita **Settings → Business → Customer emails → Successful payments**. [Ricevute Stripe](https://docs.stripe.com/receipts#automatic)
5. Prima della pubblicazione, fai approvare l'informativa sui dati di acquisto. Se il link operativo cambia, aggiorna entrambi i pulsanti in `sorgenti/index.html`, mantieni `?locale=it` e poi esegui `genera` e `controlla`. [Payment Links](https://docs.stripe.com/payment-links/create)

## Come è fatto

Il sito esiste in due forme:

- **`sorgenti/`**: i file **da modificare**, normali e leggibili (pagina, foglio di stile, animazioni, caratteri, foto).
- **`sito/`**: la cartella **da pubblicare**. Non si modifica a mano: la crea il programma `scripts/sito.py` partendo da `sorgenti/`.

Dentro `sito/` c'è un solo **`index.html` che contiene tutto**: testi, stile, carattere tipografico, animazioni e foto. Si può aprire con un **doppio clic** per vederlo sul computer, oppure mandarlo alla titolare perché lo apra dal telefono. Accanto ci sono solo file per i motori di ricerca (`robots.txt`, `sitemap.xml`), per le anteprime sui social (`og-image.jpg`), per la scheda prodotto di Google (`assets/img/flacone-sacchetti.webp`), l'icona quadrata per Google (`favicon.png`), il suo originale (`favicon.svg`), il video del distillatore (`distillatore.mp4`, caricato al clic) e le impostazioni di sicurezza per i vari hosting (`_headers`, `_redirects`, `.htaccess`).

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

sorgenti/                         <- I FILE DA MODIFICARE
  index.html                      la pagina, con tutti i testi e l'informativa privacy
  assets/css/site.css             il foglio di stile
  assets/js/                      le animazioni (site.js) e la libreria GSAP
  assets/fonts/                   il carattere tipografico Fraunces e la sua licenza
  assets/img/                     le foto usate dal sito (formato WebP)
  assets/img-originali/           le foto di partenza in JPG (non finiscono nel sito)
  og-image.jpg favicon.svg favicon.png robots.txt sitemap.xml distillatore.mp4

sito/                             <- L'UNICA CARTELLA DA PUBBLICARE (generata, non modificarla a mano)
  index.html                      tutto il sito in un file
  og-image.jpg favicon.svg favicon.png robots.txt sitemap.xml distillatore.mp4
  _headers _redirects .htaccess   impostazioni di sicurezza e redirect per i diversi hosting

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
