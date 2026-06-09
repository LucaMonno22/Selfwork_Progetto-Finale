# Travel Agent API - Progetto Finale

## 1. Introduzione
Il progetto implementa un'architettura di Agente di Viaggio AI-driven. Il sistema funge da ponte tra un frontend Web in Laravel e un motore logico in Python, capace di orchestrare ricerche complesse tramite LangChain e FastAPI.

## 2. Setup e Installazione
### Prerequisiti
* Python 3.12+
* [Poetry] installato

### Configurazione
Nella cartella `travel-agent-api`, eseguire:
- poetry install
- poetry add fastapi uvicorn openai langchain-openai langchain-community langgraph pydantic python-dotenv google-search-results

Inserire le API Key nel file .env:
* OPENAI_API_KEY="YOUR_OPENAI_API_KEY"
* SERPAPI_API_KEY="YOUR_SERPAPI_API_KEY"

## 3. Architettura dell'API (main.py)
Il punto di ingresso del sistema è configurato per garantire la comunicazione tra domini diversi:
* Middleware CORS: Configurato per permettere al client Laravel di comunicare con le rotte del backend.
* Documentazione Interattiva: L'uso di Pydantic e model_config permette di visualizzare esempi di chiamata sulla rotta /docs.
* Rotta radice (`/`) personalizzata tramite `HTMLResponse` e CSS custom, che funge da interfaccia di presentazione del sistema.

## 4. Agenti e Tool
Il sistema è basato su tool modulari:
* Flights & Hotels Finder: Moduli che integrano SerpApi per estrarre dati in tempo reale.
* Data Sanitization: Implementati controlli per prevenire l'errore 'properties', verificando l'integrità del JSON di ritorno dalle API esterne.
* Services/agent_service.py: Contiene la logica di orchestrazione dell'agente LangChain, agendo come layer di astrazione tra le route API e i modelli LLM. Questo approccio garantisce la riutilizzabilità del codice e una chiara separazione delle responsabilità.

## 5. Pipeline di Elaborazione (chain_travel_plan)
Questa è la sezione core del progetto, dove avviene il ragionamento dell'AI:
* PydanticOutputParser: Utilizzato per imporre uno schema rigido all'output dell'AI, garantendo dati sempre parsabili in JSON.
* System Prompt Rigoroso: Definizione di istruzioni stringenti per evitare che il modello includa testo non strutturato.
* Tracing: Inserimento di log di esecuzione (print) per monitorare ogni fase del chain_travel_plan.

## 6. Gestione Errori e Performance
Per garantire la stabilità in produzione, sono stati integrati i seguenti meccanismi:
* Gestione Token: Monitoraggio per prevenire il OpenAIContextOverflowError durante conversazioni estese.
* Time Management: Ottimizzazione delle chiamate sincrone per rientrare nel limite di timeout di 30 secondi imposto dal server PHP/Laravel.
* Coerenza Temporale: Il sistema è validato per date di ricerca future.
* Refactoring di chain_travel_plan.py (tools folder): 
È stata introdotta una logica di validazione rigorosa per la generazione degli itinerari. Grazie all'implementazione di PydanticOutputParser, l'output dell'AI viene forzato in un formato JSON strutturato e validato, eliminando errori di sintassi o formattazione che causavano il fallimento del frontend.
* Prompt Engineering Avanzato: Il system_prompt è stato riscritto per imporre vincoli stringenti ("STRICT JSON OUTPUT"), impedendo al modello di aggiungere testo descrittivo o Markdown, garantendo così un'integrazione fluida con il client Laravel.

## 7. Avvio del Sistema
Per eseguire l'applicazione (travel_agent_api folder):
* Avvio Backend Python (Poetry):
- poetry run uvicorn travel_agent_api.main:app --reload --port 8080 (per evitare conflitti con la port 8000 per laravel)

* Avvio Frontend Laravel:
- npm run dev (facoltativo)
- php artisan serve

## 8. Struttura dei Dati (Esempio di Output)
Il sistema comunica tramite JSON standard, garantendo l'integrazione tra il motore di ricerca Python e il frontend Laravel...
L'integrazione tra Python e Laravel è garantita dalla standardizzazione dell'output in formato JSON:

```json
{
  "itinerario": [
    {
      "giorno": 1,
      "attività": "Descrizione dettagliata dell'attività programmata",
      "luogo": "Nome della località"
    }
  ],
  "voli": [ 
    {
      "compagnia": "ITA Airways", 
      "prezzo_indicativo": "150€",
      "stato": "disponibile"
    } 
  ],
  "hotel": [ 
    {
      "nome": "Hotel Milano Centrale", 
      "stelle": 4,
      "prezzo_notte": "120€"
    } 
  ]
}
```
## Funzionamento (chat_router.py)
Ecco come avviene la comunicazione tra l'utente e il sistema:

**Richiesta (Input JSON):**
![Input](assets/input.png)

**Risposta (Output JSON):**
![Output](assets/output.png)


## 9. Tecnologie Utilizzate
Il progetto è stato realizzato integrando le seguenti tecnologie e librerie:

* **Linguaggi**: Python 3.12 (Backend), PHP 8.3 (Frontend).
* **Framework**: FastAPI (Backend API), Laravel (Frontend Web).
* **AI & Orchestrazione**: LangChain, LangGraph.
* **Validazione Dati**: Pydantic (per la gestione rigorosa dei modelli JSON).
* **API Esterne**: OpenAI (LLM), SerpApi (Ricerca dati in tempo reale).
* **Gestione Dipendenze**: Poetry (per l'ambiente Python).

## 10. Note finali
Il progetto riflette un approccio orientato alla robustezza del software. Le scelte implementative, come l'uso di Pydantic per la validazione e il refactoring del parser, rendono l'API resiliente a dati di input variabili e pronti per scenari di ricerca reali.