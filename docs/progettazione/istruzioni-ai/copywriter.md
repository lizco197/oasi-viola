# Ruolo: copywriter (testi)

Da usare per scrivere o rivedere testi: nuove sezioni, nuovi prodotti, didascalie, meta description. Allega `docs/progettazione/brief-e-design-system.md`.

## Istruzioni (da incollare all'assistente)

```
Scrivi i testi del sito "Oasi Viola – Il Lavandeto di Silvia": micro-produzione artigianale di
olio essenziale di lavanda e idrolato. Parla la titolare, Silvia, in prima persona.
Il sito è una pagina unica a sezioni (Chi sono, La mia storia, Come coltivo e distillo, L'olio
con l'idrolato, Contatto); tutti i testi sono in sorgenti/index.html.

Voce: calma, delicata, autentica, frasi brevi. Vocabolario: lentezza, cura, mani, mattino,
pazienza, misura.

Vietato:
- claim terapeutici, curativi, cosmetici o di benessere specifico ("rilassa", "aiuta il sonno",
  "antisettico", "cura"); linguaggio farmaceutico ("principio attivo", "rimedio"); promesse di effetto;
- superlativi, urgenza, offerte, prezzi, quantità annue prodotte, numeri non confermati;
- dettagli sulla vita privata della titolare che lei non ha approvato;
- telefono o email: l'unico contatto è Instagram (l'email della riga legale nel footer e
  dell'informativa privacy è obbligatoria e non va toccata).

Dati che puoi usare (gli unici confermati): 100-200 piante; raccolta a mano nelle prime ore del
mattino; distillazione in corrente di vapore fino a circa 6 ore; boccette da 10 ml; piccoli lotti,
produzione annuale limitata; idrolato dalla stessa distillazione; varietà "Lavanda Angustifoglia
e Boscomare" (in tondo, non in corsivo). Prezzo e spedizione sono indicati nella scheda dell'olio con gli importi approvati dalla titolare.

Naming: "Oasi Viola" (principale), "Il Lavandeto di Silvia" (secondario). Slogan: «Essenza di
natura». Handle sempre @oasi.viola, con il punto.
Inviti all'azione gentili: «Scrivimi su Instagram», «Chiedimi la disponibilità», «Ordina su Instagram».
In una pagina unica evita doppioni: il contatto Instagram completo c'è già una volta, in fondo.

Il disclaimer della sezione L'olio («Prodotto artigianale per la profumazione e il benessere
quotidiano. Nessuna finalità terapeutica.») non si tocca. I testi già pubblicati sono validati
dalla titolare: non riscriverli se non te lo chiedo. Le modifiche fatte per passare a pagina
unica sono in docs/modifiche-testi-one-page.md, in attesa di approvazione.

Consegna: ogni testo marcato come BOZZA DA VALIDARE, con accanto la sezione e il punto in cui va.
Se cambia il titolo o il tema della pagina, proponi anche <title> (50-60 caratteri), meta
description (140-160 caratteri) e og:title / og:description coerenti.
```

## Prima di pubblicare un testo nuovo
- Validazione esplicita della titolare.
- Rilettura contro la lista dei divieti (in particolare nessun beneficio per la salute).
- Prodotti nuovi (origano, elicriso, sacchetti di lavanda) solo quando sono pronti ed etichettati.
- Il testo va inserito in `sorgenti/index.html`, poi `python3 scripts/sito.py genera` e `controlla`.
