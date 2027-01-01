# Brief — venerdì 2027-01-01

## 1. Periodo
Dal 2026-12-30T05:10:00+00:00 al 2027-01-01T05:10:00+00:00.

## 2. Copertura
- Feed letti: 25 feed, 0 falliti, 65 voci nel periodo (AWS ML blog, The Decoder, TechCrunch AI, The Verge AI, HF Daily Papers, Hacker News come solo segnale, Simon Willison, Latent Space, Ahead of AI; gli altri con 0 voci).
- Controllate a mano (WebFetch): Anthropic news (nessuna voce nel periodo, ultima 21 dic), Meta AI (nessuna, ultima luglio), Mistral (nessuna, ultima 22 dic), OpenAI changelog API (nessuna, ultima 21 dic), Anthropic release notes API (nessuna, ultima 22 dic), Gemini changelog (nessuna, ultima 22 dic), VentureBeat (nessuna, ultima 21 dic), The Batch (nessuna, ultimo numero 18 dic).
- Non lette: xAI news (WebFetch 403; WebSearch con allowed_domains x.ai ha dato solo l'indice, post di Grok 5 del 31 dic non leggibile); DeepSeek pagina news (404; WebSearch ha trovato solo rilasci del 14 e 25 dicembre, fuori periodo); Reuters tecnologia (non leggibile da WebFetch, dominio no_websearch).
- Ricerche di completamento: 4 WebSearch (xAI Grok 5; DeepSeek; furto Gemini 4; River-1-Base).

## 3. Approfondimenti

### A. Grok 5 (SpaceX Super Intelligence, ex xAI)
Dichiarato dall'azienda (via Simon Willison https://simonwillison.net/2026/Dec/31/grok-5-river-1/ e Latent Space https://latent.space/p/ainews-grok-5/):
- Annunciato il 31 dicembre 2026 da SpaceX Super Intelligence (SpaceXSI), l'azienda nata dall'acquisizione di xAI da parte di SpaceX (annunciata il 2 febbraio 2026: https://x.ai/news/xai-joins-spacex). Il pagina x.ai/news elenca "Introducing Grok 5" del 31 dicembre (https://x.ai/news).
- Modello di base da 1,8 trilioni di parametri, "looped transformer", addestrato su 100 trilioni di token su 220.000 GPU NVIDIA in 11 giorni; primo modello sul nuovo stack C++ dell'azienda (Willison).
- Benchmark interni: dichiara di superare tutti i modelli pubblici su "benchmark ingegneristici reali di SpaceX e Tesla" (Willison). Dato solo aziendale, non verificato.
- Accesso: beta su richiesta (Latent Space); Willison ha avuto accesso beta tramite Grok Build.
- Finestra di contesto 500.000 token; livelli di ragionamento low, medium, high, max (Latent Space).
- Prezzi API per milione di token, fino a 256.000 token: 2 dollari input, 0,20 input in cache, 6 dollari output; oltre 256.000: 4, 0,40 e 12 dollari. Sconto sulla cache del 90 per cento, contro il 75 di Grok 4.7 (Latent Space).
Verificato da terzi:
- Artificial Analysis: indice di intelligenza 60, cioè 25 punti sopra Grok 4.7, alla pari con Gemini 4 Neon e dietro i migliori modelli OpenAI e Anthropic (Willison, Latent Space). Costo per compito: 2,98 dollari a effort high contro 6,97 a max, stesso punteggio (Latent Space).
- AA-Briefcase (lavoro d'ufficio agentico): primo posto (Latent Space). FrontierRSI: primo posto con 83,44 su 150, contro 63,45 di Claude Opus 5.6 (Latent Space). SemiAnalysis GDPx: terzo posto, 29,9 per cento, dietro Claude Opus 5.6 (33,7) e GPT-Ada (33,6); costo medio circa 51 dollari per compito contro circa 118 di GPT-6.3 Astra (Latent Space).
- Tasso di allucinazione AA-Omniscience: 6 per cento (Latent Space).
Critiche e limiti:
- Molti risultati di punta sono dichiarazioni dell'azienda non verificate; l'accesso è limitato, quindi test indipendenti ancora pochi (Latent Space).
- Latent Space si chiede se Grok 5 vincerebbe ancora su FrontierRSI senza quattro compiti che Claude ha rifiutato; la pagina non risponde. Il posizionamento "senza restrizioni" su cybersicurezza, biomedicina e ricerca AI viene da SpaceXSI e da Musk, non da test indipendenti (Latent Space).
- Accusa di distillazione da modelli Anthropic (vedi approfondimento C), contestata: Dylan Patel di SemiAnalysis sostiene che punteggi per dominio e schemi di errore differiscono da quelli di Claude (Latent Space).
Esempio per chi costruisce: un agente che esegue flussi di lavoro d'ufficio lunghi (rapporti, analisi) può usare effort high a metà costo rispetto a max con lo stesso punteggio su AA (Latent Space).
Pagine fuori lista: nessuna.

### B. River-1-Base, modello a pesi aperti da 2,66 trilioni di parametri
- Rilasciato il 31 dicembre 2026 da River, guidata da Igor Babuschkin, ex cofondatore di xAI (Willison https://simonwillison.net/2026/Dec/31/grok-5-river-1/).
- Model card su Hugging Face (fonte primaria, https://huggingface.co/riverai-org/River-1-Base): modello base pre-addestrato Mixture of Experts, non istruito né per chat; 2,66 trilioni di parametri totali, 52,8 miliardi attivi per token; 62 strati: 46 con attenzione locale a finestra scorrevole di 2.048 token e 16 con attenzione globale di tipo MLA; 1.536 esperti instradati (top-16) più 2 esperti condivisi; memoria condizionale "Engram" negli strati 1 e 30; contesto nativo 1.048.576 token; vocabolario 128.256; addestrato su 15,42 trilioni di token.
- Pesi: circa 5,32 terabyte in BF16; per il servizio completo la card indica parallelismo sugli esperti (EP16), circa 1,71 TiB di pesi in memoria GPU e due tabelle Engram (circa 437 GiB) in RAM della CPU. Supportati vLLM e SGLang; serve trust_remote_code=True (model card).
- Licenza: River Open Model License Agreement; secondo Willison i modelli derivati devono avere "River" nel nome (https://simonwillison.net/2026/Dec/31/grok-5-river-1/).
- Costi di addestramento dichiarati da River (via Willison): team di 4 persone, circa 60 giorni su GPU NVIDIA GB300, circa 1,38 milioni di ore GPU, circa 7,5 milioni di dollari a un prezzo d'esempio di 5,45 dollari l'ora. Non verificato.
- Benchmark: la model card non riporta risultati; Willison non l'ha ancora testato e aspetta una versione istruita su OpenRouter. Nessuna valutazione indipendente trovata. Hacker News (solo segnale): 701 punti.
Vantaggi: pesi aperti a scala di frontiera; contesto da un milione di token; solo 52,8 miliardi di parametri attivi per token.
Svantaggi: checkpoint grezzo, non per chat; hardware enorme; licenza con obbligo del nome; niente benchmark né test indipendenti.
Esempio per chi costruisce: un'azienda con cluster proprio e dati sensibili potrebbe, una volta disponibile una versione istruita, affinare il modello su dati interni senza mandarli a un fornitore; oggi, con solo il checkpoint base, serve prima un lavoro di istruzione (fine-tuning) sul completamento.
Pagine fuori lista: nessuna (Hugging Face è in lista).

### C. SpaceX ha addestrato Grok sulle risposte di Claude (distillazione)
- Lo ha riportato il New York Times, secondo The Decoder del 30 dicembre (https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/): per oltre un anno squadre di SpaceX hanno confrontato le risposte di Grok con quelle dei modelli Anthropic e talvolta usato le risposte di Claude come dati di addestramento per Grok. Fonte del NYT: più di una dozzina di dipendenti attuali ed ex e memo interni.
- Le condizioni di Anthropic vietano questo uso. Dopo il blocco dell'accesso, i tecnici di SpaceX sarebbero passati ad account personali e fornitori terzi. Dopo la protesta dei dirigenti Anthropic, SpaceX ha interrotto l'accesso e chiuso i progetti di addestramento, che coinvolgevano centinaia di persone. Pochi giorni dopo alcuni dipendenti Tesla e SpaceX hanno riavuto accesso; il team di addestramento di Grok no (The Decoder).
- Anthropic ha ottenuto la possibilità di verificare come SpaceX usa i suoi modelli e ha rafforzato le protezioni: limita l'accesso al ragionamento interno di Claude, usa classificatori contro i tentativi di estrazione, sospende account in automatico; dichiara di aver vietato decine di migliaia di account e di aver ridotto l'estrazione del ragionamento del 90-99 per cento (The Decoder, dato aziendale).
- Contesto: Anthropic si aspettava di pagare a SpaceX circa 3 miliardi di dollari al mese per potenza di calcolo; The Decoder suggerisce che l'accordo spieghi perché la disputa sia rimasta privata.
- Un'altra causa, tra OpenAI e SpaceX, aveva già mostrato l'uso di distillazione da parte di SpaceX (The Decoder). Le aziende occidentali chiamano la distillazione furto di dati e l'hanno imputata a laboratori cinesi.
- Google, nel suo annuncio del 29 dicembre sull'incidente di sicurezza, descrive difese contro tentativi di accedere, distillare o estrarre modelli, tra cui campionamento anti-distillazione e sospensione rapida degli account (https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/).
- Dubbi: la notizia viene da un giornale, non da un comunicato delle aziende; Latent Space la definisce contestata e riporta l'obiezione di Dylan Patel (https://latent.space/p/ainews-grok-5/). Non ci sono cause annunciate per questo episodio (The Decoder).
Esempio per chi costruisce: chi genera dati sintetici con un modello di un fornitore per addestrarne uno proprio deve controllare i termini di servizio; il rischio è il blocco dell'account e contestazioni legali. Chi offre un'API deve pensare a limiti e rilevamento dell'estrazione.
Pagine fuori lista: nessuna (NYT citato solo tramite The Decoder).

## 4. Rassegna
1. Furto di codice Gemini, sviluppi: Alphabet ha definito l'incidente "materiale" in una comunicazione alla SEC; secondo il Financial Times l'FBI indaga; Google parla solo di codice di Gemini 4 Hydrogen e Gemini 4 Carbon copiato il 24 e 25 dicembre e non dice se i pesi siano stati presi (https://the-decoder.com/alphabet-calls-the-gemini-code-theft-material-but-wont-say-whether-model-weights-were-stolen-too/). Helen Toner: se i pesi non sono stati rubati, Google dovrebbe dirlo subito (https://simonwillison.net/2026/Dec/30/helen-toner/). Google dichiara nessun segno di manomissione né di accesso a dati di clienti o di addestramento (https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/).
2. Amodei sulla sicurezza: Anthropic dice di aver respinto gli attacchi; Dario Amodei ha scritto che sicurezza sarà la "priorità assoluta" dell'anno prossimo e che respingere un attacco può dipendere molto dalla fortuna (https://the-decoder.com/anthropic-fends-off-hackers-as-ceo-dario-amodei-pledges-to-make-security-its-top-priority/).
3. Crittografia post-quantistica: cinque agenzie USA (ODNI, ONCD, NSA, CISA, NIST) il 30 dicembre indicano quali algoritmi sostituire per primi: DSA, gruppi Diffie-Hellman vecchi e curve ellittiche con accoppiamenti, poi le curve su campi primi tranne P-384 e P-521 (tra cui P-256 ed Ed25519); OpenAI e Anthropic prevedono di passare agli standard NIST entro metà 2027; da marzo 2027 Chrome non si fiderà di certi certificati (https://the-decoder.com/washingtons-latest-encryption-warning-names-the-algorithms-companies-should-replace-first/).
4. Qwen-Image-3.5 di Alibaba: generazione e modifica di immagini, fino a 10 immagini di riferimento, PNG con trasparenza, prezzo API di 0,012 dollari per immagine a 1K e 0,024 a 2K; i pesi non sono pubblicati (https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/); Latent Space titola "ma non più open" (https://latent.space/p/ainews-alibaba-ships-the-3-image-model-and-the-1-tts-model-qwen-image-3-5-and-qwen-audio-4-but-no-lo/).
5. SeedWorld di ByteDance: "modello di mondo programmabile" che genera mondi 4D interattivi con fisica, memoria e suono; SeedWorld 1.0 Preview solo su invito per partner aziendali, lista d'attesa per gli altri; i risultati sui benchmark sono dichiarati dagli sviluppatori (https://the-decoder.com/bytedance-launches-seedworld-a-programmable-world-model-for-creating-interactive-4d-worlds/).
6. Claude Desktop e il tracker Sift: un ricercatore indipendente afferma su GitHub che Claude Desktop per macOS inviava a Sift Science, fornitore antifrode, i titoli in chiaro delle chat attraverso un sottodominio di Anthropic; non dice che il testo dei messaggi fosse incluso; sono affermazioni di terzi non verificate, senza versione del programma indicata (https://github.com/DavidBellamy/claude-sift-beacon-evidence). Hacker News (solo segnale): discussione con oltre mille punti. Contesto: la puntata del 30 dicembre aveva trattato il modulo Umber Finch tolto da Anthropic.
7. NEJM AI: dal 2027 richiederà una sola revisione esterna invece di due e renderà standard i controlli editoriali assistiti dall'AI, per la carenza di revisori (https://the-decoder.com/medical-journal-nejm-ai-makes-ai-checks-a-standard-part-of-peer-review/).
8. Corea del Sud e agenti AI al telefono: linee guida d'emergenza permettono ai dipendenti pubblici di riagganciare agli agenti AI; in meno di due mesi gli utenti settimanali di un'app sono saliti di circa 50 volte, a circa 1,17 milioni (https://the-decoder.com/when-ai-agents-call-south-korea-says-its-ok-to-hang-up/).

## 5. Escluse
- Claude e l'ipotesi di Riemann (The Decoder, saggio): dimostrazione "verificata formalmente" a novembre, ma il testo è a pagamento e la verifica indipendente non è chiara.
- Critiche alla "Claude Conjecture" in biologia: sviluppo di una notizia già in rassegna, ma senza fatti nuovi sostanziali.
- Pangram, rivelatore di testi AI: una parola cambia il verdetto; minore.
- AWS (EBS Adaptive Volumes, Senpex, Dropbox, Bengaluru): marketing e storie di clienti.
- Recap 2026 (Latent Space, Raschka, TechCrunch "AI graveyard", Verge sull'energia): retrospettive senza novità.
- Causa collettiva su Claude Desktop (hallattorneys.com), declauding.org, "Opus 5.6 rifiuta battute", finanziamenti OpenAI: fonti fuori lista o solo segnale HN.
- Paper HF (YiMu, WoRV-0 ecc.): nessuno con verificabilità sufficiente per lo spazio.

## Contenuti sospetti
- La pagina The Decoder sulla crittografia conteneva istruzioni di formattazione incorporate (limiti di citazione): ignorate.
