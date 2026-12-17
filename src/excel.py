from datetime import date

from openpyxl import Workbook
from openpyxl.styles import Font

from analysis import to_mb
from records import ApStats, DiscardedRow


def export_report(ranking: list[ApStats], start: date, end: date, path: str) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Trafico por AP"

    ws.append([f"Trafico por AP entre {start} y {end}"])
    ws["A1"].font = Font(bold=True, size=14)
    ws.append([])
    ws.append(
        [
            "Puesto",
            "MAC del AP",
            "IP(s) vistas",
            "Sesiones",
            "Input (MB)",
            "Output (MB)",
            "Total (MB)",
        ]
    )
    for cell in ws[3]:
        cell.font = Font(bold=True)

    for position, ap in enumerate(ranking, start=1):
        ws.append(
            [
                position,
                ap.mac,
                ", ".join(sorted(ap.ips)),
                ap.sessions,
                round(to_mb(ap.input_octets), 2),
                round(to_mb(ap.output_octets), 2),
                round(to_mb(ap.total_octets), 2),
            ]
        )
    for column, width in zip("ABCDEFG", [8, 20, 45, 10, 12, 12, 12]):
        ws.column_dimensions[column].width = width
    wb.save(path)
    print(f"Reporte exportado a: {path}")


def export_discarded(discarded: list[DiscardedRow], path: str) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Descartados"
    ws.append(["Linea", "Motivo del descarte", "Contenido (recortado)"])
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for row in discarded:
        ws.append([row.line, row.errors, row.content])
    for column, width in zip("ABC", [10, 60, 80]):
        ws.column_dimensions[column].width = width
    wb.save(path)
    print(f"Descartados exportados a: {path}")
