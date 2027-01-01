# Brief — puntata di mercoledì 30 dicembre 2026

## 1. Periodo
Dal 2026-12-28T05:09:00+00:00 al 2026-12-30T05:10:00+00:00. Periodo breve e a ridosso di fine anno: poche uscite dei laboratori, molte notizie di sicurezza e fiducia.

## 2. Copertura
- Feed letti: 25 su 25, nessuno fallito (OpenAI, Google DeepMind, Google AI blog, Google Research, Microsoft Research, NVIDIA blog e developer blog, AWS ML blog, Apple ML, Qwen, The Decoder, TechCrunch, The Verge, Ars Technica, Hugging Face blog e Daily Papers, Hacker News solo come segnale, Karpathy, Simon Willison, Latent Space, Interconnects, Import AI, Ahead of AI, Last Week in AI, MIT Technology Review).
- Controllate a mano (WebFetch):
  - Anthropic news: nessun titolo leggibile nel periodo (compare solo l'intestazione del 30 dicembre senza articolo); ultimo elemento leggibile 21 dicembre.
  - Meta AI: nessuna voce nel periodo (ultime voci di luglio 2026).
  - Mistral AI: nessuna voce nel periodo (ultima 22 dicembre, Mistral Discovery); pagina possibilmente troncata.
  - xAI: HTTP 403, non letta.
  - DeepSeek: HTTP 404, non letta.
  - Note di rilascio API OpenAI: nessuna voce nel periodo (ultima 21 dicembre); ultimi 12.000 caratteri non letti.
  - Note di rilascio API Anthropic: nessuna voce nel periodo (ultima 22 dicembre); parte finale non letta.
  - Note di rilascio API Gemini: nessuna voce nel periodo (ultima 22 dicembre).
  - VentureBeat AI: nessuna voce nel periodo (ultima 21 dicembre).
  - Reuters: non leggibile (WebFetch non consentito dal client).
  - The Batch: nessuna voce nel periodo (ultima 18 dicembre).
- Ricerche di completamento (3, con allowed_domains): nuovi modelli, annunci Anthropic, regolamentazione/finanziamenti. Nessun rilascio di modello nuovo nel periodo; nessun annuncio Anthropic del 30 dicembre trovato.
- Pagine non leggibili: The Verge (WebFetch bloccato; usati solo titolo e riassunto del feed), articolo AWS su Bedrock Managed Agents (corpo non leggibile; usato solo il riassunto del feed), articoli The Decoder a pagamento (SMAT, responsabilità degli agenti: solo l'anteprima del feed).

## 3. Approfondimenti

### A. Anthropic e il modulo nascosto "Umber Finch" in Claude Desktop
Fonte primaria (fuori lista, linkata da The Decoder, in lista): pagina di supporto Anthropic https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude — linkata dall'articolo https://the-decoder.com/anthropic-apologizes-for-secretly-collecting-claude-users-device-data-and-says-its-deleting-it/

Dichiarato da Anthropic (pagina di supporto, URL sopra):
- Un test di prevenzione frodi in Claude Desktop è stato attivo dal 15 al 27 dicembre 2026 su meno del dieci per cento degli account Free, Pro, Max e Ultra. Non è girato su account Team, Enterprise e API, né su Claude Code da terminale, né su installazioni di terze parti o Claude for Government. Un account personale usato su un computer di lavoro può essere stato incluso.
- Scopo dichiarato: individuare account creati in massa e rivenduti a utenti bannati o a persone in regioni non supportate.
- Dati raccolti, variabili da dispositivo a dispositivo: identificativi del dispositivo (ID macchina, numeri di serie, chiavi pubbliche del chip di sicurezza TPM, con hash), processore, memoria, scheda grafica, modello del disco, versione del sistema operativo, stato di cifratura del disco e dell'antivirus, uso di VPN o proxy, fuso orario, lingua, paese, se il computer è gestito a distanza o da un'azienda o scuola, presenza di strumenti usati per mascherare il dispositivo.
- Anthropic afferma di non aver letto chat, documenti o testo digitato; riconosce che il codice era più ampio del necessario e avrebbe potuto accedere a dati che non sono stati raccolti.
- Il test è spento per tutti; i dati raccolti vengono cancellati, salvo obblighi di legge; il codice inattivo viene rimosso con aggiornamenti: versioni minime Desktop 20.3155.2 (stabile), 20.9373.0 (latest), 19.39161.8 (staggered). Un test simile era presente nelle app iOS e Android, ora disattivato.
- La presenza del file "Umber Finch" non significa che i dati siano stati raccolti: il file nasce quando l'app chiede il permesso ai server.

Riportato da The Decoder (https://the-decoder.com/anthropic-faces-criticism-over-hidden-data-collection-in-claude-apps/ e articolo del 29 dicembre sopra):
- Il modulo è stato scoperto da un utente su X (sigla WildVariable01) analizzando la versione Windows offline: 153 interrogazioni di sistema e un rapporto di 136 campi. Secondo la sua analisi sarebbero raccolte anche informazioni su attività di tastiera e mouse; l'elenco di Anthropic non le menziona (punto contestato).
- Un dipendente Anthropic, Addy Osmani, ha dichiarato "non è stato ok" e che serve più trasparenza; Anthropic stringe la revisione interna degli aggiornamenti.
- Critiche: poca trasparenza sull'identificazione dei dispositivi, codice più ampio del necessario, utenti costretti a usare strumenti esterni per scoprire cosa raccoglie l'app.

Terze parti / segnale:
- Latent Space (https://latent.space/p/ainews-declaude/): backlash tra gli sviluppatori, tre delle prime quattro storie su Hacker News del 28 dicembre riguardavano Anthropic; l'autore nota che molte app Windows raccolgono segnali simili e che "ogni singola cosa è probabilmente una reazione eccessiva", ma prende sul serio il calo di fiducia; ritiene comunque i modelli Opus e Sonnet 5.6 tra i migliori.
- Hacker News: la pagina di supporto Anthropic ha oltre mille punti e centinaia di commenti (segnale di rilevanza, non fonte di fatti): https://news.ycombinator.com/item?id=51097445

Per chi costruisce: impronta digitale del dispositivo (device fingerprinting) come tecnica antifrode; compromesso tra antifrode e privacy; telemetria in client desktop che eseguono agenti; chi integra Claude Desktop in azienda deve sapere che Team/Enterprise/API erano esclusi, ma account personali su computer aziendali no; obbligo di trasparenza (GDPR) per chi raccoglie dati dei dispositivi nelle proprie app.

Pagine fuori lista usate: support.claude.com (linkata da the-decoder.com, in lista).

### B. Senior SWE-bench: i modelli di codice con istruzioni vaghe
Fonte primaria: paper arXiv https://arxiv.org/abs/2612.35119 (arxiv.org è in lista). Sottomesso il 21 dicembre 2026; indicato come accettato a ICLR 2027. Indipendente: The Decoder https://the-decoder.com/vague-prompts-are-holding-your-ai-coding-agent-back-new-benchmark-shows/ (28 dicembre).
- Idea (abstract): i benchmark di codice popolari trattano gli agenti come ingegneri junior, con istruzioni dettagliate e solo correttezza del comportamento; Senior SWE-bench usa compiti vaghi, da ingegnere senior (nuove funzionalità da user story e diagnosi di bug), con istruzioni lunghe in media il 26 per cento della mediana di SWE-Bench Pro.
- Valutazione (abstract): un agente di verifica che scrive test su misura per ogni soluzione e un "giudice del gusto" (taste judge) che valuta qualità del codice e aderenza alle convenzioni del progetto.
- Numeri (abstract): 100 compiti (50 pubblici, 50 tenuti riservati contro la contaminazione), 46 configurazioni di agenti di frontiera. Miglior punteggio di correttezza 60,7 per cento (media su 3 esecuzioni); miglior punteggio complessivo, includendo la qualità, 34,6 per cento. Le classifiche di correttezza e di qualità spesso divergono.
- Dal Decoder (riporta i dati del paper; il Decoder parla di 95 compiti, l'abstract dice 100: usare 100 dell'abstract): aggiungendo suggerimenti di progettazione e diagnosi la correttezza sale in media di 24,6 punti percentuali, la qualità solo di 2,3 (5 modelli, 30 compiti). Dal livello di ragionamento più basso al più alto la correttezza sale di 11,6 punti e la qualità scende di 0,9. Miglior punteggio complessivo: Claude Fable 5 (34,6 per cento); il migliore per correttezza: Claude Opus 5 con ragionamento "xhigh" (60,7 per cento). Contando solo i compiti risolti in tre esecuzioni consecutive il massimo scende al 23,3 per cento. Costo di Fable 5 circa 3,80 dollari per compito in token di output.
- Limiti dichiarati (Decoder): i giudici di qualità sono modelli Claude Sonnet 4.6 e GPT-5.4, con possibili bias condivisi; quattro ingegneri hanno verificato a mano 119 modifiche come controllo; il benchmark non misura fare domande di chiarimento, rivedere il codice dei colleghi, lavorare su più sessioni.
- Nota: il paper è un lavoro accademico; il progetto ha una pagina su senior-swe-bench.snorkel.ai (non letta).
- Esempio per chi costruisce: un agente di coding in azienda che riceve ticket vaghi; misurare oltre ai test anche la qualità; scrivere ticket più precisi dà un salto di correttezza molto più grande che alzare il ragionamento.

### C. Google: furto di codice di due modelli Gemini
Fonte primaria: blog Google del 29 dicembre https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/ (blog.google, in lista). Indipendente: The Decoder https://the-decoder.com/hacker-steals-code-from-two-of-googles-gemini-ai-models/ (riporta il comunicato Google, nessuna conferma di terzi).
- Dichiarato da Google: accesso esterno non autorizzato a un ambiente cloud di test autonomo che ospita modelli Gemini, il 24 e 25 dicembre 2026; l'attaccante ha sfruttato una vulnerabilità legata a una credenziale di un dipendente; ha ottenuto copie del codice di versioni di due modelli: Gemini 4 Hydrogen e Gemini 4 Carbon.
- Google: nessun segno di manomissione dei modelli o di complicità interna; nessun accesso a dati di clienti, utenti o di addestramento; nessuna indicazione che altri modelli, inclusi quelli non rilasciati, siano stati toccati; prodotti e operazioni regolari; collabora con le forze dell'ordine.
- Google dice di aver visto molti tentativi, in tutto il settore, di accedere, distillare o rubare il codice dei modelli; contromisure citate: rilevamento automatico, campionamento anti-distillazione, blocco rapido degli account, controlli del Secure AI Framework (SAIF); chiede difesa collettiva (condivisione di intelligence sulle minacce).
- Il comunicato non descrive la vulnerabilità, come la credenziale sia stata compromessa, né chi sia l'attaccante. Il Decoder nota che Google parla solo di "codice" e non dice se siano stati presi i pesi.
- Per chi costruisce: la credenziale di un dipendente come punto d'ingresso; ambienti di test e staging con accesso a modelli valgono quanto la produzione; credenziali a breve durata e revocabili (collegamento con la notizia AWS AgentCore nella rassegna); la distillazione, cioè addestrare un modello copiando le risposte di un altro, è un rischio per chi offre API.

## 4. Rassegna
1. Langlands con AI: un autore anonimo ha pubblicato su GitHub una proposta di dimostrazione assistita da AI di una parte del programma di Langlands, circa 18 milioni di righe di codice e quasi 100 gigabyte di dati; non verificata; un matematico del MIT (Andrew Sutherland) la sta controllando con AI e finora non ha trovato errori. https://the-decoder.com/someone-may-have-proved-part-of-the-grand-unified-theory-of-mathematics-with-ai/ (repository: https://github.com/constantterm/gln/). L'identità dell'autore è solo speculazione: non nominarla.
2. Microsoft, agenti di codice senza capo (SMAT): ogni agente può reclutare un compagno quando vede una lacuna; con GPT-6.2 Sol le squadre flessibili hanno superato in media il 73 per cento dei test contro il 64 per cento delle squadre fisse (secondo la ricerca Microsoft riportata dal Decoder; articolo a pagamento, dettagli non verificati). https://the-decoder.com/ai-coding-agents-work-better-and-cheaper-when-you-fire-their-boss-microsoft-tests-suggest/
3. OpenAI Codex Cloud, anteprime di app iPhone e iPad nel browser: funzionano su desktop e iPhone con ChatGPT Plus, Pro e Business, senza configurare Xcode; nessuna anteprima per Android né Apple Watch; serve comunque un Mac. https://the-decoder.com/openais-codex-cloud-brings-live-previews-of-iphone-and-ipad-apps-to-your-browser/
4. AWS, Bedrock Managed Agents per OpenAI (anteprima): esegue il ciclo agente di Codex come capacità gestita su Amazon Bedrock; inferenza e stato di sessione restano su Bedrock, l'esecuzione degli strumenti su calcolo che controlli tu (dal sommario del blog AWS; corpo dell'articolo non letto). https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/
5. AWS AgentCore, identità di macchina per agenti di coding senza umano: ogni agente riceve un'identità di macchina a breve durata e revocabile, con accesso governato ai modelli tramite il gateway di AgentCore (dal sommario). https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/
6. Controlli sull'export di chip: Trump dichiara che non firmerà la legge che limita l'accesso della Cina ai chip AI avanzati, ma la lascerà diventare legge; la definisce "misguided" (sbagliata); riportato prima da CNBC secondo The Verge. https://www.theverge.com/ai-artificial-intelligence/1062867/trump-export-controls-modernization-act (solo sommario del feed).
7. OpenAI: secondo il Financial Times (riportato dal Decoder) dice ai dipendenti di dare priorità a ricavi ed efficienza rispetto alla crescita degli utenti, con quotazione in borsa prevista nel primo semestre 2027; il presidente Greg Brockman chiede di usare meglio la potenza di calcolo. https://the-decoder.com/openai-prioritizes-revenue-and-efficiency-over-user-growth-ahead-of-its-planned-ipo/
8. Sony PlayStation: potrebbe aver usato per mesi dati personali raccolti automaticamente dagli account per addestrare i propri sistemi AI, informando gli utenti solo la settimana scorsa (The Verge; sommario del feed). https://www.theverge.com/games/1063188/sony-playstation-policy-update-ai-training

## 5. Escluse
- Rottura di Mistral con credenziali da ruotare (Vibe Sandbox): solo su BleepingComputer, fuori lista e linkato solo da Hacker News (segnale, non fonte): non verificabile.
- Marlin-4B (modello di 2,6 GB, GitHub, 485 punti su HN): affermazioni di benchmark non verificate né da fonti in lista né dalla pagina; scartata.
- Meta, Alexandr Wang registrazione privata (Verge, TechCrunch): pettegolezzo, nessun impatto per chi costruisce.
- Geoffrey Hinton e il divieto dei pesi aperti: solo su The Next Web via HN, fuori lista.
- Recap di Google di fine anno e aggiornamenti di dicembre: riepilogo di cose già coperte nelle puntate precedenti.
- Responsabilità degli utenti per gli agenti (Harvard, Stanford, MIT): articolo a pagamento, dettagli non verificabili.
- Simon Willison "Jarvis" (controllo vocale di Bambu Studio con OpenAI Skydive): aneddoto d'uso, il prodotto non è descritto.
- Amazon Health AI (Rein Security), notizia contestata dall'azienda: dettagli insufficienti.
