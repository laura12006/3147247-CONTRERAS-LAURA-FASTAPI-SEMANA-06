# 🚀 GUÍA RÁPIDA INSTRUCTOR - FICHA 3147247 - SEMANA 6

## ⏱️ **PROTOCOLO DE CLASE (6 HORAS EXACTAS)**

### **Pre-clase (15 min antes):**

1. ✅ Verificar que todos tengan su dominio asignado
2. ✅ Tener lista de dominios ficha 3147247 a mano
3. ✅ Preparar ejemplos específicos por tipo de negocio
4. ✅ Configurar herramientas de verificación anti-copy-paste

---

## 👥 **CHEAT SHEET DOMINIOS FICHA 3147247**

### **Servicios de Salud/Bienestar:**

- BONILLA DIAZ → 🦷 Clínica Dental (`dental_`)
- OSPINA ARIZA → 💄 Centro Estético (`estetica_`)
- MONROY MALAVER → 🧘 Spa (`spa_`)
- AVELLA FONSECA → 🧠 Psicología (`psych_`)
- MACIAS ARIAS → 🥗 Nutrición (`nutri_`)

### **Servicios Técnicos/Reparaciones:**

- CORTES BAQUERO → 🧪 Laboratorio (`lab_`)
- BELTRAN RODRIGUEZ → 🔧 Plomería (`plumber_`)
- FONSECA GOMEZ → ⚡ Electricidad (`electric_`)
- MANRIQUE TORRES → 🔑 Cerrajería (`keys_`)
- MEDRANO RODRIGUEZ → 💻 Reparación PC (`tech_`)

### **Servicios de Limpieza/Mantenimiento:**

- RODRIGUEZ CRISTO → 🚗 Autolavado (`wash_`)
- MUÑOZ CONTRERAS → 👕 Lavandería (`laundry_`)
- GARCIA GUEVARA → 🧽 Limpieza (`clean_`)
- MORALES LOPEZ → 🐕 Mascotas Grooming (`groom_`)

### **Educación/Academia:**

- AMAYA PATIÑO → 🎵 Academia Música (`music_`)
- TRIVIÑO LOPEZ → 💃 Academia Baile (`dance_`)
- TRAVIEZO MIJARES → 🗣️ Academia Idiomas (`lang_`)

### **Eventos/Entretenimiento:**

- MARTINEZ TRILLOS → 📸 Fotografía (`photo_`)
- BAQUERO VILLARRAGA → 🎉 Eventos (`event_`)
- VELANDIA ROJAS → 🍽️ Catering (`catering_`)

### **Otros Servicios:**

- MUÑOZ ZABALA → 🚙 Rent a Car (`rental_`)
- GODOY GOMEZ → ⚰️ Funeraria (`funeral_`)
- SIERRA ROJAS → 📦 Courier (`courier_`)
- TANGARIFE MARTINEZ → 🛡️ Seguridad (`security_`)

---

## 🔍 **CHECKLIST DE VERIFICACIÓN POR ESTUDIANTE**

### **✅ Durante recorrido individual (cada 20 min):**

**Para estudiantes de servicios de salud:**

- "¿Cómo validas la edad del paciente/cliente?"
- "¿Qué tests de horarios tiene sentido para tu negocio?"
- "¿Cómo manejas historiales médicos en tus tests?"

**Para estudiantes de servicios técnicos:**

- "¿Cómo testeas la disponibilidad de materiales/repuestos?"
- "¿Qué validaciones de urgencia/prioridad implementas?"
- "¿Cómo verificas la calidad del servicio técnico?"

**Para estudiantes de educación:**

- "¿Cómo testeas la capacidad máxima de clases?"
- "¿Qué validaciones de nivel/experiencia tienes?"
- "¿Cómo manejas la programación de horarios?"

**Para estudiantes de eventos/entretenimiento:**

- "¿Cómo testeas la disponibilidad de fechas?"
- "¿Qué validaciones de equipos/recursos tienes?"
- "¿Cómo manejas cancelaciones y reprogramaciones?"

---

## 🚨 **SEÑALES DE COPY-PASTE A DETECTAR**

### **✅ CÓDIGO ESPECÍFICO CORRECTO:**

```python
# Cada dominio tiene su contexto único
def test_create_paciente_dental(self, client):  # BONILLA
def test_create_tratamiento_estetico(self, client):  # OSPINA
def test_create_muestra_laboratorio(self, client):  # CORTES
def test_create_servicio_autolavado(self, client):  # RODRIGUEZ
```

### **❌ CÓDIGO GENÉRICO SOSPECHOSO:**

```python
# Muy genérico - posible copia
def test_create_user(self, client):
def test_create_item(self, client):
def test_create_product(self, client):
```

### **🚨 CÓDIGO IDÉNTICO - COPY-PASTE CONFIRMADO:**

```python
# Si dos estudiantes tienen exactamente esto:
data = {"name": "John", "email": "john@test.com"}
# ¡ALERTA INMEDIATA!
```

---

## 🔧 **COMANDOS DE VERIFICACIÓN RÁPIDA**

### **Verificar estructura de tests por estudiante:**

```bash
# En el directorio del estudiante
find . -name "test_*.py" -exec grep -l "test_" {} \;

# Verificar prefijos específicos
grep -r "dental_" tests/     # Para BONILLA
grep -r "estetica_" tests/   # Para OSPINA
grep -r "lab_" tests/        # Para CORTES
```

### **Detectar código duplicado:**

```bash
# Comparar archivos de test entre estudiantes
diff estudiante1/tests/ estudiante2/tests/

# Buscar patrones idénticos
grep -r "def test_create_" */tests/ | sort
```

---

## 💡 **PREGUNTAS TIPO POR DOMINIO**

### **🦷 Para BONILLA (Clínica Dental):**

- "¿Qué validaciones específicas necesita un paciente dental?"
- "¿Cómo testeas los diferentes tipos de tratamientos?"
- "¿Qué casos de error son únicos en odontología?"

### **💄 Para OSPINA (Centro Estético):**

- "¿Cómo validas los tipos de piel en tus tests?"
- "¿Qué pruebas de duración de tratamientos implementas?"
- "¿Cómo testeas las reacciones alérgicas?"

### **🧪 Para CORTES (Laboratorio):**

- "¿Cómo aseguras códigos únicos de muestras?"
- "¿Qué validaciones de urgencia médica tienes?"
- "¿Cómo testeas los tiempos de procesamiento?"

### **🚗 Para RODRIGUEZ (Autolavado):**

- "¿Cómo testeas los diferentes tipos de vehículos?"
- "¿Qué validaciones de servicios adicionales tienes?"
- "¿Cómo manejas los tiempos de lavado en tests?"

---

## ⏰ **CRONÓMETRO DE CLASE - 6 HORAS**

### **Bloque 1: Setup + Configuración (90 min)**

- **00:00-00:15:** Explicación metodología ficha 3147247
- **00:15-00:30:** Asignación y verificación de dominios
- **00:30-01:15:** Setup pytest personalizado por dominio
- **01:15-01:30:** Verificación individual primer test

### **Bloque 2: Testing Endpoints (90 min)**

- **01:30-02:00:** Implementación tests CRUD específicos
- **02:00-02:30:** Tests de validación por dominio
- **02:30-03:00:** Tests de casos de error únicos

### **Bloque 3: Testing Avanzado (90 min)**

- **03:00-03:30:** Tests de lógica de negocio específica
- **03:30-04:00:** Tests de autenticación personalizada
- **04:00-04:30:** Integración con fixtures específicas

### **Bloque 4: Cobertura y Calidad (90 min)**

- **04:30-05:00:** Medición cobertura por módulo
- **05:00-05:30:** Refactoring y organización
- **05:30-06:00:** Verificación final y documentación

---

## 🎯 **OBJETIVOS VERIFICACIÓN FINAL**

### **Cada estudiante debe demostrar:**

1. **✅ Tests específicos funcionando** para su dominio único
2. **✅ Cobertura >80%** en su módulo principal
3. **✅ Casos de prueba únicos** que no existen en otros dominios
4. **✅ Validaciones específicas** del tipo de negocio asignado
5. **✅ Estructura profesional** adaptada a su contexto

### **✅ Verificar que NO hay:**

- Código idéntico entre estudiantes
- Tests genéricos sin personalizar
- Módulos con nombres incorrectos
- Cobertura inferior al 80%

---

## 🚨 **PROTOCOLO ANTI-COPY-PASTE**

### **Si detectas copia:**

1. **Primera vez:**

   - Parar inmediatamente
   - Explicar diferencias entre dominios
   - Obligar a rehacer con contexto específico
   - Marcar para seguimiento especial

2. **Segunda vez:**

   - Registro formal en evaluación
   - Pérdida automática 50% nota semana
   - Reunión con coordinación académica

3. **Código idéntico entre dos estudiantes:**
   - Ambos pierden 50% de la nota
   - Investigación de responsabilidad
   - Compromiso escrito anti-copy-paste

---

## 🎉 **MENSAJE DE CIERRE FICHA 3147247**

"¡Felicitaciones! Cada uno ha desarrollado una suite de tests única para su dominio específico. Esto los diferencia profesionalmente y les da experiencia real en testing contextualizado. Sus implementaciones no pueden ser copiadas porque son específicas de su tipo de negocio. ¡Excelente trabajo, ficha 3147247!"

---

## 📊 **MÉTRICAS DE ÉXITO ESPERADAS**

- **100%** estudiantes con dominio asignado implementado
- **>90%** estudiantes con cobertura >80%
- **0%** casos de copy-paste detectados
- **100%** tests específicos por dominio funcionando
- **Diferenciación completa** entre todas las implementaciones

**¡La ficha 3147247 será referente en testing personalizado!** 🚀
