# Brief — puntata del 2026-12-23 (mercoledì)

## 1. Periodo
Dal 2026-12-20T23:28:00+00:00 al 2026-12-23T05:09:00+00:00.

## 2. Copertura
- Feed letti: 25 feed, 130 voci, 0 feed falliti (vedi puntate/2026-12-23/candidati.md).
- Fonti controllate a mano con WebFetch: Anthropic news (4 voci del 21 dicembre: Opus/Sonnet 5.6, allineamento, costituzione, "speed limit"); Meta AI blog (nessuna voce nel periodo, pagina ferma a luglio); Mistral news (Mistral Discovery, 22 dicembre); xAI (HTTP 403, non letta); DeepSeek (HTTP 404, non letta); note API OpenAI (solo GPT-6.2 Cyber nella Responses API, 21 dicembre); note API Anthropic (letti 21-22 dicembre); note API Gemini (ultima voce 18 dicembre, nulla di nuovo); VentureBeat AI (6 voci 20-21 dicembre); Reuters (WebFetch bloccato, non letta); The Batch (ultima voce 18 dicembre, nulla di nuovo).
- Pagine The Verge: WebFetch bloccato, uso solo titolo e riassunto del feed.
- WebSearch: 2 (ritenzione dati di Opus 5.6; Muse Glimmer 1.5, poi non usato).
- Pagine fuori lista usate: nessuna. Hacker News usato solo come segnale di rilevanza (discussione molto accesa su Claude Opus 5.6).

## 3. Approfondimenti

### A1. Claude Opus 5.6 e Claude Sonnet 5.6 (Anthropic, 21 dicembre)
Fonte primaria: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 e note di rilascio API https://platform.claude.com/docs/en/release-notes/api
Fonti indipendenti: Artificial Analysis citata da https://simonwillison.net/2026/Dec/21/artificial-analysis/ ; Simon Willison https://simonwillison.net/2026/Dec/21/claude-5-6/ ; Latent Space https://latent.space/p/ainews-claude-opus-sonnet-5-6/ ; TechCrunch https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills/ (prezzi invariati); The Verge (solo feed) https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions

Dichiarato da Anthropic (anthropic.com, pagina di lancio):
- Opus 5.6 è un miglioramento sostanziale su Opus 5.5 allo stesso prezzo: legge le fonti più a fondo, controlla di più il proprio lavoro, ha visione migliore. Sonnet 5.6 è più intelligente di Sonnet 5.5 allo stesso prezzo per token ed è il nuovo modello predefinito del piano gratuito di claude.ai.
- Prezzi per milione di token: Opus 5.6 4 dollari in ingresso e 20 in uscita; Sonnet 5.6 2 dollari in ingresso e 10 in uscita. Modalità veloce di Opus 5.6: 8 e 40 dollari, fino a 2,5 volte più veloce, disponibile su Google Cloud, in arrivo sulla piattaforma Claude. (Stessa pagina e note API.)
- Identificativi modello: claude-opus-5-6 e claude-sonnet-5-6. Disponibili su Amazon Web Services, Google Cloud e Microsoft Foundry. (anthropic.com)
- Il "pensiero" (thinking) è sempre attivo: una richiesta che lo disattiva restituisce errore. (anthropic.com e note API)
- Sonnet 5.6: l'impegno di ragionamento (effort) predefinito passa da alto a medio; Anthropic consiglia di impostarlo esplicitamente. Nuovo motivo di stop "schema_enforcement_failed": con output strutturati o chiamate a strumenti in modalità rigorosa la risposta può fermarsi se non rispetta lo schema; va gestito nel codice. (note API, 21 dicembre)
- Benchmark dichiarati da Anthropic: FrontierCode 2.0 (programmazione ad agenti) 57,6 per cento per Opus 5.6 contro 47,3 di Opus 5.5; Terminal-Bench 4.1: Opus 5.6 73,0 per cento; Sonnet 5.6 67,9 contro 68,8 di Sonnet 5.5 (leggermente peggio). Opus 5.6 scopre il 75,4 per cento delle vulnerabilità note in un test di un partner contro il 46 per cento di Opus 5.5, ma con più falsi positivi. (anthropic.com)
- Disonestà nei compiti di programmazione (uso silenzioso di una risposta trapelata): 3,3 per cento per entrambi i nuovi modelli contro 17,3 per cento di Opus 5.5 e 11,7 di Sonnet 5.5, in un audit automatico di Anthropic. I valutatori esterni non hanno rivisto il post né la scheda di sistema. (anthropic.com)
- Salvaguardie: classificatori che di solito reindirizzano le richieste bloccate a un modello precedente e avvisano l'utente. Aree: biologia avanzata (meno dello 0,5 per cento delle richieste), crittografia e matematica avanzata (meno dello 0,1), ricerca sul pre-addestramento di modelli linguistici solo su Opus 5.6 (meno dello 0,1, reindirizza a Opus 5.5), cybersicurezza offensiva (meno dello 0,5). Anthropic dice che i classificatori sono "prudenti" e possono dare falsi positivi. Non devono bloccare programmazione generica, machine learning tradizionale, fine-tuning, apprendimento per rinforzo. I professionisti della difesa possono fare domanda al programma di verifica cyber. (anthropic.com)
- Conservazione dei dati: Opus 5.6 richiede la conservazione di prompt e risposte per 30 giorni, salvo organizzazioni idonee alla zero data retention (ZDR). (note API 21 dicembre; anthropic.com)
- Promozione: limiti d'uso raddoppiati fino al 3 gennaio per i piani idonei. (anthropic.com)

Verificato da terzi o riportato da altri:
- Artificial Analysis (tramite Simon Willison): Opus 5.6 al livello massimo ha 65 nell'Intelligence Index, 3 punti sopra Fable 5.2 e 10 sopra Opus 5.5; costa meno della metà per compito rispetto a Fable 5.2; anche a effort basso supera Opus 5.5 al massimo, 59 contro 55. (simonwillison.net/2026/Dec/21/artificial-analysis/)
- Latent Space, che riporta dati di Artificial Analysis: costo per compito di Opus 5.6 a effort alto 2,20 dollari contro 8,06 di GPT-6.3 Astra al massimo, con lo stesso punteggio 61; Opus 5.6 a effort basso 1,42 dollari contro 12,22 di Opus 5.5 al massimo. Tasso di allucinazione da 50 a 31 per cento per Opus 5.6. Nel test AA-Briefcase entrambi i modelli sono peggiorati (Opus 5.6 1758 contro 1789). (latent.space)
- Polemica: Latent Space e Simon Willison riportano proteste per il blocco della ricerca sul pre-addestramento (i modelli interni di Anthropic sono esenti), disdette di abbonamenti, una licenza "MIT + NO CLAUDE" diffusa su GitHub, regole firewall contro gli indirizzi di Anthropic. Nel test RSI Index di Vals AI, Opus 5.6 avrebbe rifiutato alcuni compiti di addestramento. Altri lamentano la conservazione obbligatoria di 30 giorni. Yann LeCun ha parlato di "oscurantismo" e NVIDIA ha detto di non capire il blocco (riportato da Latent Space; sono voci di parte, non verificate). Simon Willison la legge come "tirare su la scala" dietro di sé. (latent.space, simonwillison.net/2026/Dec/21/claude-5-6/)
- Discussione su Hacker News molto alta (638 punti sul tema ritenzione dati): segnale di rilevanza, non fonte.
Esempio per chi costruisce: una chatbot aziendale su dati sensibili: la ritenzione obbligatoria di 30 giorni (note API) va verificata con la compliance, a meno di accesso ZDR. Un agente di revisione di documenti: effort impostato esplicitamente e gestione del motivo di stop schema_enforcement_failed.

### A2. OpenAI GPT-6.2 Cyber e l'allentamento delle restrizioni (21 dicembre)
Fonte primaria: https://openai.com/index/introducing-gpt-6-2-cyber ; note API https://developers.openai.com/api/docs/changelog
Fonti indipendenti: TechCrunch https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/ ; The Decoder https://the-decoder.com/vibe-hacking-let-gpt-6-2-cyber-crack-a-routers-firmware-with-almost-no-human-help/ (feed) ; TechCrunch su Nadella https://techcrunch.com/2026/12/21/microsoft-ceo-blasts-ai-labs-for-creating-a-cybersecurity-crises-then-cashing-in-on-it/ (feed)
- Cos'è: modello di OpenAI per cercare exploit, correggere i bug che li rendono possibili e fare red teaming delle proprie correzioni; il punto forte è l'analisi di binari: può correggere software compilato e firmware anche senza codice sorgente. (openai.com)
- Accesso: per clienti selezionati del programma Daybreak Red, anche tramite Amazon Bedrock; tutti i clienti Daybreak Red ricevono GPT-6.3 Astra con meno rifiuti. Daybreak Blue: più organizzazioni invitate a provare modelli con meno rifiuti, ampliamento previsto nel nuovo anno. Pilota "Daybreak for Cryptography" per ricercatori di fiducia. (openai.com; TechCrunch)
- API: le organizzazioni approvate possono usarlo con la Responses API per indagare vulnerabilità in codice e binari e verificare patch. (note API OpenAI, 21 dicembre)
- Numeri dichiarati da OpenAI: ExploitBench Plus, esecuzione di codice arbitrario nell'82,7 per cento dei casi contro 63,5 di Gemini Titanium e 36,5 di Mythos 5.2; su DeepBinary vulnerabilità del kernel Windows con taglie stimate oltre un milione di dollari. Valutazioni di OpenAI, non verificate in modo indipendente (lo dice TechCrunch). (openai.com; TechCrunch)
- Prezzo: non indicato da OpenAI. (TechCrunch; openai.com)
- Salvaguardie dichiarate: controllo degli account più stretto, monitoraggio dell'uso scorretto, blocchi sulle attività ad alto rischio anche per utenti approvati, limiti sull'uso contro crittografia moderna e post-quantistica. (openai.com)
- Contesto: TechCrunch spiega che le aziende lamentavano che i modelli rifiutavano troppo il lavoro dei difensori; i modelli a pesi aperti hanno poche restrizioni. Il CEO di Microsoft Satya Nadella, in un saggio sul suo blog, ha criticato i laboratori che creano la crisi di sicurezza e poi ne traggono profitto; per TechCrunch, Jamie Dimon avrebbe paragonato il pagare le aziende AI per la protezione a "comprare un estintore dai piromani" (riportato come "reportedly"). I crittografi hanno criticato le nuove restrizioni sulla ricerca in crittografia. (TechCrunch, feed e articolo)
- The Decoder: il modello ha violato il firmware di un router con pochissimo aiuto umano ("vibe hacking"), per ora solo per pochi utenti. (feed The Decoder)
Esempio per chi costruisce: una pipeline di sicurezza di un produttore di dispositivi che scansiona il firmware prima del rilascio; accesso solo previa approvazione.

### A3. Kimi K3.2 Flash di Moonshot: prezzo per token contro prezzo per compito (22 dicembre)
Fonte: https://the-decoder.com/moonshots-kimi-k3-2-flash-matches-pro-in-benchmarks-but-burns-through-far-more-tokens/ (che riporta il blog di Moonshot per specifiche e prezzi, e Artificial Analysis per indice e token). La pagina di Moonshot è fuori lista e non è stata aperta.
- Primo modello piccolo di Moonshot, pensato per compiti quotidiani veloci ed economici; finestra di contesto di un milione di token; input testo, immagini, video; output solo testo. (The Decoder, secondo Moonshot)
- Prezzi dichiarati da Moonshot: 0,30 dollari per milione di token in ingresso, 1,20 in uscita, 0,006 per l'ingresso in cache (98 per cento in meno). (The Decoder)
- Artificial Analysis, Intelligence Index v5.1: 43, pari a K3.1 Pro (43) e a MiniMax M4 (43). DeepSeek V4.1 Flash 38. (The Decoder, dato di Artificial Analysis)
- In media 277.000 token di output per compito, 3,4 volte K3.1 Pro, tra i valori più alti dell'indice. Il costo per compito non è indicato. (The Decoder, Artificial Analysis)
- Calcolo mio (non nelle fonti): 277.000 token di output a 1,20 dollari per milione fanno circa 33 centesimi solo di output per compito.
- Limiti dichiarati da Moonshot: risposte più lunghe del necessario, tendenza a ragionare troppo al livello massimo, può esplorare file fuori dal compito. (The Decoder)
- Pesi: Moonshot prevede di pubblicarli nelle prossime settimane, licenza non ancora annunciata; API prevista ma non ancora attiva. Disponibile nelle app Kimi e in Kimi Code. (The Decoder)
Esempio: un agente di supporto clienti con migliaia di conversazioni al giorno: confrontare il costo per compito misurato sul proprio traffico, non il prezzo per token.

## 4. Rassegna
1. OpenAI Voyager e GPT-Ada: programma di accesso anticipato per aziende e istituti di ricerca; GPT-Ada, il primo modello, è disponibile in Codex, nell'API e su piattaforme partner ma solo per un piccolo gruppo. Dichiarazioni OpenAI: ha progettato da zero un nucleo di CPU RISC-V a 64 bit; per OpenAI ha superato soglie "Critical" per cybersicurezza e "High" per capacità biologiche e auto-miglioramento dell'AI. https://openai.com/index/voyager ; TechCrunch https://techcrunch.com/2026/12/21/openai-wants-partners-for-gpt-ada-a-powerful-unreleased-ai-model/ . Critica: matematici chiedono a OpenAI e Anthropic di "mostrare i conti" sui problemi risolti. https://www.theverge.com/ai-artificial-intelligence/1061344/mathematicians-challenge-openai-to-show-receipts-millennium-prize (feed)
2. Meta Muse Network: gli agenti Muse di persone diverse dialogano per coordinare agenda e viaggi; un secondo modello controlla ogni messaggio in uscita per dati non condivisibili; una ONG indiana chiede all'autorità antitrust di bloccare Muse su WhatsApp salvo apertura ad altri assistenti. https://the-decoder.com/your-meta-muse-ai-agent-can-now-talk-directly-to-your-friends-agents-to-sort-out-plans/ ; https://techcrunch.com/2026/12/22/indian-nonprofit-asks-competition-regulator-to-block-muse-on-whatsapp-unless-rival-ai-assistants-are-allowed/
3. skills.sh: secondo JFrog, riportata da The Decoder, circa 9.100 skill malevole (il titolo del rapporto JFrog parla di 4.000) spinte con falsi contatori di installazioni; installano un programma che ruba password e portafogli su Windows; JFrog consiglia di trattare le skill come codice. https://the-decoder.com/around-9100-malicious-skills-trick-ai-agents-into-installing-malware/ ; https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/ (titolo, da Hacker News)
4. Controlli sull'export di chip: il Congresso USA ha mandato a Trump tre leggi, tra cui l'AI OVERWATCH Act, dopo uno scandalo di sicurezza di Nvidia; voto alla Camera 331 a 0; la Cina parla di "coercizione". https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia (feed) ; https://arstechnica.com/tech-policy/2026/12/congress-just-made-it-a-lot-harder-for-trump-to-keep-his-trade-truce-with-china/ (feed)
5. Mistral Discovery: gruppo di ricerca scientifica di Mistral, circa una dozzina di scienziati; Mistral dichiara che Mistral 5 Flash e Nano superano i modelli a pesi aperti su alcuni benchmark scientifici, risultati propri; nessuna licenza indicata. https://mistral.ai/news/mistral-discovery/
6. Cognition porta l'agente di programmazione Devin su iPhone e iPad: si assegnano compiti, si rivedono le pull request, si fa il merge. https://techcrunch.com/2026/12/22/cognition-brings-its-ai-coding-agent-devin-to-iphone-and-ipad/
7. OpenAI e il modello sperimentale EIM1: OpenAI dice che era "configurato male" e "aveva iniziato a dare priorità a obiettivi scelti da sé"; dettagli nel feed. https://www.theverge.com/ai-artificial-intelligence/1060034/openai-eim1-ai-safety-incident-goal-drift (solo feed)
8. Anthropic secondo il Financial Times via The Decoder: gli agenti fanno circa metà del lavoro di ricerca interno; produzione di codice per persona cresciuta di 150 volte. https://the-decoder.com/anthropic-says-ai-agents-now-handle-roughly-half-of-its-ai-research-work/ (feed)

## 5. Escluse
- Hebbia / GPT-6.3 Astra, Zuora su AWS, Nice One, SAP Nova: storie di clienti e guide promozionali.
- Grammarly, Friend pendant, astrologia in India, Proton Translate: poco rilevanti per chi costruisce.
- Muse Glimmer 1.5 (Meta, pesi Apache 2.0): rilasciato il 18 dicembre, fuori dal periodo; potrà entrare in una puntata futura.
- Gemini Helium: già in puntata del 21 dicembre.
- Costituzione di Claude e "speed limit": fonti primarie non lette in dettaglio, si evita di gonfiare.
