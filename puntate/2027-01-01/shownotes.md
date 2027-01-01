# Il punto sull'AI — venerdì 1 gennaio 2027

## Riassunto
Due modelli chiudono l'anno: Grok 5 di SpaceX Super Intelligence, con numeri in parte misurati da terzi e in parte dichiarati dall'azienda, e River-1-Base, un modello a pesi aperti da 2,66 trilioni di parametri ma ancora grezzo. Poi l'accusa, riportata dal New York Times, di aver addestrato Grok sulle risposte di Claude. In rassegna: il furto di codice di Gemini, la crittografia post-quantistica, Qwen Image 3.5 e altro.

## Approfondimenti

### Grok 5
- [Simon Willison: Grok 5 e River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/)
- [Latent Space: Grok 5 e le classifiche](https://latent.space/p/ainews-grok-5/)
- [xAI: indice delle notizie](https://x.ai/news)

### River-1-Base
- [Scheda del modello su Hugging Face](https://huggingface.co/riverai-org/River-1-Base)
- [Simon Willison: Grok 5 e River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/)

### SpaceX, Grok e la distillazione
- [The Decoder: SpaceXSI avrebbe addestrato Grok sulle risposte di Claude](https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/)
- [Latent Space: Grok 5 e l'obiezione di SemiAnalysis](https://latent.space/p/ainews-grok-5/)
- [Google: accesso non autorizzato a un ambiente di test](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

## Rassegna
- [Gemini: il codice rubato è «materiale» per Alphabet](https://the-decoder.com/alphabet-calls-the-gemini-code-theft-material-but-wont-say-whether-model-weights-were-stolen-too/)
- [Anthropic e la sicurezza secondo Amodei](https://the-decoder.com/anthropic-fends-off-hackers-as-ceo-dario-amodei-pledges-to-make-security-its-top-priority/)
- [Crittografia post-quantistica: gli algoritmi da sostituire per primi](https://the-decoder.com/washingtons-latest-encryption-warning-names-the-algorithms-companies-should-replace-first/)
- [Qwen-Image-3.5 di Alibaba](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/)
- [SeedWorld di ByteDance](https://the-decoder.com/bytedance-launches-seedworld-a-programmable-world-model-for-creating-interactive-4d-worlds/)
- [Claude Desktop e il tracker Sift: affermazioni di terzi, non verificate](https://github.com/DavidBellamy/claude-sift-beacon-evidence)
- [NEJM AI e la revisione con controlli AI](https://the-decoder.com/medical-journal-nejm-ai-makes-ai-checks-a-standard-part-of-peer-review/)
- [Corea del Sud e gli agenti AI al telefono](https://the-decoder.com/when-ai-agents-call-south-korea-says-its-ok-to-hang-up/)

## Glossario
- Parametri: i numeri regolabili che il modello impara durante l'addestramento.
- Token: un pezzetto di testo, circa una parola o meno.
- Finestra di contesto: quanto testo il modello può tenere sotto gli occhi in una volta.
- Benchmark: test standard, uguale per tutti i modelli.
- Transformer: l'architettura alla base di quasi tutti i modelli di linguaggio.
- Looped transformer: i cui strati vengono riusati più volte.
- GPU: il chip da calcolo usato per addestrare i modelli.
- Cache del prompt: memoria temporanea che rende molto meno caro ripetere lo stesso testo.
- Pesi aperti: i numeri del modello sono pubblici e scaricabili.
- Modello base: sa solo continuare un testo, non rispondere in chat.
- Fine-tuning: addestramento aggiuntivo per adattare un modello a un compito.
- Mixture of Experts (MoE): modello con molti esperti, di cui ne lavorano solo pochi per ogni token.
- Attenzione locale: il modello guarda solo le parole vicine.
- Distillazione: addestrare un modello sulle risposte di un altro.
- Classificatore: piccolo modello che riconosce richieste sospette.
