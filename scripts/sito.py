#!/usr/bin/env python3
"""
Oasi Viola - strumento unico per preparare, controllare e provare il sito.

Il sito si modifica SOLO in sorgenti/ (file normali e leggibili). Questo programma
ne ricava la cartella sito/, l'unica da pubblicare: un solo index.html che contiene
tutto (stile, caratteri, animazioni, foto) piu' pochi file accessori per l'hosting.

Serve solo Python 3.8 o successivo, senza installare nient'altro.
Uso, dalla cartella principale del pacchetto:

  python3 scripts/sito.py genera
      ricrea sito/ dalle sorgenti e stampa i pesi dei file.

  python3 scripts/sito.py dominio https://www.tuodominio.it
      scrive il dominio definitivo nelle sorgenti (dopo va rilanciato "genera").

  python3 scripts/sito.py controlla
      controlla che sito/ sia pronta da pubblicare; termina con errore se non lo e'.

  python3 scripts/sito.py anteprima [sito|sorgenti]
      mostra il sito nel browser su http://localhost:8000 (Ctrl+C per fermare).
      Senza argomento mostra sito/; "sorgenti" mostra i file da modificare.

Su Windows al posto di "python3" di solito si scrive "py".

Non modificare a mano i file dentro sito/: vengono riscritti a ogni "genera".
"""

import argparse
import base64
import gzip
import hashlib
import html
import http.server
import json
import re
import sys
import tempfile
import urllib.parse
from pathlib import Path

# ---------------------------------------------------------------------------
# Impostazioni
# ---------------------------------------------------------------------------

RADICE = Path(__file__).resolve().parent.parent
SORGENTI = RADICE / "sorgenti"
SITO = RADICE / "sito"

DOMINIO_SEGNAPOSTO = "https://il-tuo-dominio.example"
DATI_SEGNAPOSTO = "[DA COMPILARE"

# File copiati cosi' come sono da sorgenti/ a sito/, accanto a index.html
FILE_COPIATI = ("og-image.jpg", "favicon.svg", "robots.txt", "sitemap.xml")

# File delle sorgenti in cui compare il dominio del sito
FILE_CON_DOMINIO = ("index.html", "robots.txt", "sitemap.xml")

# Redirect permanenti (301) dai vecchi indirizzi delle pagine interne alle sezioni
# della pagina unica. GitHub Pages non li supporta (vedi la guida).
REDIRECT = (
    ("/storia/", "/#storia"),
    ("/metodo/", "/#metodo"),
    ("/olio/", "/#olio"),
    ("/privacy/", "/#privacy"),
)

# Pesi massimi delle foto incluse nella pagina (in KB da 1024 byte): oltre, "genera"
# e "controlla" avvisano. Si misura il file della foto, prima della codifica base64.
BUDGET_FOTO = 700 * 1024
BUDGET_HERO = 170 * 1024

# Header HTTP di sicurezza: l'UNICO elenco, da cui nascono _headers, vercel.json,
# .htaccess e gli header dell'anteprima. La Content-Security-Policy si aggiunge in
# testa (vedi header_http) perche' contiene gli hash calcolati a ogni "genera".
HEADER_FISSI = {
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), browsing-topics=()",
    "X-Frame-Options": "DENY",
    "Cross-Origin-Opener-Policy": "same-origin",
}

# Nota di licenza del carattere Fraunces, messa in testa allo stile incorporato
# (nella cartella pubblicata non c'e' OFL.txt). Si aggiunge solo se site.css non
# ne contiene gia' una.
NOTA_LICENZA_FONT = (
    "/*! Carattere Fraunces - Copyright 2020 The Fraunces Project Authors "
    "(https://github.com/undercasetype/Fraunces).\n"
    "    Licenza: SIL Open Font License 1.1 (https://openfontlicense.org); "
    "testo completo in sorgenti/assets/fonts/OFL.txt.\n"
    "    I caratteri incorporati qui sotto sono un subset latino dei file in "
    "sorgenti/assets/fonts/originali/; Fraunces non ha Reserved Font Name. */\n"
)

# Tipi dei file che possono essere incorporati come data URI
TIPI_INCORPORABILI = {
    ".webp": "image/webp",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".avif": "image/avif",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".woff2": "font/woff2",
    ".woff": "font/woff",
    ".ttf": "font/ttf",
    ".otf": "font/otf",
}

# Tipi per l'anteprima (server locale)
TIPI_ANTEPRIMA = dict(TIPI_INCORPORABILI)
TIPI_ANTEPRIMA.update({
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json",
    ".txt": "text/plain; charset=utf-8",
    ".xml": "application/xml",
    ".svg": "image/svg+xml",
})
TIPI_COMPRIMIBILI = ("text/", "application/json", "application/xml", "image/svg+xml")

# Indirizzo della pagina accettato da "dominio": https://nome.dominio (porta facoltativa)
RE_DOMINIO = re.compile(
    r"^https://"
    r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
    r"(?:[a-z]{2,63}|xn--[a-z0-9-]{1,59})"
    r"(?::[0-9]{1,5})?$"
)


class ErroreSorgenti(Exception):
    """Problema nelle sorgenti che impedisce di generare il sito."""


# ---------------------------------------------------------------------------
# Funzioni di servizio
# ---------------------------------------------------------------------------

def kb(n):
    """Byte -> testo in KB (1024 byte) con la virgola decimale."""
    return ("%.1f KB" % (n / 1024)).replace(".", ",")


def relativo(percorso):
    """Percorso da mostrare nei messaggi, relativo alla cartella del pacchetto."""
    try:
        return Path(percorso).resolve().relative_to(RADICE).as_posix()
    except ValueError:
        return str(percorso)


def leggi_testo(percorso):
    """Legge un file di testo UTF-8 e porta gli a capo in stile Unix (\\n).

    Gli a capo uniformi servono agli hash della Content-Security-Policy: il browser
    calcola l'hash dopo aver trasformato ogni \\r\\n in \\n.
    """
    try:
        testo = Path(percorso).read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        raise ErroreSorgenti("%s non e' salvato in UTF-8." % relativo(percorso))
    if testo.startswith("\ufeff"):  # BOM iniziale
        testo = testo[1:]
    return testo.replace("\r\n", "\n").replace("\r", "\n")


def hash_csp(testo):
    """Hash sha256 di uno <script> o <style> inline, nel formato della CSP."""
    impronta = hashlib.sha256(testo.encode("utf-8")).digest()
    return "sha256-" + base64.b64encode(impronta).decode("ascii")


def csp_per_meta(hash_script, hash_stile):
    """Content-Security-Policy del file unico (meta, senza frame-ancestors).

    Solo gli script e gli stili con l'hash indicato possono funzionare; immagini e
    caratteri solo se incorporati (data:); nessun collegamento ad altri server.
    """
    def sorgenti(hashes):
        return " ".join("'%s'" % h for h in hashes) if hashes else "'none'"

    return "; ".join([
        "default-src 'none'",
        "script-src " + sorgenti(hash_script),
        "style-src " + sorgenti(hash_stile),
        "img-src data:",
        "font-src data:",
        "base-uri 'none'",
        "form-action 'none'",
        "object-src 'none'",
        "upgrade-insecure-requests",
    ])


def header_http(csp_meta):
    """Tutti gli header HTTP del sito: la CSP della pagina piu' frame-ancestors
    (che funziona solo come header, non nel meta) e gli header fissi."""
    header = {"Content-Security-Policy": csp_meta + "; frame-ancestors 'none'"}
    header.update(HEADER_FISSI)
    return header


def csp_dal_meta(testo_html):
    """Legge il contenuto del <meta http-equiv="Content-Security-Policy"> di una pagina."""
    for m in re.finditer(r"<meta\b([^>]*)>", testo_html, re.I):
        attr = attributi(m.group(1))
        if attr.get("http-equiv", "").lower() == "content-security-policy":
            return attr.get("content", "")
    return None


RE_ATTRIBUTO = re.compile(r"""([^\s"'<>/=]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+)))?""")


def attributi(testo):
    """Attributi di un tag HTML -> dizionario {nome minuscolo: valore}."""
    risultato = {}
    for m in RE_ATTRIBUTO.finditer(testo):
        nome = m.group(1).lower()
        valore = next((g for g in m.group(2, 3, 4) if g is not None), "")
        risultato.setdefault(nome, html.unescape(valore))
    return risultato


def sostituisci_attributo(tag, nome, valore):
    """Cambia il valore di un attributo dentro il testo di un tag, lasciando il resto com'e'."""
    modello = re.compile(r"""(\s%s\s*=\s*)(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+)""" % re.escape(nome), re.I)
    return modello.sub(lambda m: m.group(1) + '"' + html.escape(valore, quote=True) + '"', tag, count=1)


def maschera(testo, inizio, fine):
    """Sostituisce testo[inizio:fine] con spazi (a capo invariati): le posizioni non cambiano."""
    return testo[:inizio] + re.sub(r"[^\n]", " ", testo[inizio:fine]) + testo[fine:]


def file_in(cartella):
    """Tutti i file di una cartella, come {percorso relativo con '/': Path}, in ordine."""
    cartella = Path(cartella)
    if not cartella.is_dir():
        return {}
    return {p.relative_to(cartella).as_posix(): p
            for p in sorted(cartella.rglob("*")) if p.is_file()}


def nascosto(percorso_relativo):
    """Vero se il file e' (o sta in) una cartella che inizia con il punto, es. .git/ o .DS_Store."""
    return any(parte.startswith(".") for parte in percorso_relativo.split("/"))


# ---------------------------------------------------------------------------
# genera
# ---------------------------------------------------------------------------

RE_COMMENTO = re.compile(r"<!--.*?-->", re.S)
RE_ELEMENTO = re.compile(
    r"(?P<rientro>[ \t]*)"
    r"(?:(?P<script><script\b(?P<attr_script>[^>]*)>(?P<corpo_script>.*?)</script\s*>)"
    r"|(?P<style><style\b[^>]*>.*?</style\s*>)"
    r"|(?P<tag><(?P<nome>link|img|source|meta)\b(?P<attr>[^>]*)>))"
    r"(?P<acapo>\n?)",
    re.S | re.I,
)
RE_URL_CSS = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^"')\s]*))\s*\)""", re.I)
TIPI_SCRIPT_JS = ("", "text/javascript", "application/javascript", "module")
REL_SOLO_LINK = {"canonical", "alternate", "author", "license", "me", "next", "prev", "help"}
SEGNO_CSP = "\x00OASI-CSP\x00"


class Generatore:
    """Trasforma sorgenti/index.html nella pagina unica di sito/ e prepara gli altri file."""

    def __init__(self, sorgenti):
        self.sorgenti = Path(sorgenti).resolve()
        self.script = []      # file JavaScript nell'ordine della pagina
        self.stili = []       # testi degli <style> creati dai fogli di stile
        self.foto = []        # (percorso, byte del file, e' la foto principale?)
        self.font = []        # (percorso, byte del file)
        self.pesi = {"foto": 0, "caratteri": 0, "icona": 0, "stile": 0, "script": 0}
        self.meta_csp = 0

    # --- risorse locali -----------------------------------------------------

    def file_locale(self, indirizzo, cartella_base, dove):
        """Path del file indicato da un indirizzo locale; None se e' gia' un data URI.
        Errore se l'indirizzo punta a un altro server o a un file che non c'e'."""
        indirizzo = indirizzo.strip()
        if indirizzo.lower().startswith("data:"):
            return None
        parti = urllib.parse.urlsplit(indirizzo)
        if parti.scheme or parti.netloc:
            raise ErroreSorgenti(
                "%s: risorsa esterna non ammessa (%s). Il sito non carica nulla da altri server "
                "(AGENTS.md, regola 4): salva il file in sorgenti/assets/." % (dove, indirizzo))
        percorso = urllib.parse.unquote(parti.path)
        if not percorso:
            raise ErroreSorgenti("%s: indirizzo vuoto." % dove)
        if percorso.startswith("/"):
            candidato = (self.sorgenti / percorso.lstrip("/")).resolve()
        else:
            candidato = (Path(cartella_base) / percorso).resolve()
        if self.sorgenti not in candidato.parents:
            raise ErroreSorgenti("%s: %s porta fuori dalla cartella sorgenti/." % (dove, indirizzo))
        if not candidato.is_file():
            raise ErroreSorgenti("%s: file non trovato: %s" % (dove, indirizzo))
        return candidato

    def data_uri(self, percorso, dove):
        tipo = TIPI_INCORPORABILI.get(percorso.suffix.lower())
        if not tipo:
            raise ErroreSorgenti("%s: tipo di file non incorporabile: %s" % (dove, relativo(percorso)))
        dati = percorso.read_bytes()
        return "data:%s;base64,%s" % (tipo, base64.b64encode(dati).decode("ascii")), len(dati)

    # --- foglio di stile ----------------------------------------------------

    def stile_incorporato(self, percorso_css):
        """Testo del foglio di stile con caratteri e immagini trasformati in data URI."""
        dove = relativo(percorso_css)
        css = leggi_testo(percorso_css)
        if re.search(r"</style", css, re.I):
            raise ErroreSorgenti("%s contiene '</style': non si puo' incorporare nella pagina." % dove)
        if re.search(r"@import\b", css, re.I):
            raise ErroreSorgenti("%s usa @import: unisci i fogli di stile in site.css." % dove)

        usa_font = []

        def sostituisci(m):
            indirizzo = next(g for g in m.group(1, 2, 3) if g is not None)
            if not indirizzo.strip():
                return m.group(0)
            percorso = self.file_locale(indirizzo, percorso_css.parent, dove)
            if percorso is None:
                return m.group(0)
            uri, peso = self.data_uri(percorso, dove)
            if uri.startswith("data:font/"):
                self.font.append((percorso, peso))
                self.pesi["caratteri"] += len(uri)
                usa_font.append(percorso)
            else:
                self.foto.append((percorso, peso, False))
                self.pesi["foto"] += len(uri)
            return 'url("%s")' % uri

        css = RE_URL_CSS.sub(sostituisci, css)
        if usa_font and "Open Font License" not in css:
            css = NOTA_LICENZA_FONT + css
        return css

    # --- pagina ---------------------------------------------------------------

    def elemento(self, m, testo):
        """Decide cosa fare di uno <script>, <style>, <link>, <img>, <source> o <meta>.

        m e' stato trovato nella copia con i commenti coperti; i pezzi si prendono dal
        testo originale (testo) alle stesse posizioni.
        """
        def gruppo(nome):
            return testo[m.start(nome):m.end(nome)] if m.start(nome) >= 0 else None

        originale = testo[m.start():m.end()]
        rientro, acapo = gruppo("rientro"), gruppo("acapo")
        da_solo = (m.start() == 0 or testo[m.start() - 1] == "\n") and acapo == "\n"
        riga = testo.count("\n", 0, m.start("rientro") + len(rientro)) + 1
        dove = "sorgenti/index.html, riga %d" % riga

        def togli():
            return "" if da_solo else rientro + acapo

        # <script>
        if gruppo("script") is not None:
            attr = attributi(gruppo("attr_script"))
            tipo = attr.get("type", "").strip().lower()
            if "src" not in attr:
                if tipo not in TIPI_SCRIPT_JS:
                    return originale  # blocco di dati (es. JSON-LD): resta com'e'
                raise ErroreSorgenti(
                    "%s: script inline. Gli script vanno in file .js sotto sorgenti/assets/js/ "
                    "(AGENTS.md, regola 5)." % dove)
            altri = sorted(set(attr) - {"src", "type"})
            if altri or tipo not in ("", "text/javascript"):
                raise ErroreSorgenti(
                    "%s: <script> con attributi non gestiti (%s): usa solo <script src=\"...\"></script>."
                    % (dove, ", ".join(altri) or "type=" + tipo))
            if gruppo("corpo_script").strip():
                raise ErroreSorgenti("%s: <script src> con del codice dentro." % dove)
            self.script.append(self.file_locale(attr["src"], self.sorgenti, dove))
            return rientro + "\x00JS%d\x00" % (len(self.script) - 1) + acapo

        # <style> scritto direttamente nella pagina
        if gruppo("style") is not None:
            raise ErroreSorgenti(
                "%s: <style> nella pagina. Gli stili vanno in sorgenti/assets/css/site.css "
                "(AGENTS.md, regola 5)." % dove)

        nome = gruppo("nome").lower()
        tag = gruppo("tag")
        attr = attributi(gruppo("attr"))

        if nome == "meta":
            if attr.get("http-equiv", "").lower() == "content-security-policy":
                self.meta_csp += 1
                return rientro + SEGNO_CSP + acapo
            return originale

        if nome == "link":
            rel = set(attr.get("rel", "").lower().split())
            href = attr.get("href", "")
            if "stylesheet" in rel:
                if attr.get("media", "all").strip().lower() not in ("all", "screen", ""):
                    raise ErroreSorgenti("%s: foglio di stile con media=\"%s\" non gestito." % (dove, attr["media"]))
                percorso = self.file_locale(href, self.sorgenti, dove)
                if percorso is None:
                    raise ErroreSorgenti("%s: foglio di stile come data URI non gestito." % dove)
                css = self.stile_incorporato(percorso)
                corpo = "\n" + css.rstrip("\n") + "\n"
                self.stili.append(corpo)
                self.pesi["stile"] += len(corpo)
                return rientro + "<style>" + corpo + "</style>" + acapo
            if rel & {"preload", "modulepreload", "prefetch", "preconnect", "dns-prefetch"}:
                self.file_locale(href, self.sorgenti, dove)  # errore se esterno
                return togli()  # superfluo: tutto e' gia' dentro la pagina
            if rel & {"icon", "apple-touch-icon", "mask-icon"}:
                percorso = self.file_locale(href, self.sorgenti, dove)
                if percorso is None:
                    return originale
                uri, _ = self.data_uri(percorso, dove)
                self.pesi["icona"] += len(uri)
                return rientro + sostituisci_attributo(tag, "href", uri) + acapo
            if rel and rel <= REL_SOLO_LINK:
                return originale
            raise ErroreSorgenti("%s: <link rel=\"%s\"> non gestito da questo programma." % (dove, attr.get("rel", "")))

        # <img> e <source>: src e srcset diventano data URI
        principale = attr.get("fetchpriority", "").lower() == "high" or "hero" in attr.get("class", "")
        for nome_attr in ("src", "srcset"):
            if nome_attr not in attr:
                continue
            if nome_attr == "src":
                candidati = [attr["src"]]
            else:
                candidati = [c.strip().split()[0] for c in attr["srcset"].split(",") if c.strip()]
                if any(c.lower().startswith("data:") for c in candidati):
                    raise ErroreSorgenti("%s: srcset con data URI non gestito." % dove)
            nuovi = []
            for indirizzo in candidati:
                percorso = self.file_locale(indirizzo, self.sorgenti, dove)
                if percorso is None:
                    nuovi.append(indirizzo)
                    continue
                uri, peso = self.data_uri(percorso, dove)
                self.foto.append((percorso, peso, principale))
                self.pesi["foto"] += len(uri)
                nuovi.append(uri)
            if nome_attr == "src":
                valore = nuovi[0]
            else:
                valore = attr["srcset"]
                for vecchio, nuovo in zip(candidati, nuovi):
                    valore = valore.replace(vecchio, nuovo, 1)
            tag = sostituisci_attributo(tag, nome_attr, valore)
        return rientro + tag + acapo

    def pagina(self):
        """Testo di sito/index.html."""
        sorgente = self.sorgenti / "index.html"
        if not sorgente.is_file():
            raise ErroreSorgenti("manca sorgenti/index.html.")
        testo = leggi_testo(sorgente)

        # I commenti HTML restano come sono: per non toccarli si cercano gli elementi in una
        # copia del testo con i commenti coperti da spazi (le posizioni restano le stesse).
        mascherato = testo
        for c in RE_COMMENTO.finditer(testo):
            mascherato = maschera(mascherato, c.start(), c.end())
        risultato = []
        ultimo = 0
        for m in RE_ELEMENTO.finditer(mascherato):
            risultato.append(testo[ultimo:m.start()])
            risultato.append(self.elemento(m, testo))
            ultimo = m.end()
        risultato.append(testo[ultimo:])
        pagina = "".join(risultato)

        if self.meta_csp != 1:
            raise ErroreSorgenti(
                "sorgenti/index.html deve avere esattamente un <meta http-equiv=\"Content-Security-Policy\"> "
                "(trovati: %d)." % self.meta_csp)
        if not self.stili:
            raise ErroreSorgenti("sorgenti/index.html non collega nessun foglio di stile.")

        # un solo <script> alla fine: i file .js uniti nell'ordine della pagina
        hash_script = []
        if self.script:
            parti = []
            for percorso in self.script:
                js = leggi_testo(percorso)
                for vietato in ("</script", "<script", "<!--"):
                    if vietato in js.lower():
                        raise ErroreSorgenti(
                            "%s contiene '%s': non si puo' incorporare nella pagina." % (relativo(percorso), vietato))
                js = js.rstrip()
                if not js.endswith(";"):
                    js += ";"  # evita che due file si fondano in un'unica istruzione
                parti.append("/* ---- %s ---- */\n%s\n" % (percorso.relative_to(self.sorgenti).as_posix(), js))
            corpo = "\n" + "\n".join(parti)
            self.pesi["script"] = len(corpo)
            hash_script.append(hash_csp(corpo))
            ultimo_js = len(self.script) - 1
            for i in range(ultimo_js):
                pagina = re.sub(r"(?m)^[ \t]*\x00JS%d\x00\n" % i, "", pagina).replace("\x00JS%d\x00" % i, "")
            pagina = pagina.replace("\x00JS%d\x00" % ultimo_js, "<script>" + corpo + "</script>")

        csp = csp_per_meta(hash_script, [hash_csp(s) for s in self.stili])
        pagina = pagina.replace(SEGNO_CSP, '<meta http-equiv="Content-Security-Policy" content="%s" />' % csp)
        if "\x00" in pagina:
            raise ErroreSorgenti("errore interno: segnaposto rimasto nella pagina generata.")
        if not pagina.endswith("\n"):
            pagina += "\n"
        return pagina, csp

    # --- tutti i file ----------------------------------------------------------

    def file_del_sito(self):
        """Tutti i file di sito/ come {nome: byte}, sempre uguali a parita' di sorgenti."""
        pagina, csp = self.pagina()
        file = {"index.html": pagina.encode("utf-8")}
        for nome in FILE_COPIATI:
            percorso = self.sorgenti / nome
            if not percorso.is_file():
                raise ErroreSorgenti("manca sorgenti/%s." % nome)
            file[nome] = percorso.read_bytes()
        header = header_http(csp)
        file["_headers"] = testo_headers(header).encode("utf-8")
        file["_redirects"] = testo_redirects().encode("utf-8")
        file["vercel.json"] = testo_vercel(header).encode("utf-8")
        file[".htaccess"] = testo_htaccess(header).encode("utf-8")
        return dict(sorted(file.items()))


def varianti_redirect():
    """Ogni vecchio indirizzo con e senza barra finale: /storia e /storia/."""
    for vecchio, nuovo in REDIRECT:
        yield vecchio.rstrip("/"), nuovo
        yield vecchio, nuovo


def testo_headers(header):
    righe = [
        "# Header HTTP per Cloudflare Pages e Netlify.",
        "# File GENERATO da scripts/sito.py: non modificarlo a mano, si riscrive a ogni \"genera\".",
        "# Gli stessi header sono in vercel.json e .htaccess.",
        "/*",
    ]
    righe += ["  %s: %s" % (nome, valore) for nome, valore in header.items()]
    return "\n".join(righe) + "\n"


def testo_redirects():
    righe = [
        "# Redirect permanenti (301) dai vecchi indirizzi delle pagine interne alle sezioni della pagina unica.",
        "# Per Cloudflare Pages e Netlify. File GENERATO da scripts/sito.py: non modificarlo a mano.",
    ]
    righe += ["%-10s %-11s 301" % (vecchio, nuovo) for vecchio, nuovo in varianti_redirect()]
    return "\n".join(righe) + "\n"


def testo_vercel(header):
    configurazione = {
        "headers": [{
            "source": "/(.*)",
            "headers": [{"key": nome, "value": valore} for nome, valore in header.items()],
        }],
        "redirects": [{"source": vecchio, "destination": nuovo, "statusCode": 301}
                      for vecchio, nuovo in varianti_redirect()],
    }
    return json.dumps(configurazione, indent=2, ensure_ascii=False) + "\n"


def testo_htaccess(header):
    righe_header = "\n".join('  Header always set %s "%s"' % (nome, valore) for nome, valore in header.items())
    righe_redirect = "\n".join(
        "  RewriteRule ^%s/?$ %s [NE,R=301,L]" % (re.escape(vecchio.strip("/")), nuovo)
        for vecchio, nuovo in REDIRECT)
    return """\
# Configurazione per hosting Apache (hosting condiviso tradizionale).
# File GENERATO da scripts/sito.py: non modificarlo a mano, si riscrive a ogni "genera".
# Gli stessi header sono in _headers e vercel.json.

DirectoryIndex index.html

# Niente elenco dei file nelle cartelle.
# Se l'hosting risponde "500 Internal Server Error" dopo il caricamento, commenta questa riga
# (alcuni hosting non permettono di cambiare "Options" da .htaccess).
Options -Indexes

# File e cartelle che iniziano con il punto (.git, .DS_Store ...) e file di configurazione
# degli altri hosting: rispondono "non trovato". Resta raggiungibile /.well-known/
# (serve per i certificati HTTPS).
RedirectMatch 404 /\\.(?!well-known/)
RedirectMatch 404 ^/(vercel\\.json|_headers|_redirects)$

# Tipi MIME corretti (necessari con X-Content-Type-Options: nosniff)
<IfModule mod_mime.c>
  AddType image/svg+xml .svg
  AddDefaultCharset utf-8
</IfModule>

# Compressione: index.html contiene tutto il sito e compresso arriva prima, soprattutto da telefono.
# Si attiva solo se l'hosting ha i moduli necessari (altrimenti queste righe vengono ignorate).
<IfModule mod_deflate.c>
  <IfModule mod_filter.c>
    AddOutputFilterByType DEFLATE text/html text/plain text/xml application/xml image/svg+xml
  </IfModule>
</IfModule>

# Header di sicurezza
<IfModule mod_headers.c>
%s
</IfModule>

# Redirect forzato da HTTP a HTTPS: volutamente COMMENTATO.
# Molti hosting lo attivano gia' dal pannello di controllo, e dietro un proxy o una CDN
# la variabile %%{HTTPS} puo' risultare "off" anche in HTTPS, causando un ciclo infinito di redirect.
# Attivalo (togliendo i # dalle 5 righe sotto) solo DOPO che il certificato HTTPS e' attivo
# e solo se l'hosting non offre gia' l'opzione "Forza HTTPS".
# <IfModule mod_rewrite.c>
#   RewriteEngine On
#   RewriteCond %%{HTTPS} !=on
#   RewriteRule ^ https://%%{HTTP_HOST}%%{REQUEST_URI} [L,R=301]
# </IfModule>

# Redirect permanenti (301) dai vecchi indirizzi delle pagine interne alle sezioni della pagina unica.
# NE lascia il carattere # cosi' com'e' (senza, diventerebbe %%23 e il redirect non funzionerebbe).
<IfModule mod_rewrite.c>
  RewriteEngine On
%s
</IfModule>
""" % (righe_header, righe_redirect)


def scrivi_cartella(file, cartella):
    """Scrive i file in una cartella e toglie quelli che non vengono piu' generati.

    I file nascosti (.git/, .well-known/, .DS_Store ...) non generati non si toccano.
    Restituisce l'elenco dei file rimossi.
    """
    cartella = Path(cartella)
    cartella.mkdir(parents=True, exist_ok=True)
    rimossi = []
    for nome, percorso in file_in(cartella).items():
        if nome not in file and not nascosto(nome):
            percorso.unlink()
            rimossi.append(nome)
    for sotto in sorted((p for p in cartella.rglob("*") if p.is_dir()), reverse=True):
        rel = sotto.relative_to(cartella).as_posix()
        if not nascosto(rel) and not any(sotto.iterdir()):
            sotto.rmdir()
    for nome, dati in file.items():
        destinazione = cartella / nome
        destinazione.parent.mkdir(parents=True, exist_ok=True)
        if not destinazione.is_file() or destinazione.read_bytes() != dati:
            destinazione.write_bytes(dati)
    return rimossi


def avvisi_budget(generatore):
    """Avvisi sul peso delle foto incluse nella pagina."""
    avvisi = []
    totale = sum(peso for _, peso, _ in generatore.foto)
    if totale > BUDGET_FOTO:
        avvisi.append("le foto incluse pesano %s, oltre il limite di %s: riducile o comprimile di piu'."
                      % (kb(totale), kb(BUDGET_FOTO)))
    for percorso, peso, principale in generatore.foto:
        if principale and peso > BUDGET_HERO:
            avvisi.append("la foto principale %s pesa %s, oltre il limite di %s."
                          % (percorso.name, kb(peso), kb(BUDGET_HERO)))
    return avvisi


def comando_genera(_args):
    generatore = Generatore(SORGENTI)
    try:
        file = generatore.file_del_sito()
    except ErroreSorgenti as errore:
        print("ERRORE: " + str(errore))
        print("sito/ non e' stata modificata.")
        return 2
    rimossi = scrivi_cartella(file, SITO)

    pagina = file["index.html"]
    compresso = len(gzip.compress(pagina, compresslevel=6, mtime=0))
    foto = sum(peso for _, peso, _ in generatore.foto)
    pesi = generatore.pesi
    resto = len(pagina) - pesi["foto"] - pesi["stile"] - pesi["icona"] - pesi["script"]  # stile comprende i caratteri

    print("Generata la cartella %s/ dalle sorgenti." % relativo(SITO))
    for nome in rimossi:
        print("  rimosso (non piu' generato): sito/%s" % nome)
    print()
    print("  index.html  %12s   (compresso dal server: circa %s)" % (kb(len(pagina)), kb(compresso)))
    print("    foto       %12s   (%d foto, %s prima della codifica)" % (kb(pesi["foto"]), len(generatore.foto), kb(foto)))
    print("    caratteri  %12s   (%d file)" % (kb(pesi["caratteri"]), len(generatore.font)))
    print("    script     %12s   (%d file)" % (kb(pesi["script"]), len(generatore.script)))
    print("    stile      %12s" % kb(pesi["stile"] - pesi["caratteri"]))
    print("    icona      %12s" % kb(pesi["icona"]))
    print("    testi e resto %8s" % kb(resto))
    for nome, dati in file.items():
        if nome != "index.html":
            print("  %-11s %12s" % (nome, kb(len(dati))))
    print("  totale      %12s" % kb(sum(len(d) for d in file.values())))
    print()
    principali = [(p, peso) for p, peso, princ in generatore.foto if princ]
    print("Foto incluse: %s su un massimo di %s." % (kb(foto), kb(BUDGET_FOTO)))
    for percorso, peso in principali:
        print("Foto principale (%s): %s su un massimo di %s." % (percorso.name, kb(peso), kb(BUDGET_HERO)))
    for avviso in avvisi_budget(generatore):
        print("ATTENZIONE: " + avviso)
    print()
    print("Prima di pubblicare: python3 scripts/sito.py controlla")
    return 0


# ---------------------------------------------------------------------------
# dominio
# ---------------------------------------------------------------------------

def comando_dominio(args):
    nuovo = args.indirizzo.strip()
    if nuovo.endswith("/"):
        nuovo = nuovo[:-1]
    nuovo = nuovo.lower()
    if not RE_DOMINIO.match(nuovo):
        print("ERRORE: indirizzo non valido: %s" % args.indirizzo)
        print("Scrivilo completo di https:// e senza percorsi, ad esempio: https://www.oasiviola.it")
        return 2
    if nuovo == DOMINIO_SEGNAPOSTO:
        print("ERRORE: questo e' il dominio segnaposto. Indica il dominio definitivo.")
        return 2

    testi = {}
    for nome in FILE_CON_DOMINIO:
        percorso = SORGENTI / nome
        if not percorso.is_file():
            print("ERRORE: manca sorgenti/%s." % nome)
            return 2
        testi[nome] = percorso.read_bytes().decode("utf-8")

    # dominio da sostituire: il segnaposto, oppure quello impostato in precedenza
    if any(DOMINIO_SEGNAPOSTO in t for t in testi.values()):
        attuale = DOMINIO_SEGNAPOSTO
    else:
        canonical = re.search(r"""<link\b[^>]*\brel=["']canonical["'][^>]*\bhref=["'](https?://[^/"']+)""",
                              testi["index.html"], re.I)
        if not canonical:
            print("ERRORE: non trovo il dominio attuale (link canonical in sorgenti/index.html).")
            return 2
        attuale = canonical.group(1)
    if attuale == nuovo:
        print("Il dominio e' gia' %s: niente da fare." % nuovo)
        return 0

    modello = re.compile(re.escape(attuale) + r"(?![A-Za-z0-9-]|\.[A-Za-z0-9])")
    for nome, testo in testi.items():
        aggiornato, quante = modello.subn(nuovo, testo)
        if quante:
            (SORGENTI / nome).write_bytes(aggiornato.encode("utf-8"))
        print("  sorgenti/%-12s %d sostituzioni" % (nome, quante))
    print("Dominio impostato: %s (al posto di %s)." % (nuovo, attuale))
    print("Ora rigenera il sito:  python3 scripts/sito.py genera")
    return 0


# ---------------------------------------------------------------------------
# controlla
# ---------------------------------------------------------------------------

def problemi_regole_html(testo):
    """Attributi style=, gestori on...= e indirizzi javascript: in una pagina delle sorgenti."""
    mascherato = testo
    for c in RE_COMMENTO.finditer(testo):
        mascherato = maschera(mascherato, c.start(), c.end())
    for c in re.finditer(r"<(script|style)\b[^>]*>(.*?)</\1\s*>", mascherato, re.S | re.I):
        mascherato = maschera(mascherato, c.start(2), c.end(2))
    problemi = []
    for m in re.finditer(r"<([a-zA-Z][^\s/>]*)([^>]*)>", mascherato):
        riga = mascherato.count("\n", 0, m.start()) + 1
        for nome, valore in attributi(m.group(2)).items():
            if nome == "style":
                problemi.append("riga %d: attributo style=\"...\" (usa una classe in site.css)" % riga)
            elif nome.startswith("on") and len(nome) > 2:
                problemi.append("riga %d: gestore %s= (usa un file .js)" % (riga, nome))
            if re.sub(r"[\s\x00-\x1f]", "", valore).lower().startswith("javascript:"):
                problemi.append("riga %d: indirizzo javascript: nell'attributo %s" % (riga, nome))
    return problemi


def occorrenze(cartella, cerca, solo=None):
    """Righe dei file di testo che contengono una stringa: [(file, riga, quante, estratto)].

    solo: se indicato, elenco dei file (relativi alla cartella) in cui cercare.
    """
    trovate = []
    for nome, percorso in file_in(cartella).items():
        if solo is not None and nome not in solo:
            continue
        if percorso.suffix.lower() in TIPI_INCORPORABILI and percorso.suffix.lower() != ".svg":
            continue  # foto e caratteri: file binari
        righe = percorso.read_bytes().decode("utf-8", errors="replace").split("\n")
        for numero, riga in enumerate(righe, 1):
            quante = riga.count(cerca)
            if quante:
                inizio = max(0, riga.index(cerca) - 40)
                trovate.append((nome, numero, quante, riga[inizio:inizio + 110].strip()))
    return trovate


class Rapporto:
    """Raccoglie e stampa l'esito dei controlli."""

    def __init__(self):
        self.errori = 0
        self.avvisi = 0

    def sezione(self, titolo):
        print("\n== " + titolo)

    def ok(self, testo="ok"):
        print("  " + testo)

    def errore(self, testo, righe=(), suggerimento=None):
        self.errori += 1
        print("  ERRORE: " + testo)
        righe = list(righe)
        for riga in righe[:40]:
            print("    " + riga)
        if len(righe) > 40:
            print("    ... e altri %d" % (len(righe) - 40))
        if suggerimento:
            print("  -> " + suggerimento)

    def avviso(self, testo):
        self.avvisi += 1
        print("  ATTENZIONE: " + testo)


def comando_controlla(_args):
    r = Rapporto()
    print("Controllo del pacchetto: %s" % RADICE)

    # 1) regole delle sorgenti (Content-Security-Policy senza 'unsafe-inline')
    r.sezione("Regole di sicurezza in sorgenti/index.html")
    pagina_sorgente = SORGENTI / "index.html"
    if not pagina_sorgente.is_file():
        r.errore("manca sorgenti/index.html.")
    else:
        problemi = problemi_regole_html(leggi_testo(pagina_sorgente))
        if problemi:
            r.errore("trovati stili o script dentro l'HTML, che la Content-Security-Policy blocca:", problemi,
                     "sposta gli stili in sorgenti/assets/css/site.css e gli script in sorgenti/assets/js/.")
        else:
            r.ok()

    # 2) il sito si genera dalle sorgenti senza errori (in una cartella temporanea)
    r.sezione("Generazione di prova dalle sorgenti")
    generatore = Generatore(SORGENTI)
    attesi = None
    with tempfile.TemporaryDirectory(prefix="oasi-viola-") as temporanea:
        try:
            scrivi_cartella(generatore.file_del_sito(), temporanea)
            attesi = {nome: p.read_bytes() for nome, p in file_in(temporanea).items()}
            r.ok()
        except ErroreSorgenti as errore:
            r.errore(str(errore))

    # 3) file essenziali in sito/
    r.sezione("File essenziali in sito/")
    essenziali = ["index.html"] + list(FILE_COPIATI) + ["_headers", "_redirects", "vercel.json", ".htaccess"]
    mancanti = [nome for nome in essenziali if not (SITO / nome).is_file() or (SITO / nome).stat().st_size == 0]
    if mancanti:
        r.errore("mancano file in sito/:", mancanti, "esegui: python3 scripts/sito.py genera")
    else:
        r.ok()

    # 4) sito/ corrisponde alle sorgenti, byte per byte
    r.sezione("sito/ aggiornata rispetto alle sorgenti")
    if attesi is None:
        r.errore("non verificabile: la generazione di prova non e' riuscita (vedi sopra).")
    else:
        presenti = file_in(SITO)
        diversi = []
        for nome, dati in attesi.items():
            if nome not in presenti:
                diversi.append("manca:   sito/" + nome)
            elif presenti[nome].read_bytes() != dati:
                diversi.append("diverso: sito/" + nome)
        for nome in presenti:
            if nome not in attesi and not nascosto(nome):
                diversi.append("in piu':  sito/" + nome)
        if diversi:
            r.errore("sito/ non corrisponde alle sorgenti:", diversi,
                     "esegui: python3 scripts/sito.py genera (e non modificare a mano i file in sito/).")
        else:
            r.ok()

    # 5) segnaposto rimasti
    for titolo, cerca, suggerimento in (
        ("Dati da compilare \"[DA COMPILARE: ...]\"", DATI_SEGNAPOSTO,
         "compila questi dati in sorgenti/index.html (o elimina le voci indicate), poi esegui genera."),
        ("Dominio segnaposto il-tuo-dominio.example", "il-tuo-dominio.example",
         "esegui: python3 scripts/sito.py dominio https://www.tuodominio.it e poi genera."),
    ):
        r.sezione(titolo)
        trovate = occorrenze(SITO, cerca)
        if trovate:
            # si mostrano le righe delle sorgenti, cioe' dove vanno corretti
            da_correggere = occorrenze(SORGENTI, cerca, solo=("index.html",) + FILE_COPIATI)
            cartella = "sorgenti" if da_correggere else "sito"
            elenco = [("%s/%s, riga %d%s: %s" % (cartella, nome, numero, " (%d volte)" % quante if quante > 1 else "", estratto))
                      for nome, numero, quante, estratto in (da_correggere or trovate)]
            r.errore("%d da sistemare (trovati in sito/):" % sum(v[2] for v in trovate), elenco, suggerimento)
        else:
            r.ok()

    # 6) gli script e gli stili della pagina hanno l'hash giusto nella CSP
    r.sezione("Content-Security-Policy della pagina")
    pagina = SITO / "index.html"
    if pagina.is_file():
        testo = pagina.read_bytes().decode("utf-8", errors="replace")
        csp = csp_dal_meta(testo) or ""
        problemi = []
        if not csp:
            problemi.append("manca il <meta http-equiv=\"Content-Security-Policy\">")
        if "unsafe-inline" in csp or "unsafe-eval" in csp:
            problemi.append("la CSP contiene 'unsafe-inline' o 'unsafe-eval'")
        for m in re.finditer(r"<(script|style)\b([^>]*)>(.*?)</\1\s*>", testo, re.S | re.I):
            tipo = attributi(m.group(2)).get("type", "").lower()
            if m.group(1).lower() == "script" and tipo not in TIPI_SCRIPT_JS:
                continue  # blocco di dati (JSON-LD)
            if "'%s'" % hash_csp(m.group(3)) not in csp:
                problemi.append("<%s> senza hash corrispondente nella CSP" % m.group(1).lower())
        if problemi:
            r.errore("la pagina non funzionerebbe come previsto:", problemi, "esegui: python3 scripts/sito.py genera")
        else:
            r.ok()
    else:
        r.errore("manca sito/index.html.")

    # 7) peso delle foto (solo avviso)
    r.sezione("Peso delle foto")
    if attesi is not None:
        avvisi = avvisi_budget(generatore)
        for avviso in avvisi:
            r.avviso(avviso)
        if not avvisi:
            r.ok("ok (%s su %s)" % (kb(sum(p for _, p, _ in generatore.foto)), kb(BUDGET_FOTO)))
    else:
        r.ok("non verificabile")

    # 8) file nascosti che non vanno pubblicati
    r.sezione("File nascosti in sito/")
    if (SITO / ".git").exists():
        r.errore("c'e' una cartella .git dentro sito/: non va pubblicata.")
    altri = sorted(nome for nome in file_in(SITO) if nascosto(nome) and nome != ".htaccess"
                   and not nome.startswith((".git/", ".well-known/")))
    for nome in altri:
        r.avviso("file nascosto che non serve pubblicare: sito/" + nome)
    if not altri and not (SITO / ".git").exists():
        r.ok()

    print()
    if r.errori:
        print("RISULTATO: NON PRONTO (%s). Correggi e rilancia: python3 scripts/sito.py controlla"
              % ("1 controllo non superato" if r.errori == 1 else "%d controlli non superati" % r.errori))
        return 1
    print("RISULTATO: OK" + ((" (con 1 avviso da leggere)" if r.avvisi == 1 else " (con %d avvisi da leggere)" % r.avvisi)
                             if r.avvisi else "")
          + ". La cartella sito/ e' pronta da pubblicare.")
    return 0


# ---------------------------------------------------------------------------
# anteprima
# ---------------------------------------------------------------------------

class GestoreAnteprima(http.server.BaseHTTPRequestHandler):
    """Server locale minimo: file statici, compressione gzip e, per sito/, gli stessi
    header e redirect dell'hosting."""

    cartella = SITO
    con_header = False    # True quando si mostra sito/
    redirect = {}
    server_version = "AnteprimaOasiViola"
    sys_version = ""
    _cache_header = (None, {})

    def header_sito(self):
        """Header dell'hosting, con la CSP letta da sito/index.html. Si rilegge quando il file
        cambia, cosi' l'anteprima resta giusta anche dopo un nuovo "genera"."""
        if not self.con_header:
            return {}
        pagina = self.cartella / "index.html"
        try:
            versione = pagina.stat().st_mtime_ns
        except OSError:
            return {}
        if GestoreAnteprima._cache_header[0] != versione:
            csp = csp_dal_meta(pagina.read_bytes().decode("utf-8", errors="replace")) or "default-src 'none'"
            GestoreAnteprima._cache_header = (versione, header_http(csp))
        return GestoreAnteprima._cache_header[1]

    def do_GET(self):
        self.rispondi(con_corpo=True)

    def do_HEAD(self):
        self.rispondi(con_corpo=False)

    def rispondi(self, con_corpo):
        percorso = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path) or "/"
        if percorso in self.redirect:
            return self.invia(301, b"", {"Location": self.redirect[percorso]}, con_corpo)
        relativo_url = percorso.lstrip("/")
        if self.con_header and (nascosto(relativo_url) or relativo_url in ("_headers", "_redirects", "vercel.json")):
            return self.non_trovato(con_corpo)  # come sull'hosting: i file di configurazione non si vedono
        file = (self.cartella / relativo_url).resolve()
        if file != self.cartella and self.cartella not in file.parents:
            return self.non_trovato(con_corpo)
        if file.is_dir():
            if not percorso.endswith("/"):
                return self.invia(301, b"", {"Location": percorso + "/"}, con_corpo)
            file = file / "index.html"
        if not file.is_file():
            return self.non_trovato(con_corpo)
        dati = file.read_bytes()
        tipo = TIPI_ANTEPRIMA.get(file.suffix.lower(), "application/octet-stream")
        header = {"Content-Type": tipo, "Cache-Control": "no-cache"}
        if tipo.startswith(TIPI_COMPRIMIBILI) and "gzip" in self.headers.get("Accept-Encoding", "").lower():
            dati = gzip.compress(dati, compresslevel=6, mtime=0)
            header["Content-Encoding"] = "gzip"
            header["Vary"] = "Accept-Encoding"
        self.invia(200, dati, header, con_corpo)

    def non_trovato(self, con_corpo):
        self.invia(404, "404 - pagina non trovata\n".encode("utf-8"),
                   {"Content-Type": "text/plain; charset=utf-8"}, con_corpo)

    def invia(self, stato, dati, header, con_corpo):
        self.send_response(stato)
        tutti = dict(header)
        tutti.update(self.header_sito())
        tutti["Content-Length"] = str(len(dati))
        for nome, valore in tutti.items():
            self.send_header(nome, valore)
        self.end_headers()
        if con_corpo:
            self.wfile.write(dati)

    def log_message(self, formato, *valori):
        sys.stderr.write("  " + (formato % valori) + "\n")


def comando_anteprima(args):
    cartella = SITO if args.cartella == "sito" else SORGENTI
    if not (cartella / "index.html").is_file():
        print("ERRORE: manca %s/index.html." % relativo(cartella))
        if args.cartella == "sito":
            print("Prima genera il sito: python3 scripts/sito.py genera")
        return 2
    GestoreAnteprima.cartella = cartella.resolve()
    if args.cartella == "sito":
        if not csp_dal_meta((cartella / "index.html").read_bytes().decode("utf-8", errors="replace")):
            print("ERRORE: sito/index.html non ha la Content-Security-Policy. Rigenera: python3 scripts/sito.py genera")
            return 2
        GestoreAnteprima.con_header = True
        GestoreAnteprima.redirect = dict(varianti_redirect())
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", args.porta), GestoreAnteprima)
    except OSError as errore:
        print("ERRORE: non riesco ad aprire la porta %d (%s)." % (args.porta, errore))
        print("Forse c'e' gia' un'anteprima aperta: chiudila, oppure usa --porta 8001.")
        return 2
    print("Anteprima di %s/ su http://localhost:%d/" % (relativo(cartella), args.porta))
    if args.cartella == "sito":
        print("Con gli stessi header di sicurezza e redirect dell'hosting.")
    print("Apri l'indirizzo nel browser. Per fermare: Ctrl+C")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nAnteprima fermata.")
    finally:
        server.server_close()
    return 0


# ---------------------------------------------------------------------------
# avvio
# ---------------------------------------------------------------------------

def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # console di Windows senza UTF-8
    parser = argparse.ArgumentParser(
        prog="sito.py",
        description="Oasi Viola: genera, controlla e mostra il sito (sorgenti/ -> sito/).")
    comandi = parser.add_subparsers(dest="comando", metavar="comando")
    comandi.required = True

    p = comandi.add_parser("genera", help="ricrea sito/ dalle sorgenti")
    p.set_defaults(funzione=comando_genera)

    p = comandi.add_parser("dominio", help="imposta il dominio definitivo nelle sorgenti")
    p.add_argument("indirizzo", help="es. https://www.oasiviola.it")
    p.set_defaults(funzione=comando_dominio)

    p = comandi.add_parser("controlla", help="controlla che sito/ sia pronta da pubblicare")
    p.set_defaults(funzione=comando_controlla)

    p = comandi.add_parser("anteprima", help="mostra il sito su http://localhost:8000")
    p.add_argument("cartella", nargs="?", choices=("sito", "sorgenti"), default="sito",
                   help="cartella da mostrare (predefinita: sito)")
    p.add_argument("--porta", type=int, default=8000, help="porta del server locale (predefinita: 8000)")
    p.set_defaults(funzione=comando_anteprima)

    if not (sys.argv[1:] if argv is None else argv):
        print(__doc__.strip())  # senza comando: istruzioni d'uso in italiano
        return 2
    args = parser.parse_args(argv)
    return args.funzione(args)


if __name__ == "__main__":
    sys.exit(main())
