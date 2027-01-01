---
titolo: "Mercoledì 30 dicembre: il modulo nascosto di Claude Desktop, Senior SWE-bench e il furto di codice di Gemini"
descrizione: "Tre approfondimenti: il modulo Umber Finch che Anthropic ha tolto da Claude Desktop, il benchmark Senior SWE-bench per agenti di codice con istruzioni vaghe, e il furto di codice di due modelli Gemini di Google. In rassegna anche Codex Cloud, Bedrock e i controlli sui chip."
data: "2026-12-30"
---

Mercoledì trenta dicembre. Questo è il punto sull'AI.

Oggi la notizia che ha agitato di più gli sviluppatori è una questione di fiducia. Anthropic ha tolto da Claude Desktop un modulo che raccoglieva in silenzio informazioni sui computer degli utenti. Poi c'è un benchmark che mette in crisi gli agenti di codice, e un furto di codice a Google. È un periodo corto, a cavallo di fine anno, con pochi modelli nuovi. Per questo lo spazio va a sicurezza e fiducia.

Prima una rassegna rapida, poi approfondiamo tre cose. Primo, il modulo nascosto di Claude Desktop. Secondo, Senior SWE-bench, il test per agenti di codice con istruzioni vaghe. Terzo, il furto di codice di due modelli Gemini.

Partiamo dalla rassegna.

Primo. Un autore anonimo ha pubblicato su GitHub una proposta di dimostrazione, assistita dall'intelligenza artificiale, di una parte del programma di Langlands, un grande progetto della matematica. Sono circa diciotto milioni di righe di codice e quasi cento gigabyte di dati. Lo riporta The Decoder. Attenzione: non è verificata. Un matematico del MIT la sta controllando con l'AI e finora non ha trovato errori, ma la revisione è in corso.

Secondo. Microsoft ha provato squadre di agenti di codice senza capo. Ogni agente può reclutare un compagno quando vede una lacuna. Secondo la ricerca, riportata dal Decoder, con GPT sei punto due Sol le squadre flessibili hanno superato in media il settantatré per cento dei test, contro il sessantaquattro per cento delle squadre fisse. L'articolo è a pagamento, quindi i dettagli restano limitati.

Terzo. OpenAI porta in Codex Cloud le anteprime di app per iPhone e iPad, direttamente nel browser. Funzionano con ChatGPT Plus, Pro e Business, senza configurare Xcode, ma serve comunque un Mac. Per Android e per Apple Watch non c'è anteprima.

Quarto. Amazon presenta in anteprima Bedrock Managed Agents per OpenAI. Esegue il ciclo di lavoro dell'agente Codex come servizio gestito. Secondo il blog di AWS, inferenza e stato della sessione restano su Bedrock, mentre gli strumenti girano su calcolo che controlli tu.

Quinto. Sempre AWS spiega come dare agli agenti di codice che lavorano senza un umano un'identità di macchina a breve durata, che si può revocare. È un tema che ritorna nel terzo approfondimento.

Sesto. Sui controlli all'esportazione di chip avanzati verso la Cina, Donald Trump dice che non firmerà la legge, ma la lascerà diventare legge. La definisce sbagliata. Lo riporta The Verge, citando la CNBC.

Settimo. Secondo il Financial Times, OpenAI chiede ai dipendenti di puntare su ricavi ed efficienza più che sulla crescita degli utenti. L'azienda punta a quotarsi in borsa nel primo semestre del duemilaventisette.

Ottavo. Sony avrebbe usato per mesi dati personali degli account PlayStation per addestrare i propri sistemi di AI. Gli utenti sono stati avvisati solo la settimana scorsa. Lo riporta The Verge.

Chiusa la rassegna, passiamo agli approfondimenti.

Primo approfondimento: il modulo nascosto di Claude Desktop. Ti interessa perché riguarda la fiducia in uno strumento che molti sviluppatori usano ogni giorno, e perché mostra un rischio di chi costruisce software con agenti.

Partiamo dal quadro. Anthropic ha tolto da Claude Desktop, l'applicazione per computer, un modulo chiamato Umber Finch. Era un test di prevenzione delle frodi. Secondo Anthropic è stato attivo dal quindici al ventisette dicembre, su meno del dieci per cento degli account Free, Pro, Max e Ultra. Non è girato su account Team, Enterprise e API, né su Claude Code da terminale. Ma attenzione: un account personale usato su un computer di lavoro può esserci finito dentro.

Lo scopo dichiarato è fermare chi crea account falsi in massa e li rivende a utenti bannati, o a persone in paesi dove Claude non è disponibile. Per riconoscerli, l'app raccoglieva l'impronta del dispositivo, in inglese device fingerprinting. Immagina di riconoscere una persona non dal nome, ma dall'insieme di tutte le sue caratteristiche: altezza, scarpe, voce, andatura. L'app faceva lo stesso con il computer, e metteva insieme informazioni su processore, memoria, scheda grafica, modello del disco, sistema operativo, antivirus, uso di una VPN, fuso orario, lingua e paese. Raccoglieva anche numeri di serie e la chiave pubblica del chip di sicurezza del computer, trasformati con un procedimento chiamato hash, che li rende illeggibili come una triturazione dei documenti, ma sempre uguali per lo stesso dispositivo.

Anthropic dichiara di non aver letto chat, documenti o testo digitato. Riconosce però che il codice era più ampio del necessario. Ha spento il test per tutti e sta cancellando i dati raccolti, salvo obblighi di legge. Un test simile esisteva anche nelle app per iPhone e Android, ora disattivato.

Veniamo ai vantaggi. Fermare gli account rivenduti è un obiettivo legittimo, e la raccolta, per quanto dichiara Anthropic, non toccava il contenuto delle conversazioni. Anthropic ha anche pubblicato una pagina che spiega cosa è stato raccolto e come aggiornare l'app.

Ora svantaggi e rischi. Il modulo non era stato dichiarato agli utenti. Lo ha scoperto un utente su X, analizzando la versione per Windows senza connessione. Secondo la sua analisi il modulo eseguiva centocinquantatré interrogazioni di sistema e produceva un rapporto di centotrentasei campi. Sempre secondo lui raccoglieva anche informazioni su tastiera e mouse. Questo punto è contestato: l'elenco di Anthropic non lo menziona. Un dipendente di Anthropic, Addy Osmani, ha scritto che quanto accaduto non era accettabile e che l'azienda rivedrà meglio gli aggiornamenti. Il sito Latent Space racconta una reazione forte degli sviluppatori, con tre delle prime quattro storie di Hacker News dedicate ad Anthropic. L'autore però nota che molte app per Windows raccolgono segnali simili, e che ogni singolo episodio, preso da solo, è forse una reazione eccessiva.

Adesso la parte tecnica. Per chi costruisce, la lezione è doppia. Primo: se la tua applicazione, per esempio un assistente desktop con agenti, raccoglie segnali sul dispositivo per l'antifrode, devi dichiararlo, limitarlo al necessario e trattarlo come dato personale. In Europa vale il regolamento sulla protezione dei dati, il GDPR. Secondo: se sei un'azienda che usa Claude Desktop, controlla le versioni. Nella sua pagina di supporto Anthropic elenca le versioni minime che rimuovono il codice, una per ciascun canale di aggiornamento. Su Linux, se hai installato con apt, serve aggiornare a mano. Un esempio concreto: un reparto IT che distribuisce Claude Desktop ai dipendenti dovrebbe verificare chi usa account personali sui computer aziendali, perché proprio quelli potevano essere inclusi.

Quindi, in sintesi: Anthropic ha tolto un modulo antifrode che raccoglieva dati del dispositivo senza dirlo. Resta una lezione per tutti: anche le misure antifrode vanno spiegate.

Secondo approfondimento: Senior SWE-bench. Ti interessa perché misura gli agenti di codice in condizioni più vicine a quelle reali: istruzioni vaghe, come quelle di un ticket scritto in fretta.

Partiamo dal quadro. SWE-bench è un benchmark, cioè un esame standard per i modelli di programmazione. Dà all'agente un problema reale di un progetto software e controlla se lo risolve. Il limite è che le istruzioni sono molto dettagliate, come per un programmatore junior. Senior SWE-bench, descritto in un articolo di ricerca su arXiv, cambia le regole: istruzioni lunghe in media un quarto di quelle di SWE-bench Pro, un altro esame di questo tipo, senza nomi di file né indizi sul bug.

Il test controlla due cose. La correttezza, con test scritti apposta per ogni soluzione. E la qualità del codice, giudicata da un gruppo di modelli che gli autori chiamano giudice del gusto. Cioè altri modelli leggono il codice e dicono se rispetta le convenzioni del progetto.

I numeri, dall'articolo. Sono cento compiti, cinquanta pubblici e cinquanta tenuti riservati, per evitare che i modelli li abbiano già visti. Su quarantasei configurazioni, il miglior punteggio di correttezza è il sessantuno per cento circa. Se conta anche la qualità, il migliore scende al trentacinque per cento, ed è Claude Fable cinque. Le due classifiche spesso non coincidono.

Vantaggi: finalmente un test che premia ciò che conta quando scrivi codice vero, non solo far passare i test. Svantaggi e limiti. I giudici di qualità sono a loro volta modelli, quindi possono avere gli stessi difetti. Gli autori hanno fatto controllare a mano centodiciannove modifiche da quattro ingegneri. E il test non misura cose come fare domande di chiarimento o lavorare su più sessioni.

Adesso la parte tecnica. Secondo il Decoder, che riporta i dati dell'articolo, dare all'agente suggerimenti su progettazione e diagnosi alza la correttezza di circa venticinque punti percentuali, ma la qualità solo di due punti. Alzare il livello di ragionamento, cioè quanto tempo il modello pensa prima di rispondere, migliora la correttezza di circa dodici punti, e la qualità scende leggermente. Se conti solo i compiti risolti in tre prove di fila, il massimo scende al ventitré per cento. Per Claude Fable cinque il Decoder riporta circa tre dollari e ottanta per compito, solo in token di output.

Per chi costruisce, un esempio concreto. Hai un agente di codice che riceve ticket dal tuo team. Questi dati dicono che scrivere ticket più precisi aiuta più che alzare il ragionamento, e che conviene misurare anche la qualità, non solo i test. Attenzione, qui si sbaglia spesso: un agente che passa i test non è per questo un agente che scrive buon codice.

Quindi, in sintesi: con istruzioni vaghe gli agenti più forti passano circa sei compiti su dieci, ma sulla qualità scendono a circa tre su dieci. Il punto debole è la qualità.

Terzo approfondimento: il furto di codice di due modelli Gemini. Ti interessa perché mostra come entra un attaccante: da una credenziale in un ambiente di test.

Partiamo dal quadro. Google ha comunicato il ventinove dicembre che un attaccante esterno è entrato in un ambiente cloud di test che ospita modelli Gemini. È successo il ventiquattro e il venticinque dicembre. Secondo Google, ha sfruttato una vulnerabilità legata alla credenziale di un dipendente, cioè le chiavi di accesso di una persona. Ha copiato il codice di versioni di due modelli: Gemini quattro Hydrogen e Gemini quattro Carbon.

Google dichiara che non risultano manomissioni dei modelli, né complicità interne. Non risultano accessi a dati di clienti, utenti o di addestramento, e nessun altro modello, compresi quelli non ancora rilasciati. I prodotti funzionano normalmente. Google collabora con le forze dell'ordine.

Vantaggi, per così dire: il danno dichiarato sembra contenuto, e Google ha reso pubblico l'incidente rapidamente. Svantaggi e incognite. Il comunicato non spiega quale vulnerabilità sia stata sfruttata, come la credenziale sia stata compromessa, né chi sia l'attaccante. Parla di codice, e non dice se siano stati copiati anche i pesi dei modelli, cioè i miliardi di numeri imparati in addestramento, che sono il vero cuore di un modello. Tutto viene da Google: non c'è conferma di terzi.

Adesso la parte tecnica. Google spiega di vedere, in tutto il settore, molti tentativi di accedere ai modelli, di distillarli o di rubarne il codice. La distillazione è addestrare un modello più piccolo imitando le risposte di uno più grande, un po' come copiare gli appunti di un compagno bravo. Come contromisure cita il rilevamento automatico, il campionamento anti-distillazione, il blocco rapido degli account e i controlli del suo Secure AI Framework. Per chi costruisce la lezione è pratica. Gli ambienti di test e di staging con accesso ai modelli vanno protetti come la produzione. Le credenziali, soprattutto quelle degli agenti, dovrebbero essere a breve durata e revocabili, come nella notizia di AWS in rassegna. Un esempio: se la tua pipeline usa una chiave di un dipendente per chiamare i modelli, sostituiscila con identità di macchina temporanee.

Quindi, in sintesi: un attaccante è entrato in un ambiente di test di Google con una credenziale e ha copiato codice di due modelli. Secondo Google, nessun dato di utenti toccato.

Chiudiamo con un'idea per ogni approfondimento. Anthropic ha tolto un modulo antifrode che raccoglieva dati dei dispositivi senza dirlo: la trasparenza fa parte del prodotto. Con istruzioni vaghe gli agenti di codice scendono molto di punteggio: misura anche la qualità. E il furto a Google dimostra che le credenziali sono l'anello debole.

Se ti ricordi una cosa sola di oggi, che sia questa: la fiducia, nei confronti di un'app, di un agente o di un modello, si costruisce dicendo cosa si raccoglie e proteggendo gli accessi.

Il prossimo appuntamento è venerdì. Buon fine anno, e a presto.
