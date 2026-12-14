# Oasi Viola — brief e design system

Documento di riferimento per far evolvere il sito in modo coerente. La parte 1 dice **cosa** deve comunicare il sito e con quali limiti; la parte 2 descrive **com'è fatto davvero** (valori presi da `sorgenti/assets/css/site.css`, `sorgenti/assets/js/site.js` e `sorgenti/index.html`); la parte 3 riassume struttura, generazione del sito, sicurezza e privacy.

---

## Parte 1 — Brief

### Obiettivo
Sito **vetrina** (non un negozio online) di **Oasi Viola – Il Lavandeto di Silvia**: micro-produzione artigianale di olio essenziale di lavanda e di idrolato di lavanda. Deve far conoscere l'attività, trasmettere fiducia e portare al **contatto su Instagram, @oasi.viola**, canale di contatto principale (l'unica altra via è l'email obbligatoria della riga legale).
Chi visita deve percepire pace, autenticità, artigianalità e una persona reale dietro il prodotto.

### Vincoli
- **Nessun claim terapeutico o salutistico.** Si parla solo di qualità della produzione, artigianalità ed esperienza sensoriale. Nella sezione L'olio resta il disclaimer: «Prodotto artigianale per la profumazione e il benessere quotidiano. Nessuna finalità terapeutica.»
- Tono mai commerciale né aggressivo. Navigazione semplicissima: **una sola pagina** che si legge scorrendo, con un menu di ancore.
- **Solo prezzi e tariffe confermati dalla titolare.** **Niente telefono né email** come canali di contatto (unica eccezione: l'email obbligatoria nella riga legale del footer e nell'informativa privacy, da non togliere).
- **Nessuna quantità annua prodotta** (tolta su richiesta della titolare): solo "piccoli lotti", "produzione limitata".
- Da smartphone il bottone Instagram è sempre visibile (bottone fisso in basso a destra).
- Poche foto, centrali e leggere. Gallery, video e quotidianità restano su Instagram.
- **Nessun embed o iframe di Instagram/Meta, nessun analytics, nessun cookie**, quindi nessun banner. Font, librerie e foto sono incorporati nella pagina pubblicata.
- Solo italiano. Solo tema chiaro (niente modalità scura).
- Il sito pubblicato è **un solo file** (`sito/index.html`) che deve caricarsi bene anche da telefono e restare valido senza manutenzione (per questo foto WebP e non AVIF, nessuna dipendenza esterna).

### Struttura della pagina (one-page)
Dall'alto in basso, in `sorgenti/index.html`:

1. **Apertura** (`.hero#top`) — foto del campo al tramonto, testata con wordmark, menu e bottone Instagram; eyebrow «Oasi Viola · Il lavandeto di Silvia», unico `h1` «Essenza di natura.», sottotitolo e invito «Scrivimi su Instagram».
2. **Chi sono** — «Una piccola oasi.», breve presentazione.
3. **Nastro scorrevole** (banda scura): essenza di natura · raccolta a mano · distillazione lenta · piccoli lotti.
4. **Citazione** «La qualità viene prima della quantità. Ogni pianta ha il suo tempo.»
5. **La mia storia** (`#storia`) — «È cominciato tutto da un campo.»: racconto in prima persona con la foto della casetta, poi la foto circolare della cesta con «Dietro ogni boccetta c'è una persona.»; citazione «Non volevo produrre tanto. Volevo produrre bene.» Quanto raccontare della vita personale lo decide solo la titolare.
6. **Come coltivo e distillo** (`#metodo`) — «Quattro gesti, un anno di pazienza.»: 4 passi: (1) coltivo rispettando i cicli, 100–200 piantine seguite personalmente; (2) raccolgo a mano, al mattino; (3) distillo in corrente di vapore, lentamente, fino a sei ore; (4) imbottiglio in piccoli lotti, boccette da 10 ml confezionate a mano. Poi la citazione sulla trasparenza.
7. **L'olio** (`#olio`) — «Olio essenziale di lavanda.»: frase sui 10 ml con la foto della scatola; scheda 10 ml (Pianta: Lavanda Angustifoglia e Boscomare, **in tondo**, non in corsivo; Metodo: distillazione lenta in corrente di vapore, fino a circa 6 ore; Lotto: produzione annuale limitata; Prezzo e spedizione indicati nella scheda) con disclaimer e inviti «Ordina su Instagram» / «Come lo produco» (→ `#metodo`); blocco «Idrolato di lavanda» (flacone spray, dalla stessa distillazione, «Chiedimi la disponibilità»); citazione «Dieci millilitri, un anno di lavoro. È questa la misura.»
8. **Contatto** (`#contatto`) — «Mi trovi su Instagram.», una sola volta.
9. **Fascia con campo di lavanda animato**, **wordmark gigante** «oasiviola» e **footer** (descrizione, link Instagram, credito di realizzazione, riga legale con link Privacy).
10. **Informativa privacy** (`#privacy`, art. 13 GDPR) — nascosta, compare solo quando l'indirizzo finisce con `#privacy` (link nel footer); «← Torna al sito» porta a `#top` e la richiude.

I testi tolti o spostati per passare dalle vecchie pagine (Home, /storia/, /metodo/, /olio/, /privacy/, 404) alla pagina unica sono elencati in `docs/modifiche-testi-one-page.md`, da far approvare alla titolare. I vecchi indirizzi hanno un redirect 301 alla sezione corrispondente.

### Regole per i contenuti
- Solo **dati veri** confermati dalla titolare: 100–200 piante, raccolta a mano nelle prime ore del mattino, distillazione in corrente di vapore fino a circa 6 ore, boccette da 10 ml, piccoli lotti, idrolato dalla stessa distillazione. Non inventare numeri.
- Mai benefici terapeutici, cosmetici o curativi; niente termini farmaceutici ("principio attivo", "cura", "rimedio") né promesse di effetto.
- Ogni testo nuovo va **validato dalla titolare** prima della pubblicazione. I testi attuali sono già validati; le modifiche della pagina unica attendono approvazione.
- Prodotti futuri (olio di origano, olio di elicriso, sacchetti di lavanda essiccata) solo quando la titolare li conferma pronti (cioè etichettati).
- Naming: "Oasi Viola" brand principale, "Il Lavandeto di Silvia" secondario. Slogan: «Essenza di natura». Handle sempre **@oasi.viola** (con il punto).

### Tono di voce
Calmo, delicato, autentico, in **prima persona**, frasi brevi. Parole chiave: lentezza, cura, mani, mattino, pazienza, misura. Mai superlativi o urgenza commerciale ("ultimi pezzi!", "offerta"). Gli inviti sono gentili: «Scrivimi su Instagram», «Chiedimi la disponibilità», «Ordina su Instagram».

### Direzione visiva
Estetica da galleria: fondo panna caldo, serif monumentale, superfici piene con bordi sottili, alternanza netta chiaro/scuro, foto circolari che richiamano il bollino della scatola. Palette ricavata dal packaging reale: viola della scatola, lavanda dei fiori, ambra del vetro e del legno. Movimento lento ed elegante, mai frenetico, con alternativa statica completa per chi riduce le animazioni.

### Immagini
- Presenti: campo al tramonto (hero), casetta, fioritura, raccolta in cassetta, cesta all'alba, scatola + flacone, flacone + sacchetti, etichetta, idrolato spray, immagine 1200×630 per le condivisioni.
- Da completare: **distillatore in funzione** (passo 3 del metodo, oggi senza foto). Ritratto della titolare facoltativo, solo se lo desidera.
- Regole: originali orizzontali per la hero; **rimuovere EXIF/GPS** prima della pubblicazione (le foto possono rivelare la posizione di luoghi privati); nomi file descrittivi; WebP alla dimensione di visualizzazione ×2; foto in tutto ≤ 700 KB, hero ≤ 170 KB; `alt` descrittivo e `width`/`height` su ogni immagine.

### Evoluzioni possibili (non incluse ora)
Dominio dedicato con email, anteprima statica di Instagram che carica il contenuto solo al clic (con avviso), nuovi prodotti, form di contatto, WhatsApp, newsletter, blog, e-commerce, multilingua, recensioni. **Ognuna di queste, se raccoglie dati o usa servizi di terzi, richiede di aggiornare l'informativa privacy, la CSP e il generatore (`scripts/sito.py`) e, se servono, il consenso e il banner cookie.** Una pagina di errore 404 propria oggi non c'è: andrebbe prevista nel generatore.

---

## Parte 2 — Design system com'è implementato

### Stack
- HTML5 statico, nessuna dipendenza npm. Lingua `it`.
- Si lavora in `sorgenti/`: una pagina (`index.html`), un foglio di stile (`assets/css/site.css`), uno script (`assets/js/site.js`, JavaScript puro).
- **GSAP 3.13.0 + ScrollTrigger 3.13.0** minificati in `sorgenti/assets/js/` (licenza standard GSAP: mantenere l'header di licenza nei file).
- Font **Fraunces** variabile in `sorgenti/assets/fonts/`: `fraunces-normal.woff2`, `fraunces-italic.woff2`, subset latino (U+0000-00FF, U+0131, U+0152-0153, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2190-2199, U+2212, U+2733) con assi `opsz` e `wght` e tabella name completa; `@font-face` con `font-weight: 300 600` e `font-display: block` (i caratteri sono nella pagina e pronti in pochi decimi di secondo: niente lampo nel carattere di riserva). Licenza SIL OFL 1.1 in `assets/fonts/OFL.txt`, nessun Reserved Font Name. I file di partenza sono in `assets/fonts/originali/` e non finiscono nel sito.
- `python3 scripts/sito.py genera` produce `sito/index.html`, un unico file con tutto incorporato (vedi parte 3).
- Nessun cookie, nessuno storage nel browser, nessuna richiesta di rete oltre alla pagina e alla favicon locale fino al clic sul video. Le sole uscite sono link verso Instagram, le pagine privacy di Instagram e del Garante e il credito nel footer.

### Token colore (`:root`)
| Variabile | Valore | Uso |
|---|---|---|
| `--canvas` | `#efebe3` | sfondo pagina, fascia wordmark gigante |
| `--ink` | `#2b2430` | testo, bande scure `.band` |
| `--lavanda` | `#8b6fa3` | fondo bottoni `.btn-ig`, bordo bottone ghost, favicon |
| `--lavanda-testo` | `#62497a` | link, eyebrow, hover bottoni, focus, numeri dei passi |
| `--lavanda-chiara` | `#c9bad8` | nastro, eyebrow su scuro, wordmark gigante, hover ghost, polline |
| `--ambra` | `#5c4033` | solo disclaimer `.flag` |
| `--hairline` | `#ddd6ca` | bordi 1px |
| `--paper` | `#ffffff` | testo su scuro e sui bottoni, riquadro «In breve» dell'informativa |
| `--muted` | `#6f6659` | testo secondario, `dt`, testi piccoli del footer |

Colori scritti direttamente nel CSS/JS, fuori dai token:
- Sfondo hero e `.field-band`: gradiente `#e9e2f0 → #f2edf0 → #f5f1ec`.
- Velo sulla foto hero: `rgba(239,235,227,.94 → 0)` a 100° su desktop, verticale (180°) sotto 760px.
- Footer `#f4f1ea`; bordo del nastro `rgba(201,186,216,.25)`.
- Campo SVG: colline `#ddd3e6`, `#d5c9e2`; filari `#d8cce5`, `#cdbedd`, `#c0aed4`, `#b199c7`, `#a186bc`; fiori `#9c86b4`, `#8b6fa3`, `#7d5f97`, `#6f5289`; steli `#77876f`, `#8fa08a`; sole `#f6efe0`, `#f3ecdf`.

**Contrasti (WCAG, verificati):**
| Combinazione | Rapporto | Esito |
|---|---|---|
| ink su canvas | 12.64 | ok |
| lavanda-testo su canvas | 6.41 | ok |
| muted su canvas / su footer | 4.75 / 5.00 | ok |
| lavanda-chiara su ink | 8.23 | ok |
| paper su ink | 15.02 | ok |
| ambra su canvas | 7.90 | ok |
| **paper su lavanda (bottone)** | **4.29** | **sotto AA** per testo 14px |
| **lavanda-testo su lavanda-chiara (hover ghost)** | **4.18** | **sotto AA** |
| lavanda su canvas | 3.60 | accettabile solo perché non usato per testo |

Miglioria consigliata (non ancora applicata, cambia leggermente la resa): fondo bottoni in `--lavanda-testo` (bianco su `#62497a` = 7.63:1).

### Tipografia
- **Testo:** `--sans` = `'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif`, 17px, interlinea 1.65. **Inter non è incluso nel sito**: si vede il font di sistema. Se lo si vuole, va messo in `sorgenti/assets/fonts/` (licenza OFL, `@font-face` in `site.css`) e `genera` lo incorpora; va considerato il peso aggiunto alla pagina. Mai da CDN esterni.
- **Titoli** h1/h2/h3/h4: `--display` = `'Fraunces', 'Palatino Linotype', Palatino, Georgia, serif`, peso 400, `text-wrap: balance`.
  - h1 hero: `clamp(2.8rem, 9vw, 7rem)`, interlinea 1, spaziatura -0.02em, max 12ch sotto i 662px (due righe, «Essenza / di natura.»); da 662px nessun limite (una riga), così l'a capo non cambia quando Fraunces sostituisce il carattere di riserva.
  - h2 delle intestazioni di sezione (`.section-head h2`: storia, metodo, olio, privacy): `clamp(2.2rem, 6vw, 4.2rem)`, spaziatura -0.015em, max 16ch.
  - h2 «Una piccola oasi.» (`.h2-intro`): `clamp(1.8rem, 4vw, 2.6rem)`; h2 del contatto (`.h2-contact`): `clamp(1.8rem, 4vw, 2.8rem)`.
  - h3 di blocco «Dietro ogni boccetta…» e «Idrolato di lavanda.» (`.h2-split`): `clamp(1.7rem, 3.6vw, 2.4rem)`.
  - h3 dei passi: 1.35rem. Informativa: h3 `clamp(1.4rem, 2.6vw, 1.8rem)`, h4 1.15rem.
- **Gerarchia:** un solo h1 (hero); h2 per Chi sono, ogni sezione con id e il contatto; h3 per blocchi, passi e capitoli dell'informativa; h4 solo nell'informativa.
- **Wordmark:** Fraunces corsivo 500, 26px, colore ink (è testo: il logo vettoriale non esiste ancora).
- **Citazioni:** Fraunces corsivo 300, `clamp(1.7rem, 4.4vw, 3.2rem)`, interlinea 1.25, max 24ch.
- **Wordmark gigante** "oasiviola": corsivo 400, `clamp(34px, 19vw, 260px)`, lavanda-chiara, centrato nella fascia.
- **Eyebrow:** 12px maiuscolo, spaziatura .22em, peso 600, lavanda-testo (in hero: ink al 75%; su bande scure: lavanda-chiara).
- Altri: navigazione 14px / .06em; bottoni 14px, 600, .04em; `dt` 11px maiuscolo .16em; footer 13px (riga legale 12px); testo dei passi 15px muted; «Torna al sito» 14px / .06em.

### Layout
- `.wrap`: max 1100px, margini laterali 24px (8vw sotto 640px).
- Spaziatura verticale: `section, .blocco { padding: clamp(56px, 9vw, 104px) 0 }`. I capitoli `section.capitolo` (`#storia`, `#metodo`, `#olio`, `#privacy`) non hanno spaziatura propria: la danno i loro `.blocco`; `.blocco.section-flush` toglie il padding superiore. `.prose`: max 62ch.
- `.section-head .inner`: padding `clamp(40px, 6vw, 72px)` sopra e `clamp(36px, 5vw, 60px)` sotto, bordo sottile sotto.
- `.split`: griglia 5fr/7fr (`.rev` 7fr/5fr), gap `clamp(32px, 6vw, 72px)`, una colonna sotto 760px.
- `.step`: griglia 64px / 1fr / 180px, gap 28px; sotto 760px 40px / 1fr con miniatura sotto (max 280px).
- `.scheda dl`: due colonne, una sotto 480px.
- Footer: padding `56px 0 110px` (lo spazio sotto serve al bottone Instagram fisso).
- **Breakpoint:** 480 (scheda in colonna) · 640 (la navigazione si nasconde, senza menu alternativo; margini 8vw) · 720 (compare il bottone Instagram fisso) · 760 (griglie in colonna, velo verticale, passi compatti).
- Superfici piatte: niente ombre, niente angoli arrotondati tranne le foto circolari (`img.circle`). Unici gradienti: hero, velo, fascia del campo.

### Componenti (classi CSS in `sorgenti/index.html`)
- **Testata:** `.site-header` dentro la hero (non fissa), con `.wordmark` (→ `#top`), `.site-nav` (`aria-label="Navigazione principale"`, ancore `#storia` `#metodo` `#olio`, sottolineatura animata) e `.header-actions` con i link Instagram e Acquista impilati.
- **Bottoni:** `.btn-ig` (altezza minima 44px), varianti `.ghost`, `.magnetic`, `.sticky-ig` (fisso in basso a destra, solo sotto 720px; nel file sta subito dopo la hero, così sul telefono compare presto).
- **Hero:** `.hero#top` > `.hero-veil` + testata + `.hero-inner` (eyebrow, `h1#headline` con `aria-label` e parole già divise in `span.w-mask > span.w`, `.sub`, invito; gli elementi animati hanno `data-hero="1|2|3"`) + `.hero-media` > `img.hero-photo` (un solo file WebP 1440×1083, `fetchpriority="high"`, `object-position: center 60%`). Nel file la foto viene dopo i testi, così titolo e testi compaiono senza aspettarla; sotto i testi la tengono gli `z-index` (foto 0, velo 1, testi 3). `.hero-media` riceve la parallasse (GSAP), la foto lo zoom d'ingresso (CSS): sono due elementi distinti perché le due trasformazioni non si sovrascrivano.
- **Capitoli:** `section.capitolo#… [aria-labelledby]` > `header.section-head` > `.wrap.inner` (eyebrow + `h2` con id), poi blocchi `.blocco`.
- **Testo e foto:** `.eyebrow`, `.prose`, `.split` / `.split.rev`, `img.photo` (bordo sottile), `img.photo.circle`. Classi al posto degli stili inline: `.h2-intro`, `.h2-split`, `.h2-contact`, `.text-center`, `.contact-lead`, `.scheda-intro`, `.mt-24`, `.mt-28`, `.marquee-flat`.
- **Animazioni:** `.wipe` (rivelazione a tendina), `.reveal`, `.reveal-scale`.
- **Banda scura:** `.band` con `.marquee` / `#marquee-track`, oppure `.blocco` con `blockquote.quote` e `footer` (4 citazioni; una preceduta dall'eyebrow «Trasparenza»).
- **Metodo:** `.steps` / `.step` (`.n`, h3 + p, `.wipe.thumb`). Il passo 3 non ha foto. La miniatura di `flacone-sacchetti` è quadrata dentro un riquadro 4:3.
- **Scheda olio:** `.scheda dl/dt/dd` + `.flag` (disclaimer in ambra con bordo sinistro).
- **Campo e wordmark:** `.field-band` > `svg#field` (decorativo, `aria-hidden`) e `.giant-wrap` > `.giant#giant`.
- **Footer:** `.site-footer .cols`, `.footer-legal` (riga legale e link `#privacy`). I link del footer e le voci del menu hanno un'area cliccabile di 44px ottenuta con padding e margini negativi: l'impaginazione è la stessa di prima.
- **Informativa:** `section.capitolo.informativa#privacy` (`display: none`, `:target` → `block`), `.torna` (link a `#top`, target 44px, in alto e in fondo), `.legal` con `.updated`, `.summary`, `.table-wrap`; `.legal` ha `overflow-wrap: break-word` (un indirizzo lungo va a capo invece di allargare la pagina). In stampa, con `#privacy` aperto, si stampa solo l'informativa (`body:has(#privacy:target) > :not(#privacy)` nascosti).
- **Dati strutturati:** un JSON-LD con `@graph`: `LocalBusiness` (`@id …/#oasi-viola`, `sameAs` Instagram, senza indirizzo) e `Product` (`@id …/#prodotto-olio`, `url …/#olio`, con `Offer` per il prezzo dell'olio).
- Testata, footer e bottone fisso compaiono **una volta sola**.

### Animazioni
- **Accessibilità prima di tutto:** con `prefers-reduced-motion: reduce`, o se GSAP non si carica, `site.js` disegna il campo e si ferma (segnando comunque `oasi-anim-ready`); il CSS non applica l'ingresso della hero e disattiva lo scroll fluido e la transizione della navigazione. Il contenuto resta visibile anche senza JavaScript.
- **Ingresso della hero, in CSS puro** (solo sotto `prefers-reduced-motion: no-preference`), parte al primo rendering senza aspettare lo script:
  - parole del titolo da `translateY(115%) rotate(3deg)`, 1.1s, `cubic-bezier(0.165, 0.84, 0.44, 1)` (≈ power3.out), ritardi 0.15 / 0.24 / 0.33s;
  - elementi `[data-hero]` su di 24px, 0.9s, stessa curva, ritardi 0.55 / 0.65 / 0.75s, senza dissolvenza: sono visibili dal primo disegno (con una dissolvenza da opacità 0 Chrome li conterebbe come disegnati solo a fine animazione, e l'LCP su computer arriverebbe a oltre 2 s);
  - foto con zoom 1.07→1 in 2.4s, `cubic-bezier(0.215, 0.61, 0.355, 1)`;
  - `animation-fill-mode: backwards`: a fine animazione restano gli stili normali.
- **Hero allo scroll (GSAP):** parallasse del titolo (`yPercent: 18`, opacità fino a .35) e di `.hero-media` (`yPercent: 8`).
- **Campo SVG**, generato a ogni visita con `Math.random`: viewBox 1440×480, sole, 2 colline, 5 filari, 120 steli (46+40+34) da 7 fiori, 14 granelli di polline. Steli che oscillano ±1.6–4.2° (`sine.inOut`, 2.4–4.2s, infinito); polline alla deriva 7–14s; crescita steli allo scroll (`scaleY` da 0, `back.out(1.4)`, all'88% della finestra); parallasse filari `y: 14 + i*12`.
- **Comparse allo scroll:** `.reveal` su di 34px, 1s, all'84%; `.reveal-scale` da .86, 1.1s; `.wipe` `clip-path` dall'alto, 1.2s, `power4.inOut`, all'82%; `.step` da sinistra di 28px, .9s. Si anima `opacity`, non `autoAlpha`: con `visibility: hidden` gli elementi non ancora comparsi uscirebbero dall'albero di accessibilità e dall'ordine del tasto Tab. Se un elemento riceve il focus prima di comparire, la sua comparsa va subito alla fine (`focusin`).
- **Regola anti-sfarfallio:** le animazioni "from" (comparse, citazioni, crescita steli) si applicano solo agli elementi ancora sotto la finestra all'avvio dello script. Se la pagina si apre su un'ancora (`#olio`, `#privacy`…) conta anche la finestra dell'ancora.
- **Citazioni** (tutte le `blockquote.quote`): accese parola per parola (opacità .14→1) tra il 78% e il 30% della finestra.
- **Nastro:** contenuto duplicato con `cloneNode` che scorre del 50% in 26s, lineare. **Wordmark gigante:** fino a 8 px verso destra con lo scroll.
- **Bottoni magnetici:** seguono il mouse fino a 8px, ritorno `elastic.out(1, .4)`.
- A fine inizializzazione: `performance.mark('oasi-anim-ready')`, utile per i test automatici.
- Transizioni CSS: sottolineatura navigazione .35s `cubic-bezier(.22, 1, .36, 1)`; colore bottoni .3s.
- Gli script modificano gli stili solo via CSSOM (`element.style`, GSAP) o classi, mai `innerHTML` né `setAttribute('style', …)`: compatibile con la CSP a hash.

### Immagini e SEO
- 9 foto **WebP** senza EXIF in `sorgenti/assets/img/`: hero 1440×1083 (157,6 KB), foto delle sezioni alla risoluzione dell'originale (720×720, 900×1200, 900×1195), miniature dei passi 560×420 e 560×560. Totale 614,5 KB. `piante-fioritura` (molti piccoli fiori viola) è codificata con la conversione colore «sharp YUV», che tiene il viola a parità di peso. Una sola versione per foto, niente `srcset`. Gli originali JPG sono in `sorgenti/assets/img-originali/`.
- `og-image.jpg` 1200×630 JPG in `sorgenti/`, copiata accanto a `index.html`.
- Tutte con `alt` descrittivo e `width`/`height` reali; sotto la piega `loading="lazy" decoding="async"`.
- Favicon del rametto di lavanda in PNG quadrato da 128 × 128 px, collegata dalla home a `favicon.png` per la scansione di Google.
- Una sola pagina: `title`, `description`, `og:*`, canonical; URL assoluti sul dominio segnaposto `https://il-tuo-dominio.example`, da sostituire con `python3 scripts/sito.py dominio`. Sitemap con un solo URL.

---

## Parte 3 — Struttura, generazione, sicurezza e privacy

```
sorgenti/                 ← si modifica qui
  index.html
  assets/css/site.css  assets/js/  assets/fonts/ (+ OFL.txt, originali/)
  assets/img/*.webp    assets/img-originali/*.jpg (non pubblicate)
  og-image.jpg  favicon.svg  favicon.png  robots.txt  sitemap.xml  distillatore.mp4
sito/                     ← generata, SOLO questa cartella va pubblicata
  index.html  og-image.jpg  favicon.svg  favicon.png  robots.txt  sitemap.xml  distillatore.mp4
  _headers  _redirects   .htaccess
scripts/sito.py           ← genera | dominio | controlla | anteprima
docs/progettazione/       ← questo kit
README.md  GUIDA-MESSA-IN-PRODUZIONE.md  AGENTS.md  CLAUDE.md  THIRD-PARTY-NOTICES.md
```

### Generazione del sito (`python3 scripts/sito.py genera`)
Solo libreria standard di Python 3.8+. Partendo da `sorgenti/index.html`:

1. Il `<link rel="stylesheet">` diventa un `<style>` con `site.css`; i `url()` dei caratteri diventano `data:font/woff2;base64,…` e in testa allo stile si aggiunge la nota di licenza di Fraunces.
2. I `<link rel="preload">` delle sorgenti (utili solo all'anteprima di `sorgenti/`) vengono tolti: tutto è già nella pagina.
3. I tre `<script src>` (GSAP, ScrollTrigger, `site.js`) diventano **un solo `<script>` inline** alla fine del body, nell'ordine originale, con le intestazioni di licenza intatte.
4. `src` di `<img>` diventa un data URI. La favicon `favicon.png` mantiene un URL locale.
5. Il meta CSP delle sorgenti (a `'self'`) viene sostituito dalla CSP a hash (sotto). Il JSON-LD resta com'è.
6. Accanto a `index.html` vengono copiati `og-image.jpg`, `favicon.svg`, `favicon.png`, `robots.txt`, `sitemap.xml` e scritti `_headers`, `_redirects`, `.htaccess`, tutti da un unico elenco di header (`HEADER_FISSI`) e di redirect (`REDIRECT`).
7. Ordine nel file: head con CSS e caratteri → hero (testi, poi foto) → bottone Instagram fisso → contenuti → footer → informativa → script.
8. Uscita **deterministica** (stesse sorgenti → stessi byte). I file in `sito/` che non vengono più generati sono tolti, quelli nascosti (`.git`, `.well-known`, `.DS_Store`) lasciati stare.
9. `genera` si ferma con un errore, senza toccare `sito/`, se trova risorse esterne, `<script>` o `<style>` inline, `<link>` di tipo sconosciuto, `<script`/`</script`/`<!--` nei file JS, `</style` o `@import` nel CSS, file mancanti. A fine lavoro stampa i pesi e il budget delle foto.

`controlla` rigenera in una cartella temporanea e confronta byte per byte con `sito/`, poi cerca segnaposto, file mancanti, stili e script nell'HTML delle sorgenti, hash mancanti nella CSP, `sito/.git` e peso delle foto. `anteprima` serve `sito/` su `http://localhost:8000` con gli stessi header e redirect dell'hosting (`anteprima sorgenti` serve le sorgenti così come sono).

### Sicurezza
- **CSP del file unico** (meta, senza `frame-ancestors`): `default-src 'none'; script-src 'sha256-…'; style-src 'sha256-…'; img-src 'self' data:; font-src data:; connect-src 'self'; media-src blob:; base-uri 'none'; form-action 'none'; object-src 'none'; upgrade-insecure-requests`. Gli hash si ricalcolano a ogni `genera`. Negli header la stessa CSP più `frame-ancestors 'none'`, con HSTS (`max-age=31536000; includeSubDomains`), `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy` (camera, microfono, geolocalizzazione, pagamenti, USB, topics disattivati), `X-Frame-Options: DENY`, `Cross-Origin-Opener-Policy: same-origin`. **Non si scrivono a mano:** vanno cambiati in `scripts/sito.py` (`csp_per_meta`, `HEADER_FISSI`).
- Conseguenza della CSP: **niente attributi `style="..."`, niente `<script>` o `<style>` inline nelle sorgenti, niente gestori `on…=` né `javascript:`**. Il JSON-LD (`type="application/ld+json"`) è un blocco dati ed è ammesso.
- **Redirect 301** dai vecchi indirizzi: `/storia/` → `/#storia`, `/metodo/` → `/#metodo`, `/olio/` → `/#olio`, `/privacy/` → `/#privacy` (in `_redirects`, `.htaccess`).
- **Privacy:** il sito non usa cookie né storage, non ha form, non carica risorse di terzi. Restano i log tecnici dell'hosting (IP, user-agent), descritti nell'informativa `#privacy`. Nessun banner cookie necessario finché resta così.
- I dati legali (titolare, P.IVA, contatti per la privacy, hosting) sono 30 segnaposto `[DA COMPILARE: ...]` in `sorgenti/index.html`: `controlla` impedisce di pubblicare finché ne resta uno.

### Punti aperti
- Approvazione della titolare delle modifiche ai testi per la pagina unica (`docs/modifiche-testi-one-page.md`).
- Foto del distillatore in funzione (passo 3 del metodo).
- Logo vettoriale (oggi il wordmark è testo).
- Dominio definitivo (poi comando `dominio`, `genera`, Search Console, link in bio su Instagram).
- Verificare che il profilo Instagram sia pubblico e visibile anche da browser senza accesso, con nome, categoria e bio coerenti con il sito.
- Verificare che l'handle stampato su etichette e packaging sia @oasi.viola.
- Confermare il nome della varietà "Boscomare".
- Navigazione su mobile: oggi il menu sparisce sotto 640px (si naviga scorrendo). Se si aggiunge un menu, deve funzionare da tastiera e usare `aria-expanded`.
- Contrasto dei bottoni sotto AA (vedi sopra).
- Pagina 404 propria: oggi non c'è (decisione di consegna); andrebbe generata da `scripts/sito.py`.
