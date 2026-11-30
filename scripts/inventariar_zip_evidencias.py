#!/usr/bin/env python3
"""Inventario SHA-256 de evidencias del ZIP original custodiado fuera de Git.

Ejemplo:
  python scripts/inventariar_zip_evidencias.py /ruta/Informe.zip --salida inventario.csv

ATENCIÓN: inventariar no significa que las imágenes estén saneadas ni que
puedan publicarse. El CSV resultante enumera nombres y hashes, no secretos.
"""
import argparse
import csv
import hashlib
import re
import sys
import zipfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip", type=Path, help="Paquete original de pruebas")
    parser.add_argument("--salida", type=Path, default=Path("inventario_evidencias_local.csv"))
    args = parser.parse_args()
    if not args.zip.exists():
        print(f"No se encuentra {args.zip}", file=sys.stderr)
        return 1

    rows = []
    with zipfile.ZipFile(args.zip) as archive:
        for entry in archive.infolist():
            if entry.is_dir():
                continue
            path = Path(entry.filename)
            prueba = next((part for part in path.parts if re.fullmatch(r"P\d{2}", part)), "OTROS")
            ext = path.suffix.lower()
            restringido = (
                ext in {".xml", ".json", ".csv"} or
                (prueba == "P19" and re.search(r"EV4[3-6]_", path.name) is not None)
            )
            with archive.open(entry) as handle:
                digest = hashlib.sha256()
                while True:
                    data = handle.read(1024 * 1024)
                    if not data:
                        break
                    digest.update(data)
            rows.append({
                "prueba": prueba,
                "archivo": path.name,
                "ruta_zip": entry.filename,
                "bytes": entry.file_size,
                "sha256": digest.hexdigest(),
                "requiere_custodia": "SI" if restringido else "REVISAR_IMAGEN",
            })

    with args.salida.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "prueba", "archivo", "ruta_zip", "bytes", "sha256", "requiere_custodia"
        ])
        writer.writeheader()
        writer.writerows(rows)

    grupos = {row["prueba"] for row in rows}
    ausentes = [f"P{i:02d}" for i in range(1, 20) if f"P{i:02d}" not in grupos]
    print(f"Inventariados {len(rows)} archivos: {args.salida}")
    if ausentes:
        print("FALTAN pruebas:", ", ".join(ausentes), file=sys.stderr)
        return 1
    print("19 grupos P01-P19 presentes. No publicar archivos sin revisar su contenido.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
