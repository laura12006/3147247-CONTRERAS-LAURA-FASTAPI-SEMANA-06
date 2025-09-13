# 📚 Prácticas Semana 6 - FICHA 3147247

## 🎯 **METODOLOGÍA PERSONALIZADA ESPECÍFICA**

Cada práctica está diseñada para que cada estudiante de la **FICHA 3147247** trabaje con un dominio de negocio completamente único, desarrollando habilidades de testing profesional específicas para su contexto.

---

## 📋 **ÍNDICE DE PRÁCTICAS PERSONALIZADAS**

### **🧪 Práctica 19: Pytest Setup Personalizado**

- **📁 Archivo:** [`19-pytest-setup-ficha-3147247.md`](./19-pytest-setup-ficha-3147247.md)
- **⏱️ Tiempo:** 90 minutos
- **🎯 Objetivo:** Configurar pytest con estructura específica para tu dominio
- **🔑 Entregables:**
  - Configuración personalizada con tu prefijo específico
  - Tests básicos únicos para tu contexto de negocio
  - Fixtures específicas con datos reales de tu industria

### **🚀 Práctica 20: Testing de Endpoints Específicos**

- **📁 Archivo:** [`20-endpoint-testing-ficha-3147247.md`](./20-endpoint-testing-ficha-3147247.md)
- **⏱️ Tiempo:** 90 minutos
- **🎯 Objetivo:** Implementar tests CRUD específicos para tu entidad principal
- **🔑 Entregables:**
  - Tests de endpoints únicos para tu dominio
  - Validaciones específicas de tu industria
  - Casos edge realistas para tu contexto

### **🔐 Práctica 21: Testing de Autenticación Contextualizada**

- **📁 Archivo:** [`21-authentication-testing-ficha-3147247.md`](./21-authentication-testing-ficha-3147247.md)
- **⏱️ Tiempo:** 90 minutos
- **🎯 Objetivo:** Tests de auth con roles específicos de tu dominio
- **🔑 Entregables:**
  - Tests de roles únicos para tu industria
  - Validaciones de permisos específicas
  - Casos de seguridad apropiados para tu contexto

### **📊 Práctica 22: Coverage y Calidad Personalizada**

- **📁 Archivo:** [`22-coverage-quality-ficha-3147247.md`](./22-coverage-quality-ficha-3147247.md)
- **⏱️ Tiempo:** 90 minutos
- **🎯 Objetivo:** Métricas de calidad específicas para tu dominio
- **🔑 Entregables:**
  - KPIs específicos de tu industria
  - Reportes contextualizados para tu negocio
  - Recomendaciones específicas de mejora

---

## 🚨 **METODOLOGÍA PERSONALIZADA FICHA 3147247**

### **✅ CADA PRÁCTICA GARANTIZA:**

1. **🎭 Contexto único:** Cada estudiante trabaja con un dominio empresarial diferente
2. **📝 Datos específicos:** Tests usan información realista de cada industria
3. **🔍 Trazabilidad:** Nombres de archivos, clases y métodos incluyen prefijos únicos
4. **💡 Comprensión:** Casos de prueba requieren entender el contexto específico

### **🔍 CRITERIOS DE EVALUACIÓN:**

- **Prefijos únicos:** Cada dominio tiene prefijo específico obligatorio
- **Validación de contexto:** Tests deben reflejar la industria asignada
- **Comparación cruzada:** Código idéntico entre estudiantes es detectado
- **Revisión manual:** Instructor verifica comprensión del dominio específico

---

## 💡 **EJEMPLOS DE DIFERENCIACIÓN**

### **BONILLA DIAZ (Clínica Dental) - `dental_`**

```python
class TestDentalAuth:
    def test_dental_paciente_registro(self):
        """Test registro paciente con historia clínica."""

def test_dental_agendar_cita_urgencia(self):
    """Test cita de urgencia dental."""
```

### **MUÑOZ ZABALA (Rent a Car) - `rental_`**

```python
class TestRentalAuth:
    def test_rental_cliente_validacion_licencia(self):
        """Test validación licencia de conducir."""

def test_rental_verificar_disponibilidad_vehiculo(self):
    """Test disponibilidad vehicular en tiempo real."""
```

### **AMAYA PATIÑO (Academia Música) - `music_`**

```python
class TestMusicAuth:
    def test_music_estudiante_inscripcion(self):
        """Test inscripción estudiante música."""

def test_music_horarios_profesor_instrumento(self):
    """Test horarios específicos por instrumento."""
```

---

## 📈 **PROGRESIÓN DE APRENDIZAJE**

### **Práctica 19 → 20:**

- De configuración básica a tests funcionales específicos
- De estructura genérica a implementación contextualizada

### **Práctica 20 → 21:**

- De tests de funcionalidad a tests de seguridad
- De validaciones básicas a roles empresariales específicos

### **Práctica 21 → 22:**

- De tests individuales a métricas de calidad
- De casos aislados a visión integral del sistema

---

## 🎯 **EVALUACIÓN INTEGRAL FICHA 3147247**

### **📊 Criterios de evaluación:**

| Aspecto                       | Peso | Descripción                                               |
| ----------------------------- | ---- | --------------------------------------------------------- |
| **Especificidad del dominio** | 30%  | Tests reflejan claramente el contexto de negocio asignado |
| **Cobertura funcional**       | 25%  | Tests cubren funcionalidades críticas del dominio         |
| **Calidad técnica**           | 25%  | Código bien estructurado y siguiendo mejores prácticas    |
| **Comprensión del contexto**  | 20%  | Demuestra entendimiento del dominio empresarial           |

### **🏆 Entregables finales:**

1. **📁 Suite completa de tests** específicos para tu dominio
2. **📊 Reporte de cobertura** con métricas contextualizadas
3. **📋 Documentación** de decisiones específicas de tu industria
4. **💡 Propuestas de mejora** basadas en tu contexto empresarial

---

## 🚀 **COMANDO DE EJECUCIÓN COMPLETA**

```bash
# Ejecutar todas las prácticas específicas de tu dominio
pytest tests/test_tu_dominio_* -v --tb=short

# Generar reporte completo personalizado
python scripts/reporte_calidad_tu_dominio.py

# Verificar implementación correcta
pytest --collect-only | grep "tu_prefijo_específico"
```

**Recuerda: En la FICHA 3147247, cada línea de código debe contar la historia específica de tu dominio de negocio. ¡Implementaciones personalizadas y profesionales!**
