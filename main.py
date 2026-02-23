from pkg.config.logger import setup_logging
from fastapi import FastAPI, Response, status
from pkg.controller import book_controller, reservation_controller ,frontend_controller; 
from fastapi.middleware.cors import CORSMiddleware
setup_logging()

app = FastAPI(
    
        title="Book-Service API",
        version="1.0.1"
    )

app.include_router(book_controller.router)
app.include_router(reservation_controller.router)
app.include_router(frontend_controller.router)

app.include_router(book_controller.router, prefix="/books", tags=["books"])

@app.get("/healthz")
def root(response: Response) -> None:
    response.status_code = status.HTTP_200_OK


    # Aggiungi questo subito dopo app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In produzione metti l'URL del tuo sito
    allow_methods=["*"],
    allow_headers=["*"],
)

