# Práctica 19: Pytest Setup - FICHA 3147247 🧪

## 🎯 Objetivo

Configurar **pytest** con metodología personalizada para la **FICHA 3147247**, donde cada estudiante implementa tests específicos para su dominio de negocio único.

## ⏱️ Tiempo: 90 minutos

## 🚨 **IMPORTANTE FICHA 3147247: METODOLOGÍA PERSONALIZADA**

### **📋 ANTES DE EMPEZAR:**

1. **🔍 Consulta tu dominio** en `ASIGNACION-DOMINIOS-FICHA-3147247.md`
2. **📝 Anota tu información:**

   - Dominio: **\*\*\*\***\_**\*\*\*\***
   - Entidad Principal: **\*\*\*\***\_**\*\*\*\***
   - Prefijo Test: **\*\*\*\***\_**\*\*\*\***
   - Módulo Test: **\*\*\*\***\_**\*\*\*\***

3. **🚫 PROHIBIDO usar ejemplos genéricos** - Todo debe ser específico a TU dominio

---

## 📋 Pre-requisitos

- ✅ Proyecto FastAPI funcionando (Semana 1-5 completada)
- ✅ API con autenticación implementada
- ✅ **Tu dominio específico identificado** de la tabla de asignaciones
- ✅ Entorno virtual activado

## 🚀 Desarrollo Paso a Paso

### Paso 1: Instalación de Dependencias (15 min)

#### Instalar librerías de testing

```bash
# En tu directorio del proyecto
pip install pytest httpx pytest-asyncio coverage pytest-mock

# Verificar instalación
pytest --version
coverage --version
```

#### Actualizar requirements.txt

```text
# Dependencias existentes de semanas 1-5
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# NUEVAS para FICHA 3147247: Testing personalizado
pytest==7.4.3
httpx==0.25.2
pytest-asyncio==0.21.1
coverage==7.3.2
pytest-mock==3.12.0
```

### Paso 2: Estructura de Testing Personalizada (20 min)

#### **⚠️ CREAR estructura específica para TU dominio**

```bash
# NO uses esta estructura genérica - Personalízala para TU dominio
mkdir tests
mkdir tests/test_api
mkdir tests/test_auth
mkdir tests/fixtures

# Ejemplo si eres BONILLA DIAZ (Clínica Dental):
# mkdir tests/test_dental_api
# mkdir tests/test_dental_auth
# mkdir tests/fixtures_dental
```

#### Crear configuración pytest específica: `pytest.ini`

```ini
[tool:pytest]
# ⚠️ PERSONALIZAR nombre para tu dominio
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --tb=short
    --strict-markers
    --disable-warnings
# ⚠️ Cambiar el nombre del módulo por TU dominio específico
markers =
    tu_dominio_api: tests de API específicos de tu dominio
    tu_dominio_auth: tests de autenticación de tu dominio
    slow: tests que toman más tiempo
```

### Paso 3: Configuración Base Personalizada (25 min)

#### Crear `tests/conftest.py` específico para TU dominio

```python
# ⚠️ NO COPIES ESTE CÓDIGO DIRECTAMENTE
# Personaliza COMPLETAMENTE para tu dominio específico

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base

# ⚠️ CAMBIAR nombre de DB por tu prefijo específico
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_tu_dominio.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():
    \"\"\"
    ⚠️ PERSONALIZAR: Fixture de base de datos para TU dominio.
    Cada estudiante debe tener su propia configuración.
    \"\"\"
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def override_get_db():
    \"\"\"Override de la dependencia de base de datos para tests.\"\"\"
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    \"\"\"Cliente de testing para FastAPI.\"\"\"
    return TestClient(app)

# ⚠️ FIXTURE ESPECÍFICA PARA TU DOMINIO
@pytest.fixture
def tu_dominio_data():
    \"\"\"
    Datos de prueba específicos para TU dominio.
    EJEMPLO: Si eres clínica dental, datos de pacientes dentales.
    Si eres rent-a-car, datos de vehículos de alquiler.
    \"\"\"
    return {
        "campo_especifico_1": "valor relacionado a tu negocio",
        "campo_especifico_2": "otro valor de tu dominio",
        # ⚠️ PERSONALIZAR completamente estos datos
    }

@pytest.fixture
def tu_dominio_usuario_test(db):
    \"\"\"
    Usuario de prueba específico para contexto de TU dominio.
    \"\"\"
    # ⚠️ IMPLEMENTAR según tu dominio específico
    pass
```

### Paso 4: Primer Test Personalizado (30 min)

#### Crear `tests/test_tu_dominio_basic.py`

```python
# ⚠️ RENOMBRAR archivo según tu dominio específico
# Ejemplo: test_dental_basic.py, test_rental_basic.py, etc.

import pytest
from fastapi.testclient import TestClient

class TestTuDominioBasic:
    \"\"\"
    ⚠️ RENOMBRAR clase según tu dominio específico.
    Tests básicos para tu dominio de negocio.
    \"\"\"

    def test_tu_dominio_health_check(self, client: TestClient):
        \"\"\"
        Test de health check específico para tu dominio.
        ⚠️ PERSONALIZAR el mensaje según tu negocio.
        \"\"\"
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()

        # ⚠️ PERSONALIZAR mensaje según tu dominio
        assert "sistema_tu_dominio" in data.get("status", "").lower()

    def test_tu_dominio_root_endpoint(self, client: TestClient):
        \"\"\"
        Test del endpoint raíz con información de tu dominio.
        \"\"\"
        response = client.get("/")
        assert response.status_code == 200

        # ⚠️ VERIFICAR que la respuesta menciona tu dominio específico
        # Ejemplo: "clínica dental", "rent a car", "spa", etc.

    def test_tu_dominio_prefijo_correcto(self):
        \"\"\"
        Test para verificar que estás usando tu prefijo correcto.
        \"\"\"
        # ⚠️ CAMBIAR por tu prefijo específico de la tabla
        prefijo_correcto = "tu_prefijo_"  # De la tabla de asignaciones

        # Verificar que el prefijo está siendo usado correctamente
        assert prefijo_correcto in self.__class__.__module__

    @pytest.mark.tu_dominio_api
    def test_crear_entidad_tu_dominio(self, client: TestClient, tu_dominio_data):
        \"\"\"
        Test para crear una entidad específica de tu dominio.
        ⚠️ COMPLETAR según tu entidad principal de la tabla.
        \"\"\"
        # ⚠️ IMPLEMENTAR según tu dominio específico
        # Ejemplo para clínica dental: crear paciente
        # Ejemplo para rent-a-car: crear reserva de vehículo
        # Ejemplo para spa: crear reserva de tratamiento

        entidad_data = {
            # ⚠️ CAMPOS específicos de tu dominio
        }

        response = client.post("/tu_endpoint/", json=entidad_data)
        # ⚠️ VERIFICACIONES específicas de tu dominio

    def test_tu_dominio_validacion_especifica(self, client: TestClient):
        \"\"\"
        Test de validación específica para tu dominio de negocio.
        \"\"\"
        # ⚠️ IMPLEMENTAR validaciones que tengan sentido en tu contexto
        # Ejemplo clínica dental: validar formato de historia clínica
        # Ejemplo rent-a-car: validar fechas de alquiler válidas
        # Ejemplo spa: validar horarios de disponibilidad
        pass
```

### Paso 5: Ejecución y Verificación (15 min)

#### Ejecutar tests específicos de tu dominio

```bash
# ⚠️ CAMBIAR nombre por tu archivo específico
pytest tests/test_tu_dominio_basic.py -v

# Ejecutar solo tests con tu marker específico
pytest -m tu_dominio_api -v

# Ver cobertura básica
coverage run -m pytest tests/test_tu_dominio_basic.py
coverage report
```

#### Verificar que los tests son únicos

```bash
# ⚠️ Los nombres de tus tests deben contener tu prefijo/dominio
pytest --collect-only | grep "tu_prefijo\|tu_dominio"
```

---

## 🚨 **VERIFICACIÓN DE IMPLEMENTACIÓN FICHA 3147247**

### **✅ Tu implementación DEBE tener:**

1. **🔍 Nombres únicos** que incluyan tu dominio/prefijo
2. **📝 Datos de prueba** específicos de tu negocio
3. **🎯 Tests que tengan sentido** en tu contexto específico
4. **🚫 Cero código genérico** sin personalizar

### **❌ SERÁ MARCADO COMO INCORRECTO:**

- Usar nombres genéricos como "test_user", "test_product"
- Datos de prueba que no correspondan a tu dominio
- No personalizar según tu contexto de negocio específico
- No usar tu prefijo específico de la tabla

### **⚖️ Criterios de evaluación:**

- **Primera detección**: Advertencia y rehacer
- **Segunda detección**: Reducción significativa de nota
- **Copia sistemática**: Pérdida total de puntos

---

## 💡 **EJEMPLOS DE PERSONALIZACIÓN POR DOMINIO**

### **Si eres BONILLA DIAZ (Clínica Dental):**

- Archivo: `test_dental_basic.py`
- Clase: `TestDentalBasic`
- Datos: pacientes, tratamientos dentales, historias clínicas
- Prefijo: `dental_`

### **Si eres MUÑOZ ZABALA (Rent a Car):**

- Archivo: `test_rental_basic.py`
- Clase: `TestRentalBasic`
- Datos: vehículos, reservas, conductores
- Prefijo: `rental_`

### **Si eres AMAYA PATIÑO (Academia Música):**

- Archivo: `test_music_basic.py`
- Clase: `TestMusicBasic`
- Datos: estudiantes, clases, instrumentos
- Prefijo: `music_`

---

## 🎯 **ENTREGABLES ESPECÍFICOS FICHA 3147247**

1. **📁 Estructura de carpetas** personalizada para tu dominio
2. **⚙️ Configuración pytest** con tu prefijo específico
3. **🧪 Al menos 5 tests** específicos de tu dominio
4. **📊 Reporte de cobertura** inicial
5. **📝 Documentación** de por qué elegiste esos casos de prueba para tu negocio

**Recuerda: Cada línea de código debe reflejar tu dominio específico. ¡No hay ejemplos genéricos en la FICHA 3147247!**
