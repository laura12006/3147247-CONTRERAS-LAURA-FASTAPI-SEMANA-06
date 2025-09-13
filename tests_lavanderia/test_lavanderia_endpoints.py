import pytest

class TestLaundryEndpoints:
    def test_laundry_crear_pedido(self, client):
        data = {
            "cliente": "Laura Contreras",
            "tipo_servicio": "lavado",
            "fecha_entrega": "2025-09-15",
            "estado": "pendiente"
        }
        response = client.post("/pedidos/", json=data)
        assert response.status_code == 200
        assert response.json()["cliente"] == "Laura Contreras"

    def test_laundry_actualizar_estado_pedido(self, client):
        data = {"estado": "entregado"}
        response = client.put("/pedidos/1/estado", json=data)
        assert response.status_code == 200
        assert response.json()["estado"] == "entregado"

    def test_laundry_eliminar_pedido(self, client):
        response = client.delete("/pedidos/1")
        assert response.status_code == 204

    def test_laundry_obtener_pedidos_cliente(self, client):
        response = client.get("/pedidos/cliente/Laura Contreras")
        assert response.status_code == 200
        assert response.json()[0]["cliente"] == "Laura Contreras"
