import pytest
from fastapi.testclient import TestClient

class TestLaundryCalidad:
	def test_laundry_validar_fecha_entrega(self, client):
		"""
		Verifica que no se permita una fecha de entrega anterior a la fecha actual.
		"""
		data = {
			"cliente": "Laura Contreras",
			"tipo_servicio": "lavado",
			"fecha_entrega": "2020-01-01",  # Fecha pasada
			"estado": "pendiente"
		}
		response = client.post("/pedidos/", json=data)
		assert response.status_code == 400
		assert "fecha de entrega inválida" in response.json()["detail"]
