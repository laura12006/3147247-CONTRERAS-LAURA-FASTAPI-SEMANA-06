# Práctica 22: Coverage y Calidad - FICHA 3147247 📊

## 🎯 Objetivo

Implementar medición de cobertura y mejora de calidad de código con métricas específicas para cada dominio de negocio de la **FICHA 3147247**, enfocándose en KPIs únicos por industria.

## ⏱️ Tiempo: 90 minutos

## 🚨 **METODOLOGÍA FICHA 3147247: CALIDAD CONTEXTUALIZADA**

### **📊 MÉTRICAS ESPECÍFICAS POR DOMINIO:**

Cada industria tiene **diferentes aspectos críticos para medir**:

- **Clínica Dental**: Cobertura en funciones de diagnóstico, seguridad de datos médicos
- **Rent a Car**: Cobertura en gestión de disponibilidad, validaciones de seguridad vehicular
- **Spa**: Cobertura en programación de citas, gestión de tratamientos
- **Academia Música**: Cobertura en seguimiento académico, gestión de horarios

**Tu medición debe reflejar lo crítico de TU dominio específico.**

---

## 📋 Pre-requisitos

- ✅ Prácticas 19, 20 y 21 completadas
- ✅ Suite de tests específicos de tu dominio funcionando
- ✅ Base de datos de testing configurada
- ✅ Coverage instalado y configurado

## 🚀 Desarrollo Paso a Paso

### Paso 1: Configuración de Coverage Específica (20 min)

#### **⚠️ CREAR configuración personalizada para tu dominio**

Crear archivo: `.coveragerc`

```ini
[run]
# ⚠️ PERSONALIZAR rutas según tu estructura de dominio
source = app/
omit =
    app/tests/*
    app/config/*
    app/__init__.py
    # ⚠️ AGREGAR omisiones específicas de tu dominio

[report]
# ⚠️ PERSONALIZAR según las funciones críticas de tu dominio
precision = 2
show_missing = True
skip_covered = False

# ⚠️ CAMBIAR nombres según tu dominio específico
include =
    app/models/tu_dominio_*
    app/services/tu_dominio_*
    app/routes/tu_dominio_*
    app/auth/tu_dominio_*

[html]
# ⚠️ PERSONALIZAR directorio de reportes
directory = coverage_reports/tu_dominio_htmlcov
title = Coverage Report - Tu Dominio Específico

[xml]
output = coverage_reports/tu_dominio_coverage.xml
```

#### **Crear script de análisis específico: `scripts/coverage_tu_dominio.py`**

```python
#!/usr/bin/env python3
\"\"\"
Script de análisis de cobertura específico para tu dominio.
⚠️ PERSONALIZAR completamente según tu contexto de negocio.
\"\"\"

import subprocess
import json
import os
from pathlib import Path

class TuDominioCoverageAnalyzer:
    \"\"\"
    Analizador de cobertura específico para tu dominio de negocio.
    ⚠️ RENOMBRAR clase según tu dominio específico.
    \"\"\"

    def __init__(self):
        self.dominio = \"tu_dominio_especifico\"  # ⚠️ CAMBIAR
        self.funciones_criticas = [
            # ⚠️ LISTAR funciones críticas específicas de tu dominio
            # Ejemplo clínica dental:
            # \"crear_historia_clinica\",
            # \"agendar_cita\",
            # \"registrar_tratamiento\"

            # Ejemplo rent-a-car:
            # \"verificar_disponibilidad\",
            # \"crear_reserva\",
            # \"procesar_devolucion\"

            # ⚠️ TUS FUNCIONES CRÍTICAS aquí:
        ]

    def ejecutar_tests_criticos(self):
        \"\"\"Ejecutar tests de funciones críticas de tu dominio.\"\"\"
        comando = [
            \"coverage\", \"run\", \"-m\", \"pytest\",
            f\"tests/test_{self.dominio}_*\",  # ⚠️ PERSONALIZAR patrón
            \"-v\", \"--tb=short\"
        ]

        resultado = subprocess.run(comando, capture_output=True, text=True)
        return resultado.returncode == 0

    def analizar_cobertura_critica(self):
        \"\"\"Analizar cobertura de funciones críticas específicas.\"\"\"
        # Generar reporte JSON
        subprocess.run([\"coverage\", \"json\", \"-o\", f\"coverage_{self.dominio}.json\"])

        with open(f\"coverage_{self.dominio}.json\", \"r\") as f:
            data = json.load(f)

        return self._evaluar_cobertura_dominio(data)

    def _evaluar_cobertura_dominio(self, data):
        \"\"\"
        Evaluar cobertura específica para tu dominio.
        ⚠️ PERSONALIZAR criterios según tu industria.
        \"\"\"
        cobertura_total = data.get(\"totals\", {}).get(\"percent_covered\", 0)

        # ⚠️ CRITERIOS específicos para tu dominio
        criterios = {
            \"cobertura_minima\": 85,  # Ajustar según criticidad de tu dominio
            \"funciones_criticas_100\": True,  # Funciones críticas al 100%
            \"endpoints_principales\": 90,  # Endpoints principales bien cubiertos
        }

        return {
            \"cobertura_total\": cobertura_total,
            \"cumple_criterios\": cobertura_total >= criterios[\"cobertura_minima\"],
            \"funciones_criticas_ok\": self._verificar_funciones_criticas(data),
            \"recomendaciones\": self._generar_recomendaciones_dominio(data)
        }

    def _verificar_funciones_criticas(self, data):
        \"\"\"
        Verificar cobertura de funciones críticas específicas de tu dominio.
        \"\"\"
        # ⚠️ IMPLEMENTAR verificación específica
        return True

    def _generar_recomendaciones_dominio(self, data):
        \"\"\"
        Generar recomendaciones específicas para tu dominio.
        \"\"\"
        recomendaciones = []

        # ⚠️ AGREGAR recomendaciones específicas según tu contexto
        # Ejemplo clínica dental:
        # \"Mejorar cobertura en validaciones de historia clínica\"
        # \"Agregar tests para casos de emergencia médica\"

        # Ejemplo rent-a-car:
        # \"Mejorar cobertura en verificación de disponibilidad vehicular\"
        # \"Agregar tests para casos de devolución tardía\"

        return recomendaciones

# Script principal
if __name__ == \"__main__\":
    analyzer = TuDominioCoverageAnalyzer()

    print(f\"🔍 Analizando cobertura para dominio: {analyzer.dominio}\")

    if analyzer.ejecutar_tests_criticos():
        resultado = analyzer.analizar_cobertura_critica()

        print(f\"📊 Cobertura total: {resultado['cobertura_total']:.2f}%\")
        print(f\"✅ Cumple criterios: {resultado['cumple_criterios']}\")
        print(f\"🎯 Funciones críticas OK: {resultado['funciones_criticas_ok']}\")

        if resultado['recomendaciones']:
            print(\"\\n💡 Recomendaciones específicas:\")
            for rec in resultado['recomendaciones']:
                print(f\"  - {rec}\")
    else:
        print(\"❌ Error ejecutando tests críticos\")
```

### Paso 2: Análisis de Funciones Críticas del Dominio (25 min)

#### **⚠️ CREAR tests específicos para funciones críticas**

Crear archivo: `tests/test_tu_dominio_criticas.py`

```python
# ⚠️ RENOMBRAR según tu dominio específico

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

class TestTuDominioFuncionesCriticas:
    \"\"\"
    Tests específicos para funciones críticas de tu dominio.
    ⚠️ ESTAS son las funciones que DEBEN tener 100% de cobertura.
    \"\"\"

    def test_funcion_critica_1_tu_dominio(self, client: TestClient, db: Session):
        \"\"\"
        Test función crítica #1 específica de tu dominio.
        ⚠️ EJEMPLOS por dominio:
        - Clínica dental: validar_historia_clinica
        - Rent-a-car: verificar_disponibilidad_vehiculo
        - Spa: validar_contraindicaciones_tratamiento
        - Academia música: verificar_prerequisitos_curso
        \"\"\"
        # ⚠️ IMPLEMENTAR test específico para tu función más crítica

        # Caso exitoso
        datos_validos = {
            # ⚠️ DATOS específicos para tu función crítica
        }

        # Casos de error específicos de tu dominio
        datos_invalidos = [
            # ⚠️ CASOS de error específicos de tu industria
        ]

        # ⚠️ VERIFICAR todos los caminos posibles de tu función crítica

    def test_funcion_critica_2_casos_limite(self, client: TestClient, db: Session):
        \"\"\"
        Test casos límite de segunda función crítica.
        ⚠️ CADA dominio tiene diferentes casos límite:
        - Clínica dental: paciente menor sin tutor legal
        - Rent-a-car: reserva de último minuto con poca disponibilidad
        - Spa: tratamiento con múltiples contraindicaciones
        \"\"\"
        # ⚠️ IMPLEMENTAR casos límite específicos de tu dominio
        pass

    def test_funcion_critica_3_seguridad(self, client: TestClient, db: Session):
        \"\"\"
        Test aspectos de seguridad de función crítica.
        ⚠️ ASPECTOS de seguridad específicos por dominio:
        - Clínica dental: protección de datos médicos sensibles
        - Rent-a-car: validación de identidad y licencias
        - Spa: protección de información médica del cliente
        \"\"\"
        # ⚠️ IMPLEMENTAR tests de seguridad específicos
        pass

    @pytest.mark.performance
    def test_funcion_critica_performance(self, client: TestClient, db: Session):
        \"\"\"
        Test performance de función crítica bajo carga.
        ⚠️ PERFORMANCE crítica específica por dominio:
        - Clínica dental: consulta rápida de historias clínicas
        - Rent-a-car: verificación rápida de disponibilidad
        - Spa: programación eficiente de citas
        \"\"\"
        import time

        inicio = time.time()

        # ⚠️ EJECUTAR función crítica múltiples veces
        for i in range(100):  # Ajustar según tu contexto
            # Llamar función crítica de tu dominio
            pass

        fin = time.time()
        tiempo_total = fin - inicio

        # ⚠️ VERIFICAR que cumple con SLA específico de tu industria
        # Ejemplo: operaciones médicas < 2 segundos
        # Ejemplo: verificación vehicular < 1 segundo
        assert tiempo_total < 2.0  # Ajustar según tu dominio
```

### Paso 3: Métricas de Calidad Específicas del Dominio (25 min)

#### **⚠️ CREAR métricas personalizadas para tu industria**

Crear archivo: `tests/test_tu_dominio_calidad.py`

```python
import pytest
from fastapi.testclient import TestClient
import ast
import inspect

class TestTuDominioCalidad:
    \"\"\"
    Tests de calidad específicos para tu dominio de negocio.
    ⚠️ MÉTRICAS que importan en tu industria específica.
    \"\"\"

    def test_complejidad_funciones_criticas_tu_dominio(self):
        \"\"\"
        Test complejidad ciclomática de funciones críticas.
        ⚠️ DIFERENTES dominios toleran diferentes complejidades:
        - Sistemas médicos: baja complejidad por seguridad
        - Sistemas financieros: complejidad moderada controlada
        - Sistemas educativos: complejidad baja para mantenibilidad
        \"\"\"
        # ⚠️ IMPORTAR módulos específicos de tu dominio
        from app.services import tu_dominio_service

        funciones_criticas = [
            # ⚠️ LISTAR funciones críticas específicas
        ]

        for nombre_funcion in funciones_criticas:
            funcion = getattr(tu_dominio_service, nombre_funcion, None)
            if funcion:
                complejidad = self._calcular_complejidad(funcion)

                # ⚠️ LÍMITE según criticidad en tu dominio
                limite_complejidad = 10  # Ajustar según tu contexto
                assert complejidad <= limite_complejidad, f\"{nombre_funcion} muy compleja: {complejidad}\"

    def test_documentacion_funciones_criticas(self):
        \"\"\"
        Test documentación de funciones críticas específicas.
        ⚠️ CRÍTICO en dominios regulados como salud, finanzas.
        \"\"\"
        from app.services import tu_dominio_service

        funciones_criticas = [
            # ⚠️ TUS funciones críticas
        ]

        for nombre_funcion in funciones_criticas:
            funcion = getattr(tu_dominio_service, nombre_funcion, None)
            if funcion:
                docstring = inspect.getdoc(funcion)

                # ⚠️ VERIFICAR documentación específica requerida en tu dominio
                assert docstring is not None, f\"{nombre_funcion} sin documentación\"
                assert len(docstring) > 50, f\"{nombre_funcion} documentación insuficiente\"

                # ⚠️ VERIFICAR elementos específicos según tu industria
                # Ejemplo clínica dental: debe mencionar consideraciones médicas
                # Ejemplo financiero: debe mencionar regulaciones aplicables

    def test_validaciones_entrada_tu_dominio(self, client: TestClient):
        \"\"\"
        Test robustez de validaciones específicas de tu dominio.
        ⚠️ VALIDACIONES críticas específicas por industria.
        \"\"\"
        # ⚠️ DATOS maliciosos específicos para tu dominio
        casos_maliciosos = [
            # Ejemplo clínica dental:
            # {\"historia_clinica\": \"<script>alert('xss')</script>\"},
            # {\"diagnostico\": \"../../etc/passwd\"},

            # Ejemplo rent-a-car:
            # {\"numero_licencia\": \"'; DROP TABLE vehiculos; --\"},
            # {\"fechas\": \"1900-01-01\"},  # Fecha imposible

            # ⚠️ TUS casos maliciosos específicos:
        ]

        for caso in casos_maliciosos:
            response = client.post(\"/tu_endpoint/\", json=caso)
            # ⚠️ DEBE rechazar con error apropiado
            assert response.status_code in [400, 422], f\"Caso malicioso aceptado: {caso}\"

    def test_logs_auditoria_tu_dominio(self, client: TestClient, caplog):
        \"\"\"
        Test que operaciones críticas generen logs de auditoría.
        ⚠️ CRÍTICO en dominios regulados.
        \"\"\"
        # ⚠️ EJECUTAR operación crítica de tu dominio
        operacion_critica_data = {
            # ⚠️ DATOS para operación que debe ser auditada
        }

        response = client.post(\"/tu_endpoint_critico/\", json=operacion_critica_data)

        # ⚠️ VERIFICAR que se generó log de auditoría apropiado
        logs_auditoria = [record for record in caplog.records
                         if \"audit\" in record.getMessage().lower()]

        assert len(logs_auditoria) > 0, \"Operación crítica sin log de auditoría\"

        # ⚠️ VERIFICAR que el log contiene información específica requerida
        log_mensaje = logs_auditoria[0].getMessage()
        # Verificaciones específicas según tu dominio

    def _calcular_complejidad(self, funcion):
        \"\"\"Calcular complejidad ciclomática básica.\"\"\"
        try:
            codigo_fuente = inspect.getsource(funcion)
            arbol = ast.parse(codigo_fuente)

            # Contar nodos de decisión
            decisiones = 0
            for nodo in ast.walk(arbol):
                if isinstance(nodo, (ast.If, ast.For, ast.While, ast.With)):
                    decisiones += 1
                elif isinstance(nodo, ast.BoolOp):
                    decisiones += len(nodo.values) - 1

            return decisiones + 1  # +1 por el camino lineal
        except:
            return 0
```

### Paso 4: Reportes Específicos del Dominio (20 min)

#### **⚠️ CREAR reportes personalizados para tu contexto**

Crear archivo: `scripts/reporte_calidad_tu_dominio.py`

```python
#!/usr/bin/env python3
\"\"\"
Generador de reportes de calidad específicos para tu dominio.
⚠️ PERSONALIZAR métricas según tu industria.
\"\"\"

import json
import subprocess
from datetime import datetime
from pathlib import Path

class ReporteTuDominioCalidad:
    \"\"\"
    Generador de reportes específicos para tu dominio de negocio.
    \"\"\"

    def __init__(self):
        self.dominio = \"tu_dominio_especifico\"  # ⚠️ CAMBIAR
        self.metricas_criticas = [
            # ⚠️ MÉTRICAS específicas importantes en tu industria
            # Ejemplo clínica dental:
            # \"cobertura_validaciones_medicas\",
            # \"tiempo_respuesta_emergencias\",
            # \"seguridad_datos_pacientes\"

            # Ejemplo rent-a-car:
            # \"cobertura_validaciones_vehiculares\",
            # \"tiempo_respuesta_disponibilidad\",
            # \"seguridad_datos_clientes\"

            # ⚠️ TUS métricas críticas:
        ]

    def generar_reporte_completo(self):
        \"\"\"Generar reporte completo de calidad para tu dominio.\"\"\"
        print(f\"📊 Generando reporte de calidad para {self.dominio}...\")

        # Ejecutar tests y coverage
        self._ejecutar_suite_completa()

        # Recopilar métricas
        metricas = self._recopilar_metricas_dominio()

        # Generar reporte HTML personalizado
        self._generar_html_personalizado(metricas)

        # Mostrar resumen en consola
        self._mostrar_resumen_dominio(metricas)

    def _ejecutar_suite_completa(self):
        \"\"\"Ejecutar suite completa de tests específicos.\"\"\"
        comandos = [
            [\"coverage\", \"run\", \"-m\", \"pytest\", f\"tests/test_{self.dominio}_*\", \"-v\"],
            [\"coverage\", \"html\", \"-d\", f\"coverage_reports/{self.dominio}_html\"],
            [\"coverage\", \"json\", \"-o\", f\"coverage_{self.dominio}.json\"]
        ]

        for comando in comandos:
            subprocess.run(comando, capture_output=True)

    def _recopilar_metricas_dominio(self):
        \"\"\"Recopilar métricas específicas de tu dominio.\"\"\"
        with open(f\"coverage_{self.dominio}.json\", \"r\") as f:
            coverage_data = json.load(f)

        return {
            \"timestamp\": datetime.now().isoformat(),
            \"dominio\": self.dominio,
            \"cobertura_total\": coverage_data.get(\"totals\", {}).get(\"percent_covered\", 0),
            \"funciones_criticas\": self._analizar_funciones_criticas(coverage_data),
            \"metricas_especificas\": self._calcular_metricas_especificas(),
            \"recomendaciones\": self._generar_recomendaciones_especificas()
        }

    def _analizar_funciones_criticas(self, coverage_data):
        \"\"\"Analizar cobertura de funciones críticas específicas.\"\"\"
        # ⚠️ IMPLEMENTAR análisis específico de tu dominio
        return {
            \"total_funciones_criticas\": len(self.metricas_criticas),
            \"cobertura_promedio_criticas\": 95.0,  # Calcular real
            \"funciones_sin_cobertura\": []  # Identificar reales
        }

    def _calcular_metricas_especificas(self):
        \"\"\"Calcular métricas específicas de tu industria.\"\"\"
        # ⚠️ IMPLEMENTAR cálculos específicos de tu dominio
        return {
            \"metrica_1\": 85.5,  # Ejemplo: validaciones específicas
            \"metrica_2\": 92.3,  # Ejemplo: performance crítica
            \"metrica_3\": 78.9   # Ejemplo: seguridad específica
        }

    def _generar_recomendaciones_especificas(self):
        \"\"\"Generar recomendaciones específicas para tu dominio.\"\"\"
        return [
            # ⚠️ AGREGAR recomendaciones específicas según tu análisis
            f\"Mejorar cobertura en validaciones críticas de {self.dominio}\",
            f\"Optimizar performance en operaciones principales de {self.dominio}\",
            f\"Reforzar seguridad en datos sensibles de {self.dominio}\"
        ]

    def _generar_html_personalizado(self, metricas):
        \"\"\"Generar reporte HTML personalizado para tu dominio.\"\"\"
        html_content = f\"\"\"
        <!DOCTYPE html>
        <html>
        <head>
            <title>Reporte de Calidad - {self.dominio.title()}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .metric {{ background: #f0f0f0; padding: 10px; margin: 10px 0; }}
                .critical {{ background: #ffeeee; }}
                .good {{ background: #eeffee; }}
            </style>
        </head>
        <body>
            <h1>📊 Reporte de Calidad - {self.dominio.title()}</h1>

            <div class=\"metric\">
                <h3>📈 Cobertura Total</h3>
                <p>{metricas['cobertura_total']:.2f}%</p>
            </div>

            <div class=\"metric\">
                <h3>🎯 Funciones Críticas</h3>
                <p>Cobertura promedio: {metricas['funciones_criticas']['cobertura_promedio_criticas']:.2f}%</p>
            </div>

            <div class=\"metric\">
                <h3>💡 Recomendaciones Específicas</h3>
                <ul>
        \"\"\"

        for rec in metricas['recomendaciones']:
            html_content += f\"<li>{rec}</li>\"

        html_content += \"\"\"
                </ul>
            </div>
        </body>
        </html>
        \"\"\"

        Path(f\"reports/{self.dominio}\").mkdir(parents=True, exist_ok=True)
        with open(f\"reports/{self.dominio}/calidad_report.html\", \"w\") as f:
            f.write(html_content)

    def _mostrar_resumen_dominio(self, metricas):
        \"\"\"Mostrar resumen específico en consola.\"\"\"
        print(f\"\\n✅ Reporte generado para {self.dominio}:\")
        print(f\"   📊 Cobertura total: {metricas['cobertura_total']:.2f}%\")
        print(f\"   🎯 Funciones críticas OK: {metricas['funciones_criticas']['cobertura_promedio_criticas']:.2f}%\")
        print(f\"   📁 Reporte HTML: reports/{self.dominio}/calidad_report.html\")

# Script principal
if __name__ == \"__main__\":
    reporte = ReporteTuDominioCalidad()
    reporte.generar_reporte_completo()
```

---

## 🚨 **VERIFICACIÓN DE IMPLEMENTACIÓN FICHA 3147247**

### **✅ CRITERIOS DE EVALUACIÓN ESPECÍFICOS:**

1. **📊 Métricas específicas del dominio:**

   - KPIs reflejan aspectos críticos de tu industria
   - Umbrales son apropiados para tu contexto de negocio
   - Reportes incluyen información relevante para tu dominio

2. **🎯 Funciones críticas identificadas:**

   - Lista de funciones críticas es realista para tu negocio
   - Cobertura enforza aspectos importantes de tu industria
   - Tests cubren casos específicos de tu contexto

3. **📈 Reportes contextualizados:**
   - Métricas son interpretables en tu contexto empresarial
   - Recomendaciones son específicas y accionables
   - Visualizaciones destacan aspectos críticos de tu dominio

### **❌ SERÁ MARCADO COMO INCORRECTO:**

- Métricas genéricas que aplican a cualquier sistema
- Funciones críticas no relacionadas con tu dominio asignado
- Reportes con información no específica de tu industria
- Umbrales de calidad no justificados para tu contexto

---

## 🎯 **ENTREGABLES ESPECÍFICOS FICHA 3147247**

1. **⚙️ Configuración personalizada** de coverage para tu dominio
2. **📊 Suite de métricas** específicas de tu industria
3. **🎯 Tests de funciones críticas** con 100% cobertura
4. **📈 Reporte HTML personalizado** con KPIs de tu dominio
5. **💡 Recomendaciones específicas** para mejorar calidad en tu contexto

### **📈 Comandos de verificación:**

```bash
# ⚠️ Ejecutar análisis completo de tu dominio
python scripts/coverage_tu_dominio.py

# Generar reporte personalizado
python scripts/reporte_calidad_tu_dominio.py

# Verificar métricas críticas
pytest tests/test_tu_dominio_criticas.py -v --tb=short
pytest tests/test_tu_dominio_calidad.py -v --tb=short

# Ver reporte HTML específico
open reports/tu_dominio/calidad_report.html
```

**Recuerda: En la FICHA 3147247, cada métrica de calidad debe tener sentido empresarial en tu dominio específico. ¡La calidad se mide según lo crítico de tu industria!**
