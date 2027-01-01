# Brief — puntata del 2026-12-21 (lunedì)

## 1. Periodo
Dal 2026-12-17T23:28+00:00 al 2026-12-20T23:28+00:00 (prima puntata in assoluto: ultime 72 ore).

## 2. Copertura
- Feed letti: 24 (OpenAI, Google AI blog, Google Research, NVIDIA developer blog, AWS ML blog, Apple MLR, The Decoder, TechCrunch AI, The Verge AI, Ars Technica AI, Hugging Face blog e Daily Papers, Simon Willison, Latent Space, Interconnects, Ahead of AI e altri senza voci nel periodo).
- Feed falliti: Hacker News (HTTP 502). Nessun segnale HN disponibile.
- Fonti controllate a mano (WebFetch):
  - Anthropic news: ok (2 voci: salvaguardie sulla ricerca AI, Claude Conjectures).
  - Meta AI blog: ok, nessuna voce nel periodo.
  - Mistral news: ok (Mistral 5 Nano e Flash, 17 dic).
  - xAI: FALLITO (HTTP 403).
  - DeepSeek news: FALLITO (HTTP 404).
  - Note di rilascio API OpenAI: ok (GPT-Live-1.2, 18 dic).
  - Note di rilascio API Anthropic: ok (18 dic: immagini da strumenti MCP in beta, cambio certificati TLS a chiavi P-384, scansione aggiornamenti plugin; 17 dic: Enterprise Frontier Safeguards beta). Letti solo i primi 100.000 caratteri della pagina.
  - Note di rilascio API Gemini: ok (Gemini Helium GA, modalità video automatica, 18 dic).
  - VentureBeat AI: ok (7 titoli nel periodo).
  - Reuters: non leggibile (WebFetch bloccato). The Batch: ok (numero 384, 18 dic, solo titolo).
- Ricerche WebSearch di completamento: non eseguite (copertura già ampia da feed e pagine).
- Pagine rifiutate dallo strumento (non leggibili): arstechnica.com (articolo Gemini Helium), theverge.com (articolo FTC/DOJ), the-decoder.com (articolo sugli agenti: paywall, solo l'incipit).

## 3. Approfondimenti

### A. GPT-Live-1.2 e la voce in tempo reale con video (full-duplex)
Dichiarazioni OpenAI (fonte primaria: https://openai.com/index/introducing-gpt-live-1-2, 18 dic):
- GPT-Live-1.2 aggiunge video full-duplex nativo: ascolta, parla e vede contemporaneamente. Il full-duplex audio c'era già con GPT-Live-1.
- Elabora in continuo voce e fotogrammi dalla fotocamera o dallo schermo condiviso del telefono; decide quando parlare e quando passare il ragionamento complesso ai modelli di frontiera di OpenAI. La fotocamera è attiva solo quando l'utente avvia il video.
- Usi citati: riconoscere piante e monumenti, guida passo passo (lavastoviglie, gomma bucata), correzioni proattive (posizione di yoga), traduzione di menu e cartelli.
- ChatGPT: modello vocale predefinito per Plus, Pro, Business ed Enterprise. Free e Go usano GPT-Live-1.2 Quip. Video e condivisione schermo su iOS e Android per i piani a pagamento. Advanced Voice è stato ritirato a inizio dicembre.
- 15 nuove voci in ChatGPT, 10 nuove nell'API. Nell'API c'è il parametro speech_eagerness per regolare la prontezza con cui il modello risponde.
- Benchmark dichiarati da OpenAI: migliore o pari su 4 benchmark video su 5 e migliore su 4 benchmark voce su 5.
- Limiti ammessi da OpenAI: può perdere movimenti rapidi, leggere male testo piccolo, o dire che l'utente ha fatto un passaggio che ha saltato.
- Prezzi e latenza non indicati nella pagina.
- Risultati dei clienti (dichiarati dall'azienda): Fin circa 20% di affidabilità in più rispetto a GPT-Live-1.1.
Note di rilascio API OpenAI (https://developers.openai.com/api/docs/changelog, 18 dic): GPT-Live-1.2 accetta video live durante le chiamate vocali, la camera si condivide senza riavviare la chiamata, se la sessione usa questo modello e il video è nell'offerta WebRTC; dieci voci integrate; un'opzione per la delega con le risposte e un'impostazione sul tempo concesso prima della risposta.
Conferma indipendente (stampa): TechCrunch (https://techcrunch.com/2026/12/18/openai-adds-live-video-chat-to-chatgpt/) conferma il lancio il 18 dic, il modello predefinito per i piani a pagamento e Quip per Free e Go, e che gli sviluppatori hanno l'API (Be My Eyes la sta provando). Non riporta critiche.
Dati di terze parti riportati da Latent Space (https://latent.space/p/ainews-gpt-live-1-2/, 19 dic; i numeri derivano da Artificial Analysis e dal blog OpenAI, la pagina non li verifica in proprio):
- Prezzi base OpenAI: 3 dollari all'ora di audio, 4,20 dollari all'ora con video, 1,20 dollari all'ora in standby. Ragionamento e strumenti nel backend si pagano a parte.
- Delega al backend: fino a 8 fotogrammi video campionati e 15 secondi di audio recente (audio facoltativo).
- Compattazione del contesto voce a partire dal 90% di una finestra da 128.000 token, con fino a 8.192 token di storia conservati.
- Artificial Analysis: GPT-Live-1.2 è quinto nell'indice Speech-to-Speech con 88,3; primo su τ-Voice 2.0 con 89,1%; tempo al primo audio 1,40 secondi.
- Limiti: il livello di front-end non ha accesso diretto agli strumenti; i fotogrammi precedenti si perdono quando il contesto viene compattato.
Concorrenti, sempre da Latent Space: Google Gemini Live Duplex 1 (16 dic), primo modello audiovisivo full-duplex di Google, primo nell'indice Speech-to-Speech con 90,9; Gemini 4 Live (2 dic) con tempo al primo audio 0,39 secondi. Stime di costo per ora di audio in ingresso (Artificial Analysis): Duplex 1 circa 8,12 dollari, Gemini 4 Live circa 4,15 dollari.
Thinking Machines, modello Inkling Interaction (https://techcrunch.com/2026/12/17/thinking-machines-launches-its-real-time-ai-model-in-limited-preview-about-seven-months-after-first-showing-it/): anteprima pubblica limitata dal 17 dic; demo web gratuita negli Stati Uniti, sessioni fino a sei minuti, 15 al giorno; sviluppatori in lista d'attesa. Dichiarati: circa 410 miliardi di parametri; indice speech-to-speech 86,9 contro 86,6 di Gemini 4 Live; tempo di avvio della risposta circa 0,55 secondi contro 0,41 di Gemini 4 Live. Limiti ammessi: spesso aspetta che l'utente smetta di parlare prima di avviare un compito; la demo web guarda il video una volta al secondo e può perdere movimenti rapidi. Latent Space aggiunge: 11,6 miliardi di parametri attivi, prezzo API non comunicato.
Voci critiche: nessuna trovata nelle fonti lette; le cifre sono per lo più dichiarazioni dei fornitori o stime di Artificial Analysis.

### B. Gemini Helium (Google)
Fonte primaria: note di rilascio API Gemini (https://aistudio.google.com/docs/changelog, 18 dic): gemini-helium è disponibile in generale (GA) nel livello gratuito e in quello a pagamento, con Interactions API e generateContent; succede a gemini-4-hydrogen; finestra di contesto da un milione di token; cinque livelli di ragionamento; nuova modalità video "auto" che sceglie tra elaborazione statica per clip brevi e agentica per video lunghi, predefinita su Helium.
Fonte indipendente: VentureBeat (https://venturebeat.com/technology/google-launches-new-faster-more-capable-low-end-ai-model-gemini-helium-at-1-50-7-50-and-251-tokens-per-second, 18 dic). Il titolo di Ars Technica (https://arstechnica.com/ai/2026/12/google-drops-ai-version-numbers-announces-gemini-helium-as-new-lightweight-option/, solo titolo dal feed) dice che Helium supera Hydrogen usando meno token.
- Prezzo standard: 1,50 dollari per milione di token in ingresso, 7,50 in uscita; Flex e Batch metà prezzo; Priority 2,70 e 13,50. Stesso prezzo di Hydrogen. Cache implicita 0,075 dollari per milione (sconto del 95%), da prompt di almeno 4.096 token. I token di ragionamento si pagano come output.
- Contesto: 1.048.576 token condivisi tra input, ragionamento e output; output massimo predefinito 65.536. Ingressi: testo, immagini, audio, video, PDF. Uscita: solo testo. Livelli: minimal, low, medium, high (predefinito), xhigh.
- Velocità: 251 token al secondo contro 188 di Hydrogen a xhigh.
- Dichiarazioni Google: a ragionamento predefinito pareggia il punteggio massimo di Hydrogen con oltre il 40% di token di output in meno; azioni non richieste più che dimezzate; affermazioni inventate quasi dimezzate; sui prompt injection indiretti attacchi riusciti 1,3% contro 3,7% di Hydrogen.
- Benchmark: indice Artificial Analysis v5.1 a xhigh 55 contro 50 di Hydrogen; HLE-Diamond 64,7% contro 58,8%; GraphWalks su contesti lunghi 86,8% contro 58,5%; Terminal-Bench 4.1 60,0% contro 59,7% (Claude Sonnet 5.5: 63,9%, secondo Google). Guadagni multimodali quasi nulli (Video-MME-v2 64,6% contro 64,1%).
- Confronto Artificial Analysis (via VentureBeat): Helium a xhigh 55, costo per compito 3,80 dollari, 11,0 minuti; a high 50, 2,28 dollari, 6,4 minuti. GPT-6.2 Sol: 54, 1,14 dollari, 12 minuti. Claude Sonnet 5.5 (max): 52, 8,91-10,02 dollari, circa 30 minuti. Mistral 5 Flash 37; DeepSeek V4.1 Flash 1214 38.
- Svantaggi riportati: a xhigh il costo per compito è circa 3,3 volte quello di GPT-6.2 Sol per verbosità (166.000 token di output per compito contro 45.400); modello chiuso, senza pesi né self-hosting; dipendenza da termini, limiti e default di Google; test della comunità ancora ai primi passi.
- Cambiamenti di API segnalati: i PDF sono resi di default solo come immagini di pagina, senza testo estratto; niente caching esplicito, solo implicito; temperature e top_p ignorati; top_k restituisce errore 400 sull'Interactions API; Hydrogen senza data di dismissione.
- Disponibilità: Gemini API, Google AI Studio, Google Antigravity; app Gemini, AI Mode per abbonati AI Pro e Ultra.

### C. Mistral 5 Nano e Flash
Fonte primaria: Mistral (https://mistral.ai/news/mistral-5/, 17 dic; elencato nella pagina news di Mistral).
- Nano: 95 miliardi di parametri totali, 7 miliardi attivi; Flash: 422 miliardi totali, 24 miliardi attivi. Entrambi modelli Mixture of Experts a pesi aperti, multimodali. Pre-addestrati dai team di Mistral e dei modelli Nemotron di NVIDIA, post-addestrati da Mistral. Versione in anteprima.
- Prezzi per milione di token: Flash 0,21 dollari in ingresso, 0,025 in cache, 0,60 in uscita; Nano 0,105, 0,0125 e 0,30.
- Licenza: Mistral 5 Ecosystem Open-Weight, definita "una licenza MIT modificata"; test e benchmark consentiti. Pesi su Hugging Face, API su piattaforma Mistral e OpenRouter; Nano gira su una sola GPU NVIDIA Hopper.
- Dichiarazioni Mistral: indice Artificial Analysis Flash 40,4 e Nano circa 35,6; benchmark interno su 200 pull request: Flash 77% contro 60% di Mistral Large 4. Accesso offensivo alla sicurezza informatica limitato a partner verificati.
Fonte indipendente: VentureBeat (https://venturebeat.com/technology/mistral-5-surprises-with-nano-and-flash-models-that-outperform-its-prior-flagship-at-1-11-to-2-5-the-size-and-nano-runs-on-a-single-gpu, 18 dic):
- Architettura: 512 esperti instradati (10 per token più uno condiviso), attenzione lineare ibrida, previsione di 3 token; contesto da 1 milione di token; testo e immagini in ingresso; Nano addestrato su 21 mila miliardi di token, Flash su 30 mila miliardi. Mistral Large 4 aveva circa 1,05 mila miliardi di parametri.
- Artificial Analysis: indice Flash 40, Nano 36, Large 4 26. Indice agenti di coding v2.1: Flash 43, Nano 31, Large 4 41, DeepSeek V4.1 Flash 1214 49. Velocità: Nano 372 token al secondo, Flash 259.
- Hardware: Nano almeno una H100 da 80 gigabyte; Flash 8 H100 o 2 B200.
- Licenza: gratuita per la maggior parte, ma i fornitori di modelli come servizio e le organizzazioni con oltre un miliardo di dollari di ricavi annui devono avere una licenza commerciale. Open-weight, non open source secondo OSI.
- Svantaggi: Nano è prolisso (115.000 token di output per compito contro 77.400 di mediana) e lento al primo token (21 secondi contro 5); in coding Nano sta 10 punti sotto Large 4 e Flash solo 2 sopra; Flash 6 punti sotto DeepSeek V4.1 Flash 1214. Punteggi di sicurezza informatica preliminari, red teaming esterno fino a inizio gennaio. Numeri discordanti tra materiali Mistral sul punteggio di Nano e sui parametri attivi.

Pagine fuori lista usate: nessuna.

## 4. Rassegna
1. Anthropic limita la ricerca AI. Fonte: Anthropic (https://www.anthropic.com/news/expanding-safeguards-ai-research, 18 dic). Dichiara blocchi sulla ricerca di pre-addestramento di LLM (dati, tokenizer, architetture, ottimizzatori, scaling) a partire dal prossimo modello Opus, e modifiche di addestramento già applicate dal lancio di Claude Fable 5.2 su pre-addestramento, architetture e kernel. Il lavoro bloccato ricade su un modello Claude precedente, in modo visibile. Non toccati: modelli interni Anthropic e machine learning non LLM. Motivo dichiarato: i guadagni di efficienza algoritmica si diffondono e non si richiamano. Critica: Interconnects, "Anthropic's guardrails against open science will rapidly increase AI risk" (https://www.interconnects.ai/p/anthropics-guardrails-against-open, 19 dic); TechCrunch titola "Is Anthropic restricting AI research for safety — or to 'kneecap' its competitors?" (https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/).
2. Claude Conjectures. Anthropic dice che i suoi agenti hanno generato "decine di migliaia" di congetture in biologia e offre fino a 100 milioni di dollari di sovvenzioni a scienziati che le verifichino (The Verge, https://www.theverge.com/ai-artificial-intelligence/1059029/anthropic-claude-conjectures-biology-hypotheses, 18 dic; Anthropic news, https://www.anthropic.com/conjectures). Latent Space parla di 2,3 milioni di piste generate e quattro risultati sperimentali preliminari (https://latent.space/p/ainews-claude-conjectures/).
3. OpenAI ed Etched. OpenAI dichiara che i suoi modelli hanno scritto in 28 ore un kernel per il chip Etched (architettura non nei dati di addestramento) arrivato al 97% del limite di prestazioni stimato per una singola operazione; con DeepSeek-V3.1 la generazione è più veloce dal 27% al 116% secondo il carico (The Decoder, https://the-decoder.com/openai-shows-the-ai-self-optimization-potential-anthropic-warned-about/; OpenAI, https://openai.com/index/faster-inference-with-etched). Tutti dati dichiarati da OpenAI, senza verifica indipendente.
4. OpenAI e la congettura di Birch e Swinnerton-Dyer. OpenAI sostiene che un modello interno abbia prodotto una dimostrazione della forma debole, con formalizzazione in Lean e testo su GitHub; non verificata né sottoposta a revisione paritaria (The Decoder, https://the-decoder.com/openai-claims-its-internal-ai-model-has-cracked-another-major-unsolved-problem-in-mathematics/). Scott Aaronson ha detto che l'impatto immediato sarà probabilmente limitato. Il Clay Institute ricorda che la verifica formale non equivale alla comprensione umana.
5. Il Senato USA approva all'unanimità nuovi controlli sull'export di chip: blocca i chip AI più potenti verso avversari come Cina e Iran, le vendite di macchinari per produrli, e richiede di tracciare la posizione dei chip avanzati. La Camera potrebbe esaminarlo lunedì (TechCrunch, https://techcrunch.com/2026/12/20/us-senate-passes-new-chip-export-controls/).
6. FTC e DOJ: i "reverse acquihire", cioè accordi in cui un'azienda assorbe talenti e tecnologia di una startup, devono passare dalla revisione antitrust (The Verge, https://www.theverge.com/policy/1059671/ftc-doj-reverse-acquihires-antitrust, 18 dic; solo dal feed).
7. Agente singolo contro team di agenti. Ricercatori di Cambridge e Google Cloud AI Research: su Claude Sonnet 5 e Gemini 3.8 Flash, agenti singoli ottimizzati hanno pareggiato o battuto ogni team testato, di solito costando meno (The Decoder, https://the-decoder.com/maybe-your-ai-setup-doesnt-need-a-whole-team-of-agents-after-all/; testo del feed, articolo dietro paywall).
8. Termini di servizio contro i test indipendenti. Ricercatori di Stanford hanno analizzato oltre 30.000 contratti: la quota di contratti di prodotto che limitano i test è cresciuta di circa il 70% tra il 2019 e il 2026 (The Decoder, https://the-decoder.com/tech-companies-are-using-terms-of-service-to-block-independent-ai-tests/).
9. API Claude: dal 18 dic i certificati di API, Console e claude.ai passano a chiavi P-384; chi usa TLS 1.2 senza P-384 deve abilitare TLS 1.3. In futuro l'API richiederà TLS 1.3. In beta anche le immagini restituite dagli strumenti MCP (https://platform.claude.com/docs/en/release-notes/api).

## 5. Escluse
- Storie di clienti OpenAI (Qodo, Abundance Wealth), Marketing plugin di ChatGPT: marketing.
- GLM 5.4 su Amazon Bedrock (https://aws.amazon.com/blogs/machine-learning/introducing-glm-5-4-on-amazon-bedrock/): rilevante ma poco spazio; nessuna fonte indipendente letta.
- Meta Muse Glimmer 1.5 e Muse Video 2 (solo titoli VentureBeat): contenuto non letto, non verificabile.
- Meta usa le chat con Muse per gli annunci (The Decoder): consumer, di minore impatto per chi costruisce.
- Nadella sulla cybersicurezza, prestiti per OpenAI, FAA, causa su Gemini, EFF: notizie di contesto, non tecniche.
- Skydive su Windows, Thinking Machines già inclusa nel primo approfondimento.
- Papers HF: nessuno con fonte secondaria.
