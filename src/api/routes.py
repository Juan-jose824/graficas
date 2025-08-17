from fastapi import APIRouter
from fastapi.responses import JSONResponse
from ..db.mongodb import get_db
from src.visualizations.plotly_vis import create_bar_chart

router = APIRouter()

@router.get("/pedidos")
async def get_pedidos():
    try:
        db = get_db()
        collection = db['pedidos']
        data = list(collection.find())
        for item in data:
            item["_id"] = str(item["_id"])
        return JSONResponse(content=data)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@router.get("/pedidos/aceptados")
async def get_pedidos_aceptados():
    try:
        db = get_db()
        collection = db['pedidos']
        data = list(collection.find({"estado": "aceptado"}))
        for item in data:
            item["_id"] = str(item["_id"])
        return JSONResponse(content=data)
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@router.get("/visualization/plotly")
async def plotly_visualization():
    try:
        db = get_db()
        collection = db['pedidos']

        docs = list(collection.find({}, {"_id": 0, "platillo": 1, "tiempo_preparacion": 1}))

        x_values = []
        y_values = []
        for doc in docs:
            if "platillo" in doc and "tiempo_preparacion" in doc:
                x_values.append(doc["platillo"])
                try:
                    y_values.append(float(doc["tiempo_preparacion"]))
                except:
                    y_values.append(0)  # fallback si no es numérico

        if not x_values or not y_values:
            return JSONResponse(content={"error": "No hay datos válidos para graficar"}, status_code=404)

        fig = create_bar_chart({"x": x_values, "y": y_values}, x_column="x", y_column="y")

        # Convertir los objetos Plotly a diccionarios JSON serializables
        fig_dict = {
            "data": [d.to_plotly_json() for d in fig.data],
            "layout": fig.layout.to_plotly_json()
        }

        return JSONResponse(content=fig_dict)

    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)
