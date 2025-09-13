
from fastapi import FastAPI, HTTPException, Response

app = FastAPI()

# Ruta de ejemplo para pedidos de lavandería
@app.post("/pedidos/")
def crear_pedido(pedido: dict):
    servicios_validos = ["lavado", "planchado", "secado", "desmanchado"]
    if pedido.get("tipo_servicio") not in servicios_validos:
        raise HTTPException(status_code=400, detail="tipo de servicio inválido")
    if "peso_kg" in pedido and pedido["peso_kg"] > 50:
        raise HTTPException(status_code=400, detail="exceso de peso")
    if "fecha_entrega" in pedido and pedido["fecha_entrega"] < "2025-01-01":
        raise HTTPException(status_code=400, detail="fecha de entrega inválida")
    return {"cliente": pedido.get("cliente", ""), "estado": pedido.get("estado", "pendiente")}

@app.put("/pedidos/{pedido_id}/estado")
def actualizar_estado_pedido(pedido_id: int, estado: dict):
    return {"estado": estado.get("estado", "pendiente")}

@app.delete("/pedidos/{pedido_id}")
def eliminar_pedido(pedido_id: int):
    return Response(status_code=204)

# Ruta para consultar pedidos por cliente
@app.get("/pedidos/cliente/{nombre}")
def obtener_pedidos_cliente(nombre: str):
    return [{"cliente": nombre, "estado": "pendiente", "tipo_servicio": "lavado"}]

# Ruta para validar estado de pedido
@app.get("/pedidos/{pedido_id}/estado")
def consultar_estado_pedido(pedido_id: int):
    return {"pedido_id": pedido_id, "estado": "pendiente"}

# Ruta para cancelar pedido
@app.post("/pedidos/{pedido_id}/cancelar")
def cancelar_pedido(pedido_id: int):
    return {"pedido_id": pedido_id, "estado": "cancelado"}
