# Istruzioni per assistenti di programmazione AI

Valgono per qualsiasi assistente AI che modifichi questo progetto. Leggile per intero prima di toccare un file.

## Il progetto
Sito vetrina statico di **Oasi Viola – Il Lavandeto di Silvia**, micro-produzione artigianale di olio essenziale di lavanda e idrolato. È una **pagina unica (one-page) a sezioni**, in HTML/CSS/JS puro, senza dipendenze npm. Contatto principale: Instagram [@oasi.viola](https://www.instagram.com/oasi.viola/), solo come link (più l'email obbligatoria della riga legale e dell'informativa).

Il sito esiste in due forme:

- `sorgenti/` contiene i **file da modificare**, normali e leggibili;
- `sito/` è **generata** da `python3 scripts/sito.py genera` ed è l'unica cartella da pubblicare. Contiene un solo `index.html` con dentro tutto (CSS, caratteri, script, foto), più pochi file per motori di ricerca, social e hosting.

```
sorgenti/                        ← SI MODIFICA SOLO QUI
  index.html                     la pagina unica (percorsi assoluti /assets/...)
  assets/css/site.css            unico foglio di stile (token colore in :root)
  assets/js/site.js              animazioni allo scroll e campo SVG; usa GSAP
  assets/js/gsap.min.js, ScrollTrigger.min.js   GSAP 3.13.0 (non modificare)
  assets/fonts/                  Fraunces (subset latino) + OFL.txt
  assets/fonts/originali/        file da cui è ricavato il subset (non inclusi nel sito)
  assets/img/*.webp              foto incluse nel sito
  assets/img-originali/*.jpg     foto di partenza (non incluse nel sito)
  og-image.jpg favicon.svg favicon.png robots.txt sitemap.xml distillatore.mp4
sito/                            ← GENERATA: non modificarla mai a mano
  index.html                     tutto incluso, CSP a hash
  og-image.jpg favicon.svg favicon.png robots.txt sitemap.xml distillatore.mp4
  _headers _redirects .htaccess   header e redirect per i diversi hosting
scripts/sito.py                  genera | dominio <url> | controlla | anteprima [sito|sorgenti]
docs/progettazione/              brief, design system, istruzioni di ruolo
docs/modifiche-testi-one-page.md testi tolti o spostati nel passaggio a pagina unica (da approvare)
GUIDA-MESSA-IN-PRODUZIONE.md     passi per pubblicare
```

`scripts/sito.py` usa solo la libreria standard di Python 3.8 o successivo. Comandi, dalla cartella principale (su Windows `py` al posto di `python3`):

| Comando | Cosa fa |
|---|---|
| `python3 scripts/sito.py genera` | Ricrea `sito/` dalle sorgenti: incorpora CSS, caratteri, script e foto, calcola gli hash della CSP, scrive `_headers`, `_redirects`, `.htaccess`. Uscita deterministica (stesse sorgenti, stessi byte). |
| `python3 scripts/sito.py dominio https://dominio-vero.it` | Sostituisce il dominio in `sorgenti/index.html`, `robots.txt` e `sitemap.xml`. Poi va lanciato `genera`. |
| `python3 scripts/sito.py controlla` | Termina con errore se: restano `[DA COMPILARE` o `il-tuo-dominio.example`; `sito/` non corrisponde byte per byte alle sorgenti; mancano file essenziali; in `sorgenti/index.html` ci sono `style=`, gestori `on…=` o `javascript:`; uno script o stile della pagina non ha il suo hash nella CSP; c'è `sito/.git`. Avvisa se le foto superano il budget. |
| `python3 scripts/sito.py anteprima [sito\|sorgenti]` | Server locale su `http://localhost:8000` (`--porta` per cambiarla). Con `sito` (predefinito) applica gli stessi header e redirect dell'hosting. |

La pagina è una sola: la navigazione usa le ancore `#storia`, `#metodo`, `#olio`; `#contatto` e `#privacy` sono le altre sezioni con id, `#top` è l'inizio. L'informativa privacy è la sezione `#privacy`, nascosta finché non è il bersaglio dell'indirizzo (`.informativa:target`, solo CSS). I vecchi indirizzi `/storia/`, `/metodo/`, `/olio/`, `/privacy/` hanno un redirect 301 alla sezione.

Brief, regole sui contenuti e design system reale: `docs/progettazione/brief-e-design-system.md`. Istruzioni per ruolo (designer, copywriter, SEO, sicurezza e privacy): `docs/progettazione/istruzioni-ai/`.

## Regole non negoziabili
1. **Testi validati.** I testi visibili sono approvati dalla titolare: non riscriverli, accorciarli o "migliorarli" senza richiesta esplicita. Un testo nuovo va consegnato come bozza da validare. I testi tolti o spostati nel passaggio a pagina unica sono elencati in `docs/modifiche-testi-one-page.md` e attendono l'approvazione della titolare: non aggiungerne altri senza aggiornare quel file.
2. **Nessun claim terapeutico o salutistico** (niente "rilassa", "cura", "rimedio", "principio attivo", promesse di effetto). Il disclaimer della sezione L'olio resta com'è. Pubblicare solo i prezzi e le tariffe approvati dalla titolare. Niente quantità annue e nessun numero non confermato.
3. **Contatto solo Instagram**, sempre `@oasi.viola` con il punto. Nessun telefono, email, form o WhatsApp senza richiesta esplicita, eccetto l'email della riga legale nel footer e dell'informativa privacy: è obbligatoria e non va tolta.
4. **Zero cookie, zero storage, zero tracking, zero risorse di terzi.** Niente analytics, pixel, embed (Instagram, YouTube, Maps), font o librerie da CDN: `genera` rifiuta ogni risorsa esterna. Se la titolare chiede di aggiungerne: prima va aggiornata l'informativa (sezione `#privacy` di `sorgenti/index.html`), poi va previsto il consenso preventivo (banner) o il caricamento solo al clic, poi vanno adattati la CSP e il generatore (regola 6). Segnalalo sempre.
5. **Niente stili o script dentro l'HTML delle sorgenti.** Vietati attributi `style="..."`, `<style>` e `<script>` inline eseguibili, gestori `on…=` e indirizzi `javascript:`. Gli stili vanno in classi in `site.css`, gli script in file `.js` sotto `sorgenti/assets/js/`, collegati con `<script src="...">` senza altri attributi. In JavaScript usa `classList` o `element.style`, mai `setAttribute('style', …)` né `innerHTML`. Il JSON-LD (`type="application/ld+json"`) è ammesso e resta com'è. I file `.js` non possono contenere `<script`, `</script` o `<!--`; `site.css` non può contenere `</style` né `@import`: `genera` si ferma.
6. **CSP e header sono generati, mai scritti a mano.** `genera` calcola l'hash sha256 dell'unico `<script>` e dell'unico `<style>` e scrive la stessa politica nel `<meta http-equiv="Content-Security-Policy">` di `sito/index.html` e, con in più `frame-ancestors 'none'`, in `_headers` e `.htaccess`. La CSP è definita in `csp_per_meta()` e gli altri header nel dizionario `HEADER_FISSI` di `scripts/sito.py`; i redirect nella tupla `REDIRECT`. Politica attuale: `default-src 'none'; script-src 'sha256-…'; style-src 'sha256-…'; img-src 'self' data:; font-src data:; connect-src 'self'; media-src blob:; base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests`. Mai `'unsafe-inline'`, `'unsafe-eval'` o `*`. Il meta CSP in `sorgenti/index.html` (a `'self'`) serve solo all'anteprima delle sorgenti e viene sostituito da `genera`.
7. **Foto ottimizzate e senza EXIF/GPS.** WebP in `sorgenti/assets/img/` (non AVIF: iOS prima della 16.4 non lo legge), un solo file per immagine, niente `srcset` (nel file unico verrebbero incluse tutte le versioni). Dimensione = massima dimensione di visualizzazione ×2, senza superare l'originale: miniature dei passi 560 px, foto delle sezioni alla risoluzione dell'originale (720-900 px), hero 1440 × 1083. **Budget:** foto incluse ≤ 700 KB in tutto, hero ≤ 170 KB (`genera` e `controlla` avvisano). `alt` descrittivo, `width`/`height` uguali alle dimensioni reali del file, `loading="lazy" decoding="async"` sotto la piega, `fetchpriority="high"` solo sulla hero. Gli originali vanno in `sorgenti/assets/img-originali/`, che non viene pubblicata. `og-image.jpg` resta JPG 1200 × 630.
8. **Animazioni accessibili e senza sfarfallio.** Con `prefers-reduced-motion: reduce` niente animazioni: in `site.js` lo script disegna il campo e si ferma, il CSS disattiva l'ingresso della hero e lo scroll fluido. Il contenuto resta visibile senza JavaScript. L'ingresso della hero è in CSS puro (parole già divise nel markup in `span.w-mask > span.w`, `h1` con `aria-label`). In `site.js` nessuna animazione "from" su elementi già in vista o sopra la finestra all'avvio; le comparse animano `opacity`, mai `autoAlpha`/`visibility` (gli elementi non ancora comparsi devono restare nell'albero di accessibilità e raggiungibili con Tab; con il focus la comparsa va subito alla fine); le citazioni si gestiscono per classe (`blockquote.quote`, sono più di una); a fine inizializzazione `performance.mark('oasi-anim-ready')`.
9. **Design coerente:** solo i token colore di `:root`; testo su chiaro in `--lavanda-testo`; contrasto ≥ 4.5:1; target touch ≥ 44px; un solo `h1` (quello della hero); ogni sezione ha un `h2` con la sua eyebrow; solo tema chiaro.
10. **Nessun segreto nel progetto** (token, chiavi, `.env`). Il sito non ne ha bisogno.
11. Il credito di realizzazione nel footer va lasciato com'è, salvo richiesta esplicita della titolare.
12. **Segnaposto:** i dati legali sono `[DA COMPILARE: ...]` (30, tutti in `sorgenti/index.html`) e il dominio è `https://il-tuo-dominio.example`. Non inventare valori: chiedili. Il dominio si imposta con `python3 scripts/sito.py dominio https://dominio-vero.it`.
13. **`sito/` non si modifica mai a mano.** Dopo **ogni** modifica in `sorgenti/` (o in `scripts/sito.py`) va rilanciato `genera`, e `sito/` va salvata (e versionata) insieme alle sorgenti: Cloudflare Workers pubblica la `sito/` presente nel repository.

## Sezione nuova
Copia un blocco `<section class="capitolo" id="..." aria-labelledby="...">` esistente in `sorgenti/index.html`, con `header.section-head` (eyebrow + `h2` con id) e blocchi `.blocco`. Usa un id unico, aggiungi l'ancora alla `.site-nav` solo se serve e se ci sta (sotto 640px la navigazione è nascosta). Non serve aggiornare la sitemap (resta un solo URL). Un testo nuovo è una bozza da validare (regola 1).

## Controlli da eseguire
1. `python3 scripts/sito.py genera`, poi `python3 scripts/sito.py controlla`. Prima della consegna dei dati, `controlla` termina con «NON PRONTO» **solo** per i due controlli dei segnaposto (dati da compilare e dominio): tutti gli altri devono dire `ok`. Dopo la compilazione deve terminare con «RISULTATO: OK».
2. `python3 scripts/sito.py anteprima` e apri `http://localhost:8000` (stessi header e redirect dell'hosting). Apri anche `sito/index.html` con doppio clic: deve funzionare uguale.
3. Giro manuale:
   - console del browser senza errori, in particolare senza violazioni CSP, e nessuna richiesta di rete oltre la pagina e la favicon locale finché non viene aperto il video;
   - ancore `#storia`, `#metodo`, `#olio` e il bottone «Come lo produco»; link «Privacy» del footer che apre l'informativa e «Torna al sito» che la richiude; `/storia/` nell'anteprima che porta a `/#storia`;
   - larghezze 375px, 768px, 1280px: niente scroll orizzontale, bottone Instagram fisso visibile su mobile;
   - con "riduci movimento" attivo: nessuna animazione, contenuto tutto visibile;
   - pagina aperta direttamente su un'ancora (es. `/#olio`): niente di nascosto nella finestra.
4. Facoltativo, se c'è Playwright: automatizza i punti 2 e 3 (console, eventi `securitypolicyviolation`, richieste di rete, presenza di `performance.mark('oasi-anim-ready')`, scroll completo con e senza `reducedMotion`).
5. Riepiloga sempre i file modificati e qualsiasi impatto su testi, privacy, CSP o peso delle foto (riporta il riepilogo stampato da `genera`).
