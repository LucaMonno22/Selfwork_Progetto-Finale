from fastapi import FastAPI
from travel_agent_api.routes import chat_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

app = FastAPI()

origins = [
"http://127.0.0.1:8000", # Porta standard dell'applicazione foront-end Laravel
"http://localhost:8000" # Alias per localhost e Porta standard dell'applicazione front-end Laravel
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins, # Domini permessi
    allow_credentials=True, # Permette l'invio di credenziali
    allow_methods=["*"], # Permette tutti i metodi HTTP
    allow_headers=["*"], # Permette tutti gli headers
)

@app.get("/", tags=["Home"], response_class=HTMLResponse) #Personalizzazione con HTML e CSS
async def root():
    return """
    <html>
        <head>
            <style>
                body {
                    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
                    color: white;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    font-family: 'Georgia', 'Times New Roman', serif;
                    margin: 0;
                }
                h1 { margin-bottom: 20px; }
                a { color: #ffcc00; font-size: 1.2rem; text-decoration: none; padding: 10px; border: 1px solid #ffcc00; border-radius: 5px; margin-top:30px; }
                a:hover { background: #ffcc00; color: #1e3c72;}
                p { font-size:1.1rem;}
            </style>
        </head>
        <body>
            <h1>Travel Agent API è Online 🚀</h1>
            <p>Sistema Operativo.. PROVALO!!</p>
            <a href="/docs">Clicca qui per la documentazione</a>
        </body>
    </html>
    """

app.include_router(
    chat_router.router, # Il router definito in chat_router.py
    tags=["Chat"], # Tag per la documentazione Swagger
    prefix="/chat" # Prefisso per tutte le route del router
)