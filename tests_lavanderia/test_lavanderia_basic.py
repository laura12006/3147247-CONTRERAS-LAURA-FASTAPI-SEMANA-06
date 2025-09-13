import pytest
from fastapi.testclient import TestClient

class TestLaundryBasic:
    def test_laundry_crear_pedido_servicio_invalido(self, client):
        """
        No permite crear pedido con tipo de servicio inválido.
        """
        data = {
            "cliente": "Laura Contreras",
            "tipo_servicio": "bordado",
            "fecha_entrega": "2025-09-13",
            "estado": "pendiente"
        }
        response = client.post("/pedidos/", json=data)
        assert response.status_code == 400
        assert "tipo de servicio inválido" in response.json()["detail"]

    def test_laundry_obtener_pedidos_cliente(self, client):
        """
        Consulta pedidos por cliente.
        """
        response = client.get("/pedidos/cliente/Laura Contreras")
        assert response.status_code == 200
        assert response.json()[0]["cliente"] == "Laura Contreras"

    def test_laundry_consultar_estado_pedido(self, client):
        """
        Consulta el estado de un pedido.
        """
        response = client.get("/pedidos/1/estado")
        assert response.status_code == 200
        assert response.json()["estado"] == "pendiente"

    def test_laundry_cancelar_pedido(self, client):
        """
        Cancela un pedido y verifica el estado.
        """
        response = client.post("/pedidos/1/cancelar")
        assert response.status_code == 200
        assert response.json()["estado"] == "cancelado"
