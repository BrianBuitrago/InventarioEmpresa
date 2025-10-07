from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import views

app = FastAPI(
    title="Inventario Empresarial",
    description="API para gestionar el inventario de la empresa",
    version="1.0.0"
)

# Configuración de CORS (por si el frontend se conecta)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar las rutas (views)
app.include_router(views.router)

# Endpoint base
@app.get("/")
async def root():
    return {"message": "API Inventario Empresarial funcionando correctamente 🚀"}
