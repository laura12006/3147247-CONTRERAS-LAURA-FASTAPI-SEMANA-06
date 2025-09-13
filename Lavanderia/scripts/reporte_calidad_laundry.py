#!/usr/bin/env python3
"""
Generador de reportes de calidad específicos para Lavandería.
"""
import json
import subprocess
from datetime import datetime
from pathlib import Path

class ReporteLaundryCalidad:
    def generar_reporte_completo(self):
        # Ejecuta coverage y genera reporte HTML y XML
        subprocess.run(["coverage", "run", "-m", "pytest", "tests/"], check=False)
        subprocess.run(["coverage", "html"], check=False)
        subprocess.run(["coverage", "xml"], check=False)
        # Lee el resumen de cobertura
        resumen = subprocess.run(["coverage", "report", "-m"], capture_output=True, text=True)
        print("\n--- REPORTE DE CALIDAD LAVANDERÍA ---\n")
        print(resumen.stdout)
        # Guarda el resumen en un archivo
        with open("coverage_reports/laundry_resumen.txt", "w", encoding="utf-8") as f:
            f.write(resumen.stdout)
        print("Reporte de calidad generado en coverage_reports/")

if __name__ == "__main__":
    reporte = ReporteLaundryCalidad()
    reporte.generar_reporte_completo()
