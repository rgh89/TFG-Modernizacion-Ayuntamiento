#!/usr/bin/env python3
"""Verifica la consistencia del CSV de resultados P01–P19 (solo stdlib).

No prueba que las capturas sean auténticas, ni que un PASS demuestre por sí
solo la causa de un bloqueo. Su alcance es únicamente documental.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "docs" / "pruebas" / "resultados.csv"
FIELDS = {
    "ID", "RQ", "Hipotesis", "origen", "destino",
    "resultado_esperado", "resultado_observado",
    "cumplimiento", "evidencia",
}


def main() -> int:
    errores = []
    with CSV.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not FIELDS.issubset(reader.fieldnames or []):
            errores.append("Faltan columnas del esquema CSV")
        rows = list(reader)
    ids = [row.get("ID", "").strip() for row in rows]
    esperado = [f"P{i:02d}" for i in range(1, 20)]
    if len(rows) != 19 or sorted(ids) != esperado:
        errores.append("Las pruebas deben ser exactamente P01–P19, una vez cada una")
    estados = {row.get("ID"): row.get("cumplimiento", "").strip() for row in rows}
    if sum(s == "PASS" for s in estados.values()) != 18:
        errores.append("Deben existir 18 resultados PASS")
    if [k for k, v in estados.items() if v == "PARCIAL"] != ["P16"]:
        errores.append("P16 debe ser la única prueba PARCIAL")
    for row in rows:
        if not row.get("resultado_esperado") or not row.get("resultado_observado"):
            errores.append(f"{row.get('ID')}: esperado/observado vacío")
        if not row.get("evidencia"):
            errores.append(f"{row.get('ID')}: falta referencia documental")
    for code in ("P01", "P19"):
        row = next((r for r in rows if r.get("ID") == code), {})
        if row.get("Hipotesis", "").strip().lower() not in ("no aplica", "n/a"):
            errores.append(f"{code}: debe figurar como soporte, sin hipótesis propia")
    p15 = next((r for r in rows if r.get("ID") == "P15"), {})
    if "sin verificación TLS" not in p15.get("resultado_observado", ""):
        errores.append("P15: falta advertencia de TCP/443 sin validación TLS")
    p16 = next((r for r in rows if r.get("ID") == "P16"), {})
    if "no se demostró" not in p16.get("resultado_observado", ""):
        errores.append("P16: el resultado debe delimitar la publicación exterior")
    if errores:
        for error in errores:
            print("ERROR:", error, file=sys.stderr)
        return 1
    print("OK: 19 pruebas; 18 PASS; P16 PARCIAL; P01/P19 de soporte.")
    print("AVISO: validar resultados exige examinar capturas y configuraciones originales.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
