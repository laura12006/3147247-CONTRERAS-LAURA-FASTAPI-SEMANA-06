import pytest
from fastapi.testclient import TestClient

class TestLaundryFuncionesCriticas:
	def test_laundry_pedido_exceso_peso(self, client):
		"""
		Verifica que no se permita crear un pedido con exceso de peso (caso crítico).
		"""
		data = {
			"cliente": "Laura Contreras",
			"tipo_servicio": "lavado",
			"peso_kg": 51,  # Supongamos que el máximo permitido es 50kg
			"fecha_entrega": "2025-09-12",
			"estado": "pendiente"
		}
		response = client.post("/pedidos/", json=data)
		assert response.status_code == 400
		assert "exceso de peso" in response.json()["detail"]
