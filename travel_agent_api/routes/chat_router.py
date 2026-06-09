from fastapi import APIRouter
from pydantic import BaseModel
from travel_agent_api.services.agent_service import Agent

# Creazione di un nuovo router FastAPI
router = APIRouter()

# Definizione del modello di dati per la richiesta di chat
class ChatComplentionRequest(BaseModel):
    # Il filed messages conterra' la lista dei messaggi che compongono la conversazione
    messages: list
    model_config = {
        "json_schema_extra": {
            "example": {
                "messages": [
                    {
                        "role": "user", 
                        "content": "Vorrei organizzare un viaggio a Roma dal 15 al 20 Luglio 2026 per una famiglia di 4 persone (2 adulti e 2 bambini)."
                    },
                    {
                        "role": "user", 
                        "content": "Mi interessa l'Hotel in zona Piazza del Popolo e un volo andata e ritorno da Bari."
                    }
                ]
            }
        }
    }

@router.post("/travel-agent") # Definizione dell'endpoint POST per il travel agent
def chat_completion(request: ChatComplentionRequest):
    """
        Endpoint per la gestione delle richieste di chat.
        Processa i messaggi ricevuti e restituisce una risposta dall'agente di viaggio.
        Args:
        request (ChatComplentionRequest): La richiesta contenente i messaggi della conversazione
        Returns:
        dict: La risposta elaborata dall'agente di viaggio
        Raises:
        HTTPException: In caso di errori durante l'elaborazione della richiesta
    """
    # Creazione di una nuova istanza dell'agente
    agent = Agent()
    # Elaborazione dei messaggi e generazione della risposta
    response = agent.run(messages=request.messages)

    # Tracing
    print("*" * 80)
    print("chat_completion")
    print("*" * 80)
    return response