from fastapi import APIRouter

router = APIRouter(prefix="/inventario", tags=["Inventario"])

@router.get("/")
async def listar_items():
    """Retorna o devuelve los elementos del inventario (temporalmente simulados)."""
    return [
        {"id": 1, "nombre": "Computador Dell", "area": "Tecnología"},
        {"id": 2, "nombre": "Extintor ABC", "area": "SST"},
        {"id": 3, "nombre": "Impresora HP", "area": "Contabilidad"}
    ]
