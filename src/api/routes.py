from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse
from ..db.mongodb import get_db

router = APIRouter()

@router.get("/visualization/plotly-json")
async def plotly_visualization_json(estado: str = Query(None, description="Filtrar por estado (opcional)")):
    """
    Devuelve los datos para la gráfica en formato JSON.
    Ejemplo:
      /visualization/plotly-json -> todos los pedidos
      /visualization/plotly-json?estado=aceptado -> solo pedidos aceptados
    """
    try:
        db = get_db()
        collection = db['pedidos']

        query = {}
        if estado:
            query["estado"] = estado

        docs = list(collection.find(query, {"_id": 0, "platillo": 1, "tiempo_preparacion": 1}))

        x_values = []
        y_values = []

        for doc in docs:
            if "platillo" in doc and "tiempo_preparacion" in doc:
                x_values.append(doc["platillo"])
                try:
                    y_values.append(float(doc["tiempo_preparacion"]))
                except:
                    y_values.append(0)

        if not x_values or not y_values:
            return JSONResponse(content={"error": "No hay datos válidos para graficar"}, status_code=404)

        return JSONResponse(content={"x_values": x_values, "y_values": y_values})

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
