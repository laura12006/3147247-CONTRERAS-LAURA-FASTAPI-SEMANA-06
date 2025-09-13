# Práctica 20: Testing de Endpoints - FICHA 3147247 🚀

## 🎯 Objetivo

Implementar testing completo de endpoints API con metodología personalizada específica para **FICHA 3147247**, donde cada estudiante prueba funcionalidades únicas de su dominio de negocio.

## ⏱️ Tiempo: 90 minutos

## 🚨 **METODOLOGÍA FICHA 3147247: TESTING PERSONALIZADO**

### **📋 RECORDATORIO:**

- **🔍 Usa tu dominio específico** de `ASIGNACION-DOMINIOS-FICHA-3147247.md`
- **🚫 PROHIBIDO copiar** tests de compañeros
- **✅ Cada test** debe ser específico a tu negocio
- **📝 Datos de prueba** deben reflejar tu contexto real

---

## 📋 Pre-requisitos

- ✅ Práctica 19 completada (Pytest Setup personalizado)
- ✅ Tu dominio específico identificado y configurado
- ✅ Tests básicos funcionando con tu prefijo único
- ✅ Base de datos de testing configurada con tu esquema

## 🚀 Desarrollo Paso a Paso

### Paso 1: Testing de Endpoints CRUD Personalizados (35 min)

#### **⚠️ CREAR tests específicos para TU entidad principal**

Crear archivo: `tests/test_tu_dominio_endpoints.py`

```python
# ⚠️ RENOMBRAR archivo según tu dominio específico
# Ejemplos: test_dental_endpoints.py, test_rental_endpoints.py, etc.

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

class TestTuDominioEndpoints:
    \"\"\"
    ⚠️ RENOMBRAR clase según tu dominio específico.
    Tests de endpoints CRUD para tu entidad principal.
    \"\"\"

    def test_crear_tu_entidad_exitoso(self, client: TestClient, db: Session):
        \"\"\"
        Test crear tu entidad principal con datos válidos específicos.
        ⚠️ PERSONALIZAR según tu dominio de la tabla de asignaciones.
        \"\"\"
        # ⚠️ DATOS específicos para tu dominio
        entidad_data = {
            # Ejemplo para BONILLA DIAZ (Clínica Dental):
            # "paciente_nombre": "Ana García",
            # "telefono": "3001234567",
            # "motivo_consulta": "dolor muela del juicio",
            # "fecha_nacimiento": "1990-05-15"

            # Ejemplo para MUÑOZ ZABALA (Rent a Car):
            # "cliente_nombre": "Carlos López",
            # "vehiculo_tipo": "sedan",
            # "fecha_inicio": "2025-09-15",
            # "fecha_fin": "2025-09-20"

            # ⚠️ TUS CAMPOS ESPECÍFICOS aquí:
        }

        response = client.post("/tu_endpoint/", json=entidad_data)

        assert response.status_code == 201
        data = response.json()

        # ⚠️ VERIFICACIONES específicas de tu dominio
        assert data["id"] is not None
        # assert data["campo_especifico"] == entidad_data["campo_especifico"]

    def test_obtener_tu_entidad_por_id(self, client: TestClient, tu_dominio_data):
        \"\"\"
        Test obtener entidad específica por ID.
        \"\"\"
        # ⚠️ IMPLEMENTAR según tu contexto específico
        # Primero crear la entidad
        response_create = client.post("/tu_endpoint/", json=tu_dominio_data)
        created_id = response_create.json()["id"]

        # Obtener por ID
        response = client.get(f"/tu_endpoint/{created_id}")
        assert response.status_code == 200

        data = response.json()
        # ⚠️ VERIFICACIONES específicas de tu dominio

    def test_listar_tu_entidades_filtros_especificos(self, client: TestClient):
        \"\"\"
        Test listar entidades con filtros específicos de tu dominio.
        \"\"\"
        # ⚠️ FILTROS que tengan sentido en tu contexto
        # Ejemplo clínica dental: filtrar por tipo de tratamiento
        # Ejemplo rent-a-car: filtrar por tipo de vehículo disponible
        # Ejemplo spa: filtrar por tipo de tratamiento disponible

        params = {
            # ⚠️ PARÁMETROS específicos de tu dominio
        }

        response = client.get("/tu_endpoint/", params=params)
        assert response.status_code == 200

        # ⚠️ VERIFICACIONES específicas de tu filtrado

    def test_actualizar_tu_entidad_completa(self, client: TestClient, tu_dominio_data):
        \"\"\"
        Test actualización completa de tu entidad.
        \"\"\"
        # Crear entidad primero
        response_create = client.post("/tu_endpoint/", json=tu_dominio_data)
        created_id = response_create.json()["id"]

        # ⚠️ DATOS de actualización específicos de tu dominio
        datos_actualizacion = {
            # Campos específicos que tengan sentido actualizar en tu contexto
        }

        response = client.put(f"/tu_endpoint/{created_id}", json=datos_actualizacion)
        assert response.status_code == 200

        # ⚠️ VERIFICAR que los cambios específicos se aplicaron

    def test_eliminar_tu_entidad_validaciones(self, client: TestClient, tu_dominio_data):
        \"\"\"
        Test eliminación con validaciones específicas de tu dominio.
        \"\"\"
        # Crear entidad
        response_create = client.post("/tu_endpoint/", json=tu_dominio_data)
        created_id = response_create.json()["id"]

        # ⚠️ VALIDAR reglas de negocio específicas antes de eliminar
        # Ejemplo clínica dental: no eliminar si tiene citas pendientes
        # Ejemplo rent-a-car: no eliminar si tiene reservas activas

        response = client.delete(f"/tu_endpoint/{created_id}")
        assert response.status_code == 200
```

### Paso 2: Testing de Validaciones Específicas del Dominio (25 min)

#### **Crear tests de validación únicos para tu negocio**

```python
class TestTuDominioValidaciones:
    \"\"\"
    Tests de validaciones específicas para tu dominio de negocio.
    ⚠️ CADA dominio tendrá validaciones completamente diferentes.
    \"\"\"

    def test_tu_dominio_validacion_campo_1(self, client: TestClient):
        \"\"\"
        Test validación específica del campo más importante de tu dominio.
        ⚠️ EJEMPLOS por dominio:
        - Clínica dental: formato de historia clínica
        - Rent-a-car: validar licencia de conducir
        - Spa: validar horarios de disponibilidad
        - Academia música: validar nivel del estudiante
        \"\"\"
        datos_invalidos = {
            # ⚠️ DATOS que violen reglas específicas de tu negocio
        }

        response = client.post("/tu_endpoint/", json=datos_invalidos)
        assert response.status_code == 422  # Validation error

        # ⚠️ VERIFICAR que el mensaje de error es específico de tu dominio

    def test_tu_dominio_regla_negocio_especifica(self, client: TestClient):
        \"\"\"
        Test de regla de negocio única de tu dominio.
        ⚠️ EJEMPLOS:
        - Clínica dental: no agendar dos citas en el mismo horario
        - Rent-a-car: no rentar vehículo ya reservado
        - Spa: no reservar tratamiento fuera del horario de atención
        \"\"\"
        # ⚠️ IMPLEMENTAR según tu lógica de negocio específica
        pass

    def test_tu_dominio_formato_datos_especificos(self, client: TestClient):
        \"\"\"
        Test formatos de datos específicos de tu industria.
        ⚠️ EJEMPLOS:
        - Clínica dental: formato de código de tratamiento dental
        - Rent-a-car: formato de placa vehicular
        - Spa: formato de código de tratamiento
        \"\"\"
        # ⚠️ IMPLEMENTAR validaciones específicas de tu formato
        pass
```

### Paso 3: Testing de Casos Edge Específicos (20 min)

```python
class TestTuDominioCasosEspeciales:
    \"\"\"
    Tests de casos especiales únicos de tu dominio.
    \"\"\"

    def test_tu_dominio_caso_limite_1(self, client: TestClient):
        \"\"\"
        Test caso límite específico de tu dominio.
        ⚠️ EJEMPLOS:
        - Clínica dental: paciente menor de edad sin tutor
        - Rent-a-car: reserva de más de 30 días
        - Spa: reservar todos los servicios el mismo día
        \"\"\"
        # ⚠️ IMPLEMENTAR caso límite específico de tu contexto
        pass

    def test_tu_dominio_concurrencia_especifica(self, client: TestClient):
        \"\"\"
        Test de concurrencia específica de tu dominio.
        ⚠️ EJEMPLOS:
        - Clínica dental: dos pacientes reservando la misma hora
        - Rent-a-car: dos clientes queriendo el mismo vehículo
        - Spa: múltiples reservas simultáneas del mismo tratamiento
        \"\"\"
        # ⚠️ IMPLEMENTAR según tu caso de concurrencia específico
        pass

    @pytest.mark.slow
    def test_tu_dominio_volumen_datos(self, client: TestClient):
        \"\"\"
        Test con volumen alto de datos específicos de tu dominio.
        \"\"\"
        # ⚠️ CREAR múltiples entidades específicas de tu dominio
        # y verificar que el sistema maneja bien el volumen
        pass
```

### Paso 4: Testing de Integración con Servicios Específicos (10 min)

```python
class TestTuDominioIntegracion:
    \"\"\"
    Tests de integración específicos para servicios de tu dominio.
    \"\"\"

    def test_tu_dominio_integracion_externa(self, client: TestClient):
        \"\"\"
        Test integración con servicio externo específico de tu dominio.
        ⚠️ EJEMPLOS:
        - Clínica dental: integración con sistema de historia clínica
        - Rent-a-car: integración con sistema de verificación vehicular
        - Spa: integración con sistema de inventario de productos
        \"\"\"
        # ⚠️ MOCKEAR integraciones específicas de tu dominio
        pass

    def test_tu_dominio_flujo_completo(self, client: TestClient):
        \"\"\"
        Test de flujo completo específico de tu dominio.
        ⚠️ EJEMPLOS:
        - Clínica dental: desde agendamiento hasta tratamiento completo
        - Rent-a-car: desde reserva hasta devolución del vehículo
        - Spa: desde reserva hasta finalización del tratamiento
        \"\"\"
        # ⚠️ IMPLEMENTAR flujo end-to-end específico de tu negocio
        pass
```

---

## 🚨 **VERIFICACIÓN DE IMPLEMENTACIÓN FICHA 3147247**

### **✅ CRITERIOS DE EVALUACIÓN ÚNICOS:**

1. **🎯 Especificidad del dominio:**

   - Tests reflejan claramente tu tipo de negocio
   - Datos de prueba son realistas para tu contexto
   - Validaciones son propias de tu industria

2. **🔍 Unicidad de implementación:**

   - Nombres de tests incluyen tu prefijo/dominio
   - Casos de prueba son únicos de tu contexto
   - Implementación personalizada según tu negocio

3. **💡 Comprensión del negocio:**
   - Tests demuestran entendimiento de tu dominio
   - Casos edge son realistas para tu contexto
   - Validaciones tienen sentido empresarial

### **❌ SERÁ MARCADO COMO INCORRECTO:**

- Tests genéricos que sirven para cualquier dominio
- Datos de prueba no relacionados con tu negocio asignado
- Casos de prueba sin personalizar para tu contexto específico
- No usar tu prefijo específico de la tabla de asignaciones

---

## 💡 **EJEMPLOS DE DIFERENCIACIÓN POR DOMINIO**

### **BONILLA DIAZ (Clínica Dental):**

```python
def test_dental_agendar_cita_urgencia(self):
    \"\"\"Test agendar cita de urgencia dental.\"\"\"
    cita_urgencia = {
        "paciente": "Ana García",
        "tipo": "urgencia",
        "motivo": "dolor intenso muela del juicio",
        "prioridad": "alta"
    }
```

### **MUÑOZ ZABALA (Rent a Car):**

```python
def test_rental_verificar_disponibilidad_vehiculo(self):
    \"\"\"Test verificar disponibilidad de vehículo específico.\"\"\"
    consulta = {
        "tipo_vehiculo": "SUV",
        "fecha_inicio": "2025-09-15",
        "fecha_fin": "2025-09-20",
        "ubicacion": "Bogotá Centro"
    }
```

### **AMAYA PATIÑO (Academia Música):**

```python
def test_music_inscribir_estudiante_instrumento(self):
    \"\"\"Test inscribir estudiante en clase de instrumento.\"\"\"
    inscripcion = {
        "estudiante": "Carlos López",
        "instrumento": "guitarra",
        "nivel": "principiante",
        "horario_preferido": "tardes"
    }
```

---

## 🎯 **ENTREGABLES ESPECÍFICOS FICHA 3147247**

1. **📝 Archivo de tests** con nombre específico de tu dominio
2. **🧪 Mínimo 10 tests** únicos para tu contexto de negocio
3. **📊 Cobertura mínima** del 80% en endpoints específicos
4. **📋 Documentación** de por qué elegiste esos casos de prueba
5. **🔍 Evidencia** de que todos los tests contienen tu prefijo específico

### **📈 Métricas de evaluación:**

```bash
# ⚠️ Ejecutar con tu prefijo específico
pytest tests/test_tu_dominio_endpoints.py -v --tb=short
coverage run -m pytest tests/test_tu_dominio_endpoints.py
coverage report --include="*tu_dominio*"

# Verificar unicidad
pytest --collect-only | grep "tu_prefijo_específico"
```

**Recuerda: En la FICHA 3147247, cada test debe contar una historia específica de tu dominio de negocio. ¡No hay lugar para código genérico!**
