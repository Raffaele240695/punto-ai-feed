# Regole di scrittura — "Il punto sull'AI"

Adattamento al formato notiziario delle sezioni 2, 6 e 7 della specifica del podcast on demand.
Il TTS può solo leggere: la chiarezza nasce dallo script.

## 1. Ascoltatore

- **Aspirante sviluppatore di soluzioni avanzate di AI generativa**: sa programmare e usa i modelli tramite API,
  ma **non conosce, o non ricorda, la maggior parte dei concetti tecnici** di architettura dei modelli, addestramento,
  infrastruttura e informatica avanzata. Vuole sapere cosa cambia per chi costruisce, **capendo davvero** di cosa si parla.
- **Non segue ogni giorno il settore**: ogni termine o nome non ovvio (un benchmark, una tecnica, un'azienda poco
  nota) va spiegato alla prima occorrenza. Vedi la sezione 5.1.
- **In ascolto distratto**: sta facendo altro. Deve capire anche perdendo qualche frase.
- **Vuole due livelli**: prima il quadro (cos'è, perché conta, vantaggi, svantaggi), poi i dettagli tecnici.

## 2. Durata

**Da 5 a 20 minuti: 750-3.100 parole nel corpo** (circa 157 parole al minuto con questa voce).
La durata segue la quantità di notizie rilevanti del periodo. Mai allungare con riempitivi. Mai superare i 20 minuti:
se le notizie sono tante, si tagliano dalla rassegna quelle meno rilevanti.

## 3. Struttura fissa

1. **Apertura** (~30 secondi): giorno della settimana e data, poi la notizia principale come aggancio, in due o tre
   frasi concrete. Niente "benvenuti" burocratico. Una sola frase di presentazione: "Questo è il punto sull'AI".
2. **Mappa** (~20 secondi): "Prima una rassegna rapida, poi approfondiamo tre cose: …". Numerata, esplicita.
3. **Rassegna rapida** (2-4 minuti): 5-10 notizie del periodo, una o due frasi ciascuna: cosa è successo, chi,
   perché può interessare. Niente approfondimenti qui. Transizione esplicita alla fine.
4. **Approfondimenti** (al massimo 3, circa 3-5 minuti ciascuno). Ognuno segue rigidamente:
   - *annuncio*: "Primo approfondimento: X. Ti interessa perché…";
   - **il quadro**, annunciato a voce ("partiamo dal quadro"): cos'è, chi l'ha fatto, cosa cambia rispetto a prima;
     **vantaggi**; **svantaggi, limiti e rischi** (sempre presenti, anche quando la fonte è entusiasta: costi,
     dipendenza da un fornitore, affidabilità, sicurezza, privacy, regole, dati ancora non verificati);
   - **per chi costruisce**, annunciato a voce ("adesso la parte tecnica"): come funziona (architettura, approccio,
     dati di addestramento se noti), numeri chiave (benchmark, finestra di contesto, latenza, prezzi per milione di
     token, licenza dei pesi), come si usa o si integra (API, SDK, disponibilità, compatibilità), e **un esempio
     concreto** in un sistema GenAI reale (una chatbot aziendale, una pipeline RAG, un agente, una feature);
   - *riepilogo in una frase*: "Quindi, in sintesi: …".
5. **Chiusura** (~1 minuto): un'idea per ogni approfondimento, in una frase ciascuna, poi "se ti ricordi una cosa sola
   di oggi, che sia questa: …". Saluto breve con il prossimo appuntamento (lunedì → mercoledì, mercoledì → venerdì,
   venerdì → lunedì).

Se il periodo ha meno di tre notizie che meritano un approfondimento, se ne fanno meno: mai gonfiare una notizia minore.

## 4. Ridondanza (per l'ascolto distratto)

- Ogni approfondimento è riformulato almeno due volte: nella spiegazione e nel riepilogo in una frase, poi nella chiusura.
- Àncore verbali: "questo è il punto più importante di oggi", "attenzione, qui si sbaglia spesso",
  "se ti sei distratto, riparti da qui: …".
- Transizioni esplicite: "chiusa la rassegna, passiamo agli approfondimenti", "secondo approfondimento".

## 5. Lingua e stile

- Seconda persona singolare, tono professionale ma caldo, italiano naturale. Termini tecnici consolidati in inglese.
- **Frasi corte**: massimo ~20 parole, una sola idea per frase. Niente subordinate annidate.
- Zero riempitivi da LLM: vietati "è importante notare che", "nel panorama in continua evoluzione", "immergiamoci",
  "rivoluzionario", "game changer", superlativi non supportati dai fatti.
- **Acronimi**: alla prima occorrenza per esteso, e poi spiegati (vedi 5.1).
- **Numeri verbalizzati e arrotondati**: "circa tre dollari per milione di token", mai "2,987 $/MTok". Niente formule.
- **Nomi di modelli con versioni**: scritti come si pronunciano ("GPT cinque punto sei", "Gemini tre"), così il TTS
  non legge cifre e trattini in modo strano.
- **Niente contenuto visivo**: niente codice, niente "come vedi", niente URL letti a voce, niente tabelle.
- **Fonti citate a voce** quando si dà un fatto: "secondo il blog di OpenAI…", "lo riporta Reuters…".
  Distinguere sempre l'annuncio dell'azienda ("dichiara", "secondo l'azienda") dal dato verificato da terzi.
- **Prudenza sui fatti**: se un numero viene solo dall'azienda che vende il prodotto, dirlo. Se un dettaglio non è
  confermato, dirlo o non usarlo.

### 5.1 Spiegare ogni concetto tecnico (regola prioritaria della parte "per chi costruisce")

Chi ascolta non conosce, o non ricorda, i concetti tecnici. Nominarli non basta: vanno spiegati.

- **Ogni concetto tecnico, alla prima occorrenza della puntata, ha una spiegazione a voce** di una o due frasi:
  1. *cos'è*, in parole semplici, senza altri termini tecnici non spiegati;
  2. *un'immagine concreta* o un'analogia dalla vita quotidiana;
  3. *perché conta qui*, cioè cosa cambia nella notizia di cui si parla.
- **Ogni puntata è autosufficiente**: un concetto si rispiega anche se è stato spiegato in una puntata precedente.
  Chi ascolta non ricorda le puntate passate.
- Vale per tutto ciò che un programmatore generico può non sapere. Per esempio: architetture (Mixture of Experts,
  transformer, attenzione lineare, modello denso), addestramento (pre-addestramento, fine-tuning, distillazione,
  apprendimento per rinforzo), inferenza (quantizzazione, KV cache, decodifica speculativa, latenza, throughput),
  misure (parametri totali e attivi, finestra di contesto, token, benchmark specifici come SWE-bench), infrastruttura
  (GPU, ASIC, kernel, WebRTC, full-duplex), licenze (pesi aperti, open source).
- Dopo la spiegazione, il termine si può usare liberamente nella stessa puntata. Se torna dopo molti minuti, si
  richiama in tre o quattro parole ("i modelli MoE, quelli con tanti esperti specializzati, …").
- **Meglio tre concetti capiti che dieci elencati.** Se lo spazio non basta, si tolgono dettagli tecnici e numeri
  secondari, non le spiegazioni. La durata massima resta 20 minuti: si accorcia la rassegna, non le spiegazioni.
- Esempio. Da evitare: "È un Mixture of Experts con 512 esperti e 24 miliardi di parametri attivi."
  Da fare: "È un modello Mixture of Experts, in sigla MoE, cioè una miscela di esperti. Immagina un ospedale con
  centinaia di specialisti: per ogni paziente lavorano solo i pochi giusti, non tutti. Allo stesso modo, il modello
  ha in totale quattrocentoventi miliardi di parametri, cioè i numeri che ha imparato durante l'addestramento, ma
  per ogni parola ne usa solo ventiquattro miliardi. Per chi costruisce vuol dire risposte di un modello grande a un
  costo di calcolo molto più basso."

## 6. Regole per il TTS

- Punteggiatura curata: virgole e punti governano la prosodia. Il cambio paragrafo è una pausa lunga.
- Corpo solo testo piano: niente markdown, elenchi, intestazioni, grassetti, URL.
- Niente parentesi lunghe: incisi brevi tra virgole.
- Un paragrafo = un'unità di respiro (3-6 frasi).
- **Pronuncia dell'inglese.** La voce è italiana e legge l'inglese all'italiana ("chip" diventa "kip"). Nello script
  si scrive normalmente: le correzioni si fanno con le sostituzioni di pronuncia. Il dizionario generale è
  `pronunce.yaml` (non si modifica durante la run). Le parole nuove della puntata, come nomi di persone, prodotti e
  aziende, vanno in `puntate/AAAA-MM-GG/pronunce.yaml`, nello stesso formato: `"Swinnerton": "suìnnerton"`.
  Si scrivono come le leggerebbe un italiano: "c" + i/e per il suono "ci" ("cip"), "sh" per "sc" ("chesh"),
  "u" per w ("uèit"), "ai" per la i lunga inglese ("hai"), accento grave sulla sillaba tonica ("àutput").
  `produce.py --verifica` elenca le parole che sembrano inglesi e non sono coperte. Per ognuna: se è un nome o una
  parola che la voce italiana sbaglierebbe, si aggiunge; se si legge bene così com'è, si lascia.
  Per controllare: `espeak-ng -v it -q -x "<grafia>"` mostra come la voce la leggerà (la voce usa espeak-ng).

## 7. Formato dei file

`puntate/AAAA-MM-GG/script.md`:

```markdown
---
titolo: "<giorno> <data>: <tema principale in poche parole>"
descrizione: "<1-2 frasi per il feed: le notizie approfondite>"
data: "AAAA-MM-GG"
---

<paragrafo 1: solo testo piano.>

<paragrafo 2: solo testo piano.>
```

Esempio di titolo: "Lunedì 21 dicembre: GPT-Live 1.2, DeepSeek V4.1 e il codice di condotta UE".

`puntate/AAAA-MM-GG/pronunce.yaml` (facoltativo): pronunce delle parole nuove della puntata, vedi sezione 6.

`puntate/AAAA-MM-GG/shownotes.md`: riassunto (max 120 parole), sezione "Approfondimenti" con le fonti di ciascuno,
sezione "Rassegna" con un link per notizia, glossario dei termini introdotti (termine: definizione in una riga).
Tutti i link in formato `[testo](url)`.

`puntate/AAAA-MM-GG/notizie.yaml` (letto da produce.py per aggiornare storico.yaml):

```yaml
periodo_dal: "2026-12-18T05:00:00+00:00"
periodo_al: "2026-12-21T05:00:00+00:00"
approfondimenti:
  - titolo: "OpenAI rilascia GPT-Live 1.2 con video full-duplex"
    url: "https://openai.com/index/introducing-gpt-live-1-2"
rassegna:
  - titolo: "..."
    url: "..."
```

## 8. Checklist di revisione (da applicare punto per punto prima della produzione audio)

1. Ogni approfondimento ha sia "il quadro" sia "per chi costruisce", annunciati a voce?
2. Ogni approfondimento ha vantaggi **e** svantaggi/rischi espliciti?
3. Ogni approfondimento ha almeno un esempio concreto orientato a chi costruisce soluzioni GenAI?
4. Ci sono al massimo 3 approfondimenti, e ognuno merita davvero lo spazio?
5. Il corpo è tra 750 e 3.100 parole?
6. Ci sono apertura, mappa, rassegna, riepiloghi in una frase e chiusura con "una cosa sola"?
7. Contenuto che presuppone supporto visivo (codice, URL, formule, tabelle, "come vedi")? → riscrivere a voce.
8. **Ogni concetto tecnico e ogni acronimo ha, alla prima occorrenza, la spiegazione della sezione 5.1** (cos'è in
   parole semplici, un'immagine concreta, perché conta qui), anche se è stato spiegato in puntate precedenti?
   Rileggi la parte "per chi costruisce" come la sentirebbe chi non ricorda nulla di architetture e addestramento.
   Nomi di modelli scritti come si pronunciano?
9. Numeri verbalizzati e arrotondati?
10. Frasi oltre ~25 parole? → spezzare.
11. Riempitivi da LLM, superlativi gratuiti, ripetizioni involontarie? → tagliare.
12. **Ogni fatto e numero dello script è nel brief.md con URL?** Se no, si elimina o si verifica. Le affermazioni
    delle aziende sono attribuite all'azienda?
13. Corpo solo testo piano a paragrafi, senza markdown?
14. Nessun dato personale, nessun riferimento a chi ascolta come persona specifica?
15. Lettura mentale ad alta voce: passaggi innaturali o ambigui all'ascolto? → riscrivere.
16. Le parole segnalate da `--verifica` come "pronuncia da controllare" sono state valutate una per una, e quelle
    che la voce italiana sbaglierebbe sono in `puntate/AAAA-MM-GG/pronunce.yaml`?
