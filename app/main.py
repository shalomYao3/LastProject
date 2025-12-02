from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth import auth_router
from app.api.groupe import groupe_router
from app.api.taches import taches_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          
    allow_credentials=True,
    allow_methods=["*"],            
    allow_headers=["*"],           
)

app.include_router(auth_router)
app.include_router(groupe_router)
app.include_router(taches_router)
