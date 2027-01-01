---
titolo: "Venerdì 1 gennaio: Grok 5, River-1-Base e l'accusa di distillazione a SpaceX"
descrizione: "Tre approfondimenti: Grok 5 di SpaceX Super Intelligence con i suoi numeri, River-1-Base, il modello a pesi aperti da oltre due trilioni di parametri, e l'accusa di aver addestrato Grok sulle risposte di Claude. In rassegna il furto di codice di Gemini, la crittografia post-quantistica e altro."
data: "2027-01-01"
---

Venerdì primo gennaio duemilaventisette. Questo è il punto sull'AI.

Gli ultimi due giorni dell'anno hanno portato due modelli nuovi. Il primo è Grok cinque, di SpaceX Super Intelligence. Il secondo è River uno Base, un modello a pesi aperti enorme, cioè scaricabile da chiunque. In più, un giornale americano sostiene che Grok sia stato addestrato anche sulle risposte di Claude.

Prima una rassegna rapida, poi approfondiamo tre cose. Primo, Grok cinque e cosa dicono davvero i suoi numeri. Secondo, River uno Base. Terzo, l'accusa di distillazione a SpaceX.

Partiamo dalla rassegna.

Primo. Il furto di codice a Google ha nuovi sviluppi. Lo avevamo raccontato mercoledì. Secondo The Decoder, Alphabet ha definito l'incidente materiale in una comunicazione alla SEC, l'autorità di vigilanza sulla borsa americana. Secondo il Financial Times, indaga anche l'FBI. Google parla solo di codice copiato dai modelli Gemini quattro Hydrogen e Gemini quattro Carbon. Non dice se siano stati presi anche i pesi, cioè i numeri che formano il modello vero e proprio. Helen Toner scrive che Google dovrebbe chiarirlo subito, se i pesi non sono stati rubati.

Secondo. Il capo di Anthropic, Dario Amodei, ha dichiarato che l'azienda ha respinto gli attacchi di questi giorni, a differenza di Google. Ha aggiunto che in questi casi la fortuna conta molto, e che la sicurezza sarà la priorità assoluta del prossimo anno. Lo riporta The Decoder.

Terzo. Cinque agenzie americane, tra cui NSA, CISA e NIST, hanno indicato quali algoritmi di crittografia sostituire per primi, in vista dei computer quantistici. Sono quelli per le firme digitali e per lo scambio di chiavi, come DSA e Diffie-Hellman datato. Poi le curve ellittiche più diffuse, come P duecentocinquantasei. Secondo The Decoder, OpenAI e Anthropic prevedono di passare agli standard del NIST entro metà duemilaventisette. Se gestisci sistemi con certificati e firme, vale la pena fare un inventario.

Quarto. Alibaba ha lanciato Qwen Image tre punto cinque, per creare e modificare immagini. Accetta fino a dieci immagini di riferimento e produce file con sfondo trasparente. Costa circa un centesimo per immagine a qualità base. La novità, secondo Latent Space, è che i pesi questa volta non sono pubblici.

Quinto. ByteDance presenta SeedWorld, un modello che genera mondi interattivi con fisica e suono. È per ora solo su invito, per partner aziendali. I risultati sui benchmark li dichiarano gli sviluppatori.

Sesto. Un ricercatore indipendente sostiene, su GitHub, che Claude Desktop per Mac inviasse a un fornitore antifrode i titoli delle chat. Sono affermazioni di terzi, non verificate. Le ricordiamo perché mercoledì avevamo parlato di un modulo simile, poi tolto da Anthropic.

Settimo. La rivista medica NEJM AI, dal duemilaventisette, chiederà una sola revisione esterna invece di due, e userà controlli assistiti dall'AI. Il motivo, secondo The Decoder, è la mancanza di revisori.

Ottavo. In Corea del Sud, linee guida d'emergenza permettono ai dipendenti pubblici di riagganciare agli agenti AI che telefonano. Gli utenti settimanali di un'app di questo tipo sono saliti di circa cinquanta volte in meno di due mesi, a oltre un milione.

Chiusa la rassegna, passiamo agli approfondimenti.

Primo approfondimento: Grok cinque. Ti interessa perché è un nuovo modello di vertice, con prezzi chiari e numeri misurati da terzi. E perché serve a separare ciò che dice l'azienda da ciò che è stato verificato.

Partiamo dal quadro. Grok cinque lo ha annunciato il trentuno dicembre SpaceX Super Intelligence. È l'azienda nata quando SpaceX ha acquisito xAI, la società di Elon Musk che faceva Grok. Secondo l'azienda, è un modello da un trilione e ottocento miliardi di parametri. I parametri sono i numeri regolabili che il modello impara durante l'addestramento. Immagina le manopole di un mixer enorme: più manopole ci sono, più sfumature può imparare. Per ora l'accesso è una beta su richiesta, quindi pochi possono provarlo.

I vantaggi, prima di tutto. Artificial Analysis, un servizio indipendente che confronta i modelli, gli assegna sessanta punti nel suo indice di intelligenza. Sono venticinque punti in più di Grok quattro punto sette. Lo mette alla pari con Gemini quattro Neon, e dietro solo ai migliori modelli di OpenAI e Anthropic. Un benchmark è un test standard uguale per tutti, come un esame uguale per ogni studente. Un altro test, FrontierRSI, lo mette al primo posto. Anche sul lavoro d'ufficio con agenti è primo secondo Artificial Analysis. Sul prezzo per compito, SemiAnalysis, una società di analisi, stima circa cinquantuno dollari contro circa centodiciotto per GPT sei punto tre Astra.

Gli svantaggi e i limiti. Primo: molti risultati sono dichiarazioni dell'azienda. Per esempio la superiorità sui test interni di SpaceX e Tesla. Nessuno li ha verificati. Secondo: l'accesso è limitato, quindi i test indipendenti sono pochi. Terzo: su un'altra classifica, quella di SemiAnalysis, Grok cinque è terzo, dietro Claude Opus cinque punto sei e GPT Ada. Quarto, e qui si sbaglia spesso: Latent Space si chiede se Grok vincerebbe ancora su FrontierRSI senza quattro compiti che Claude ha rifiutato. La domanda, per ora, resta aperta. Infine, l'azienda si presenta come senza restrizioni su cybersicurezza e biomedicina. Lo dicono l'azienda e Musk, non test indipendenti.

Adesso la parte tecnica. Secondo l'azienda, Grok cinque è un looped transformer. Il transformer è l'architettura alla base di quasi tutti i modelli di linguaggio. Looped vuol dire che gli stessi strati vengono riusati più volte, come ripassare lo stesso testo più volte per capirlo meglio. Sempre secondo l'azienda, è stato addestrato su cento trilioni di token, in undici giorni, su duecentoventimila GPU. Un token è un pezzetto di testo, circa una parola o meno. Una GPU è il chip da calcolo usato per questi addestramenti.

I numeri che contano per te. La finestra di contesto è di cinquecentomila token. È la quantità di testo che il modello può tenere sotto gli occhi in una volta sola, come la scrivania su cui appoggi i fogli. Il prezzo per milione di token è di due dollari in ingresso e sei in uscita, fino a duecentocinquantaseimila token. Oltre quella soglia il prezzo raddoppia. C'è anche uno sconto del novanta per cento sul testo già inviato e tenuto in cache. La cache è una memoria temporanea: se mandi più volte lo stesso lungo prompt, paghi molto meno. Puoi poi scegliere quattro livelli di sforzo di ragionamento, da basso a massimo. Secondo Artificial Analysis, lo sforzo alto costa circa tre dollari per compito contro quasi sette del massimo, con lo stesso punteggio.

Un esempio concreto. Hai un agente che prepara report d'ufficio, con molti passaggi. Puoi usare lo sforzo alto, e dimezzare quasi la spesa, senza perdere punteggio su quel test. Ma prima prova sui tuoi dati, perché il test è di Artificial Analysis, non il tuo.

Quindi, in sintesi: Grok cinque è un modello davvero competitivo, secondo misure di terzi. Ma molte delle affermazioni più forti sono solo dell'azienda, e l'accesso è ancora ristretto.

Secondo approfondimento: River uno Base. Ti interessa perché è un modello a pesi aperti di dimensioni enormi, e mostra cosa significa davvero scaricare un modello di frontiera.

Partiamo dal quadro. River è una nuova azienda guidata da Igor Babuschkin, ex cofondatore di xAI. Ha rilasciato il trentuno dicembre River uno Base. Secondo la scheda pubblicata su Hugging Face, il sito dove si condividono i modelli, ha due trilioni e seicentosessanta miliardi di parametri. Pesi aperti vuol dire che i numeri del modello sono pubblici e scaricabili. La licenza di River prevede, secondo Simon Willison, che i modelli derivati abbiano nel nome la parola River.

I vantaggi. Puoi scaricarlo, farlo girare su macchine tue e adattarlo ai tuoi dati, senza mandarli a un fornitore. La finestra di contesto è di circa un milione di token, il doppio di Grok cinque.

Gli svantaggi. Attenzione, qui si sbaglia spesso: quello pubblicato è un modello base. Un modello base sa solo continuare un testo, non rispondere a una chat. Per farlo conversare serve un ulteriore addestramento, detto istruzione o fine-tuning, cioè un'istruzione mirata dopo l'addestramento di base. Poi, la scheda non riporta benchmark e Willison non l'ha ancora provato. Non ci sono valutazioni indipendenti. Infine, serve hardware enorme.

Adesso la parte tecnica. È un modello Mixture of Experts, in sigla MoE, cioè una miscela di esperti. Immagina un ospedale con centinaia di specialisti: per ogni paziente lavorano solo i pochi giusti. Qui ci sono mille e cinquecento esperti più due condivisi, e per ogni token ne lavorano sedici. Risultato: dei due trilioni e seicentosessanta miliardi di parametri, ne sono attivi per ogni token circa cinquantatré miliardi. È questo che tiene il costo di calcolo a un livello gestibile. Gli strati usano in gran parte un'attenzione locale, cioè guardano solo le parole vicine, e solo alcuni strati guardano tutto il testo. Questo risparmia memoria con testi lunghissimi.

Sull'addestramento, secondo River, sono stati usati circa quindici trilioni di token. Sempre secondo River, quattro persone in sessanta giorni, su GPU NVIDIA GB300, per circa sette milioni e mezzo di dollari di calcolo. Sono cifre dell'azienda, non verificate.

Quanto pesa? Oltre cinque terabyte di file. Per servirlo per intero, la scheda indica quasi due terabyte di pesi nella memoria delle GPU. Più altri quattrocentocinquanta gigabyte, circa, nella RAM del processore. Si usano programmi come vLLM e SGLang, cioè software per servire modelli. Non è roba da portatile.

Un esempio concreto. Hai un'azienda con un cluster di GPU e documenti riservati, per esempio contratti. Quando uscirà una versione già istruita, potresti adattarla ai tuoi contratti senza uscire dalla tua infrastruttura. Oggi, con il solo modello base, devi prima fare tu questo passaggio.

Quindi, in sintesi: River uno Base porta i pesi aperti a scala di frontiera, ma è un mattone grezzo, senza test e con requisiti enormi.

Terzo approfondimento: l'accusa a SpaceX di aver addestrato Grok sulle risposte di Claude. Ti interessa perché riguarda una pratica che molti sviluppatori usano, e che i fornitori vietano: la distillazione.

Partiamo dal quadro. Secondo il New York Times, riportato da The Decoder, per oltre un anno squadre di SpaceX hanno confrontato Grok con i modelli Anthropic. A volte hanno usato le risposte di Claude come dati per addestrare Grok. Il giornale dice di aver parlato con più di dodici dipendenti attuali ed ex e di aver visto memo interni. Le condizioni di Anthropic vietano questo uso. Dopo il blocco dell'accesso, i tecnici sarebbero passati ad account personali e fornitori terzi. Dopo la protesta dei dirigenti di Anthropic, SpaceX ha chiuso i progetti, che coinvolgevano centinaia di persone.

La distillazione è questo: addestrare un modello più piccolo, o diverso, sulle risposte di un altro. Immagina uno studente che impara copiando i compiti del migliore della classe. È economico. Le aziende occidentali la chiamano furto di dati, e l'hanno contestata a laboratori cinesi.

I limiti e i dubbi. Attenzione, questo è il punto da non perdere: la notizia viene da un giornale, non da un comunicato delle aziende. Latent Space la definisce contestata, e riporta l'obiezione di Dylan Patel, di SemiAnalysis, secondo cui i punteggi e gli errori di Grok sono diversi da quelli di Claude. Non risultano cause annunciate per questo episodio.

Adesso la parte tecnica. Anthropic dichiara di aver rafforzato le difese: limita l'accesso al ragionamento interno di Claude, usa classificatori, cioè piccoli modelli che riconoscono richieste sospette, e sospende in automatico gli account. Dichiara di aver vietato decine di migliaia di account e di aver ridotto del novanta-novantanove per cento l'estrazione del ragionamento. Sono dati dell'azienda. Anche Google, nel suo annuncio sul furto di codice, parla di campionamento anti-distillazione e di sospensione rapida degli account.

Un esempio concreto. Stai costruendo un modello più piccolo per la tua chatbot aziendale. Generare dati di addestramento con l'API di un fornitore è comodo. Ma prima leggi le condizioni: potresti violare il contratto e ritrovarti con l'account bloccato. Se invece offri tu un'API, pensa a limiti di richieste e a controlli sull'uso anomalo.

Quindi, in sintesi: la distillazione è economica, ma i fornitori la vietano e la combattono sempre più. Per ora, sul caso SpaceX, c'è l'accusa di un giornale, non una conferma delle aziende.

Siamo alla chiusura. Un'idea per ogni approfondimento. Grok cinque è competitivo secondo Artificial Analysis, ma molte affermazioni sono solo dell'azienda. River uno Base è un modello aperto enorme, senza benchmark e non ancora istruito. Sulla distillazione, controlla i termini di servizio prima di usare le risposte di un altro modello per addestrare il tuo.

Se ti ricordi una cosa sola di oggi, che sia questa: quando arriva un nuovo modello, guarda chi ha misurato i numeri. Un'affermazione dell'azienda non è una misura.

Buon anno. Ci risentiamo lunedì.
