# Práctica 21: Testing de Autenticación - FICHA 3147247 🔐

## 🎯 Objetivo

Implementar testing completo de autenticación con casos específicos para cada dominio de negocio de la **FICHA 3147247**, donde cada estudiante prueba flujos de autenticación únicos según su contexto empresarial.

## ⏱️ Tiempo: 90 minutos

## 🚨 **METODOLOGÍA FICHA 3147247: AUTH TESTING PERSONALIZADO**

### **📋 CONTEXTO ESPECÍFICO:**

Cada dominio de negocio tiene **diferentes tipos de usuarios y roles**:

- **Clínica Dental**: Pacientes, Dentistas, Recepcionistas, Administradores
- **Rent a Car**: Clientes, Operadores, Supervisores, Gerentes
- **Spa**: Clientes, Terapeutas, Coordinadores, Administradores
- **Academia Música**: Estudiantes, Profesores, Coordinadores, Directores

**Tu testing debe reflejar los roles específicos de TU dominio.**

---

## 📋 Pre-requisitos

- ✅ Prácticas 19 y 20 completadas
- ✅ Sistema de autenticación JWT implementado
- ✅ Tu dominio específico configurado con roles apropiados
- ✅ Base de datos de testing con usuarios de tu contexto

## 🚀 Desarrollo Paso a Paso

### Paso 1: Testing de Registro Específico del Dominio (25 min)

#### **⚠️ CREAR tests de registro únicos para tu contexto**

Crear archivo: `tests/test_tu_dominio_auth.py`

```python
# ⚠️ RENOMBRAR según tu dominio específico
# Ejemplos: test_dental_auth.py, test_rental_auth.py, etc.

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

class TestTuDominioAuth:
    \"\"\"
    Tests de autenticación específicos para tu dominio de negocio.
    ⚠️ CADA dominio tendrá tipos de usuarios completamente diferentes.
    \"\"\"

    def test_registro_usuario_tipo_1_tu_dominio(self, client: TestClient, db: Session):
        \"\"\"
        Test registro del tipo de usuario principal de tu dominio.
        ⚠️ PERSONALIZAR según tu contexto:
        - Clínica dental: registro de paciente
        - Rent-a-car: registro de cliente
        - Spa: registro de cliente
        - Academia música: registro de estudiante
        \"\"\"
        usuario_data = {
            \"email\": \"usuario1@tu_dominio.com\",
            \"password\": \"password123\",
            \"tipo_usuario\": \"tu_tipo_principal\",  # ⚠️ ESPECÍFICO de tu dominio

            # ⚠️ CAMPOS específicos de tu dominio
            # Ejemplo clínica dental:
            # \"numero_identificacion\": \"12345678\",
            # \"telefono_emergencia\": \"3001234567\",
            # \"obra_social\": \"Salud Total\"

            # Ejemplo rent-a-car:
            # \"numero_licencia\": \"987654321\",
            # \"fecha_vencimiento_licencia\": \"2025-12-31\",
            # \"experiencia_conduccion\": \"5 años\"

            # ⚠️ TUS CAMPOS ESPECÍFICOS aquí:
        }

        response = client.post(\"/auth/register\", json=usuario_data)
        assert response.status_code == 201

        data = response.json()
        assert data[\"email\"] == usuario_data[\"email\"]
        assert data[\"tipo_usuario\"] == usuario_data[\"tipo_usuario\"]
        # ⚠️ VERIFICACIONES específicas de tu dominio

    def test_registro_usuario_tipo_2_tu_dominio(self, client: TestClient, db: Session):
        \"\"\"
        Test registro del segundo tipo de usuario de tu dominio.
        ⚠️ PERSONALIZAR según tu contexto:
        - Clínica dental: registro de dentista
        - Rent-a-car: registro de operador
        - Spa: registro de terapeuta
        - Academia música: registro de profesor
        \"\"\"
        usuario_profesional_data = {
            \"email\": \"profesional@tu_dominio.com\",
            \"password\": \"password123\",
            \"tipo_usuario\": \"tu_tipo_profesional\",  # ⚠️ ESPECÍFICO de tu dominio

            # ⚠️ CAMPOS específicos para profesionales de tu dominio
            # Ejemplo clínica dental:
            # \"numero_registro_profesional\": \"12345\",
            # \"especialidad\": \"endodoncia\",
            # \"universidad_graduacion\": \"Universidad Nacional\"

            # Ejemplo rent-a-car:
            # \"codigo_empleado\": \"EMP001\",
            # \"sucursal_asignada\": \"Centro\",
            # \"nivel_autorizacion\": \"operador\"

            # ⚠️ TUS CAMPOS ESPECÍFICOS aquí:
        }

        response = client.post(\"/auth/register\", json=usuario_profesional_data)
        assert response.status_code == 201

        # ⚠️ VERIFICACIONES específicas para profesionales de tu dominio

    def test_registro_campos_obligatorios_tu_dominio(self, client: TestClient):
        \"\"\"
        Test validación de campos obligatorios específicos de tu dominio.
        \"\"\"
        datos_incompletos = {
            \"email\": \"test@tu_dominio.com\",
            \"password\": \"password123\"
            # ⚠️ FALTAN campos obligatorios específicos de tu dominio
        }

        response = client.post(\"/auth/register\", json=datos_incompletos)
        assert response.status_code == 422

        # ⚠️ VERIFICAR que menciona los campos específicos de tu dominio
```

### Paso 2: Testing de Login con Roles Específicos (25 min)

```python
class TestTuDominioLogin:
    \"\"\"
    Tests de login específicos para roles de tu dominio.
    \"\"\"

    @pytest.fixture
    def usuario_tipo_1_tu_dominio(self, db: Session):
        \"\"\"
        Fixture para usuario tipo 1 de tu dominio.
        ⚠️ CREAR usuario específico de tu contexto.
        \"\"\"
        # ⚠️ IMPLEMENTAR creación de usuario específico
        pass

    @pytest.fixture
    def usuario_profesional_tu_dominio(self, db: Session):
        \"\"\"
        Fixture para usuario profesional de tu dominio.
        ⚠️ CREAR profesional específico de tu contexto.
        \"\"\"
        # ⚠️ IMPLEMENTAR creación de profesional específico
        pass

    def test_login_exitoso_tipo_1(self, client: TestClient, usuario_tipo_1_tu_dominio):
        \"\"\"
        Test login exitoso para tipo de usuario principal.
        \"\"\"
        login_data = {
            \"username\": usuario_tipo_1_tu_dominio[\"email\"],
            \"password\": \"password123\"
        }

        response = client.post(\"/auth/login\", data=login_data)
        assert response.status_code == 200

        data = response.json()
        assert \"access_token\" in data
        assert data[\"token_type\"] == \"bearer\"

        # ⚠️ VERIFICAR que el token contiene información específica de tu dominio
        # Decodificar token y verificar claims específicos

    def test_login_profesional_permisos_especificos(self, client: TestClient, usuario_profesional_tu_dominio):
        \"\"\"
        Test login de profesional con permisos específicos del dominio.
        \"\"\"
        login_data = {
            \"username\": usuario_profesional_tu_dominio[\"email\"],
            \"password\": \"password123\"
        }

        response = client.post(\"/auth/login\", data=login_data)
        assert response.status_code == 200

        token = response.json()[\"access_token\"]

        # ⚠️ VERIFICAR permisos específicos de tu dominio en el token
        # Ejemplo clínica dental: permisos para ver historias clínicas
        # Ejemplo rent-a-car: permisos para gestionar reservas
        # Ejemplo spa: permisos para acceder agenda de tratamientos

    def test_acceso_endpoint_protegido_tu_dominio(self, client: TestClient, usuario_tipo_1_tu_dominio):
        \"\"\"
        Test acceso a endpoint protegido específico de tu dominio.
        \"\"\"
        # Obtener token
        login_data = {
            \"username\": usuario_tipo_1_tu_dominio[\"email\"],
            \"password\": \"password123\"
        }
        token_response = client.post(\"/auth/login\", data=login_data)
        token = token_response.json()[\"access_token\"]

        headers = {\"Authorization\": f\"Bearer {token}\"}

        # ⚠️ ACCEDER a endpoint específico de tu dominio
        # Ejemplo clínica dental: /pacientes/mi-perfil
        # Ejemplo rent-a-car: /clientes/mis-reservas
        # Ejemplo spa: /clientes/mis-tratamientos

        response = client.get(\"/tu_endpoint_protegido/\", headers=headers)
        assert response.status_code == 200

        # ⚠️ VERIFICAR que la respuesta contiene datos específicos del usuario
```

### Paso 3: Testing de Autorización por Roles (25 min)

```python
class TestTuDominioAutorizacion:
    \"\"\"
    Tests de autorización específicos para roles de tu dominio.
    \"\"\"

    def test_acceso_negado_rol_insuficiente_tu_dominio(self, client: TestClient, usuario_tipo_1_tu_dominio):
        \"\"\"
        Test acceso negado por rol insuficiente en tu dominio.
        ⚠️ EJEMPLO: Paciente tratando de acceder a datos de otros pacientes
        ⚠️ EJEMPLO: Cliente rent-a-car tratando de acceder a panel administrativo
        \"\"\"
        # Obtener token de usuario básico
        login_data = {
            \"username\": usuario_tipo_1_tu_dominio[\"email\"],
            \"password\": \"password123\"
        }
        token_response = client.post(\"/auth/login\", data=login_data)
        token = token_response.json()[\"access_token\"]

        headers = {\"Authorization\": f\"Bearer {token}\"}

        # ⚠️ INTENTAR acceder a endpoint que requiere rol superior
        # Ejemplo clínica dental: /admin/reportes-financieros
        # Ejemplo rent-a-car: /admin/gestion-flota
        # Ejemplo spa: /admin/configuracion-precios

        response = client.get(\"/admin/tu_endpoint_restringido/\", headers=headers)
        assert response.status_code == 403

        # ⚠️ VERIFICAR mensaje de error específico de tu dominio

    def test_permisos_profesional_tu_dominio(self, client: TestClient, usuario_profesional_tu_dominio):
        \"\"\"
        Test permisos específicos de profesional en tu dominio.
        \"\"\"
        # Obtener token de profesional
        login_data = {
            \"username\": usuario_profesional_tu_dominio[\"email\"],
            \"password\": \"password123\"
        }
        token_response = client.post(\"/auth/login\", data=login_data)
        token = token_response.json()[\"access_token\"]

        headers = {\"Authorization\": f\"Bearer {token}\"}

        # ⚠️ ACCEDER a endpoints específicos del profesional
        # Ejemplo clínica dental: /dentistas/agenda, /pacientes/historias
        # Ejemplo rent-a-car: /operadores/reservas, /vehiculos/estado
        # Ejemplo spa: /terapeutas/agenda, /clientes/historiales

        response = client.get(\"/profesional/tu_endpoint_especifico/\", headers=headers)
        assert response.status_code == 200

    def test_jerarquia_roles_tu_dominio(self, client: TestClient):
        \"\"\"
        Test jerarquía de roles específica de tu dominio.
        ⚠️ CADA dominio tiene su propia jerarquía:
        - Clínica dental: Paciente < Recepcionista < Dentista < Director Médico
        - Rent-a-car: Cliente < Operador < Supervisor < Gerente General
        - Spa: Cliente < Recepcionista < Terapeuta < Coordinador < Director
        \"\"\"
        # ⚠️ IMPLEMENTAR testing de jerarquía específica de tu dominio
        pass
```

### Paso 4: Testing de Seguridad Específica del Dominio (15 min)

```python
class TestTuDominioSeguridad:
    \"\"\"
    Tests de seguridad específicos para tu dominio.
    \"\"\"

    def test_proteccion_datos_sensibles_tu_dominio(self, client: TestClient):
        \"\"\"
        Test protección de datos sensibles específicos de tu dominio.
        ⚠️ EJEMPLOS:
        - Clínica dental: historias clínicas, diagnósticos
        - Rent-a-car: datos de licencias, historial crediticio
        - Spa: datos médicos de contraindicaciones
        \"\"\"
        # ⚠️ VERIFICAR que datos sensibles específicos están protegidos
        pass

    def test_auditoria_acceso_tu_dominio(self, client: TestClient):
        \"\"\"
        Test auditoría de acceso específica de tu dominio.
        ⚠️ CADA dominio debe registrar accesos a datos críticos específicos.
        \"\"\"
        # ⚠️ VERIFICAR que se registran accesos a datos críticos de tu dominio
        pass

    def test_session_timeout_tu_dominio(self, client: TestClient):
        \"\"\"
        Test timeout de sesión apropiado para tu dominio.
        ⚠️ DIFERENTES dominios pueden requerir diferentes tiempos:
        - Clínica dental: sesiones más largas para consultas
        - Sistema bancario: sesiones cortas por seguridad
        \"\"\"
        # ⚠️ VERIFICAR timeout apropiado para tu contexto específico
        pass
```

---

## 🚨 **VERIFICACIÓN DE IMPLEMENTACIÓN FICHA 3147247**

### **✅ CRITERIOS ESPECÍFICOS DE EVALUACIÓN:**

1. **🎭 Roles específicos del dominio:**

   - Tipos de usuarios reflejan tu industria específica
   - Permisos son realistas para tu contexto de negocio
   - Jerarquías son apropiadas para tu dominio

2. **🔐 Casos de seguridad únicos:**

   - Tests protegen datos específicos de tu industria
   - Validaciones son apropiadas para tu tipo de negocio
   - Auditoría cubre aspectos críticos de tu dominio

3. **📝 Datos de prueba contextuales:**
   - Usuarios de test tienen perfiles realistas
   - Credenciales siguen patrones de tu industria
   - Información adicional es relevante para tu contexto

### **❌ SERÁ MARCADO COMO INCORRECTO:**

- Roles genéricos como \"user\", \"admin\" sin contexto
- Tests de autenticación que sirven para cualquier dominio
- Datos de prueba no específicos de tu industria
- Casos de seguridad genéricos sin consideraciones del dominio

---

## 💡 **EJEMPLOS DE DIFERENCIACIÓN POR DOMINIO**

### **BONILLA DIAZ (Clínica Dental):**

```python
def test_dental_acceso_historia_clinica(self):
    \"\"\"Dentista puede acceder a historia clínica de sus pacientes.\"\"\"
    # Verificar acceso autorizado a expedientes médicos

def test_dental_paciente_solo_sus_datos(self):
    \"\"\"Paciente solo puede ver sus propios datos médicos.\"\"\"
    # Protección de privacidad médica específica
```

### **MUÑOZ ZABALA (Rent a Car):**

```python
def test_rental_operador_gestion_reservas(self):
    \"\"\"Operador puede gestionar reservas de su sucursal.\"\"\"
    # Verificar permisos de gestión vehicular

def test_rental_cliente_solo_sus_reservas(self):
    \"\"\"Cliente solo puede ver sus propias reservas.\"\"\"
    # Protección de datos de alquiler específica
```

### **AMAYA PATIÑO (Academia Música):**

```python
def test_music_profesor_acceso_estudiantes(self):
    \"\"\"Profesor puede ver progreso de sus estudiantes.\"\"\"
    # Verificar acceso académico específico

def test_music_estudiante_solo_sus_clases(self):
    \"\"\"Estudiante solo puede ver sus propias clases y progreso.\"\"\"
    # Protección de información académica personal
```

---

## 🎯 **ENTREGABLES ESPECÍFICOS FICHA 3147247**

1. **📁 Tests de autenticación** específicos para roles de tu dominio
2. **🔐 Tests de autorización** con permisos realistas de tu industria
3. **🛡️ Tests de seguridad** para datos sensibles de tu contexto
4. **📊 Cobertura del 90%** en flujos de autenticación específicos
5. **📋 Documentación** de roles y permisos específicos de tu dominio

### **📈 Métricas de evaluación:**

```bash
# ⚠️ Ejecutar con tu prefijo específico
pytest tests/test_tu_dominio_auth.py -v --tb=short
coverage run -m pytest tests/test_tu_dominio_auth.py
coverage report --include=\"*auth*tu_dominio*\"

# Verificar roles específicos
pytest -k \"tu_dominio and rol\" -v
```

**Recuerda: En la FICHA 3147247, cada test de autenticación debe reflejar roles y permisos realistas de tu industria específica. ¡La seguridad debe tener sentido en tu contexto de negocio!**
