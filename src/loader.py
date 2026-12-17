import csv
from datetime import datetime

from patterns import FIELD_PATTERNS
from records import DiscardedRow, Session

DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
COLUMN_COUNT = 18

# Indices de las columnas que nos interesan
COL_AP_IP = 4
COL_START_DATE = 6
COL_START_TIME = 7
COL_INPUT_OCTETS = 11
COL_OUTPUT_OCTETS = 12
COL_AP_MAC = 13


def validate_row(row):
    """Valida una fila del CSV. Devuelve la lista de errores (vacia si es valida)."""

    if len(row) != COLUMN_COUNT:
        return [f"se esperaban {COLUMN_COUNT} columnas y hay {len(row)}"]

    errors = []
    for i, (field_name, pattern) in enumerate(FIELD_PATTERNS):
        if not pattern.match(row[i]):
            errors.append(f"campo '{field_name}' con valor invalido: '{row[i]}'")
    return errors


def load_csv(path: str) -> tuple[list[Session], list[DiscardedRow]]:
    """
    Lee el CSV y devuelve (sesiones validas, filas descartadas).

    Solo se guardan los campos relevantes del ejercicio 6; las filas con
    errores se descartan junto con el motivo del descarte.
    """
    sessions: list[Session] = []
    discarded: list[DiscardedRow] = []

    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f)
        next(reader)
        for line_number, row in enumerate(reader, start=2):
            errors = validate_row(row)
            if errors:
                discarded.append(
                    DiscardedRow(line_number, "; ".join(errors), ",".join(row)[:200])
                )
                continue
            try:
                sessions.append(
                    Session(
                        start=datetime.strptime(
                            f"{row[COL_START_DATE]} {row[COL_START_TIME]}",
                            DATETIME_FORMAT,
                        ),
                        ap_ip=row[COL_AP_IP],
                        ap_mac=row[COL_AP_MAC],
                        input_octets=int(row[COL_INPUT_OCTETS]),
                        output_octets=int(row[COL_OUTPUT_OCTETS]),
                    )
                )
            except ValueError:
                discarded.append(
                    DiscardedRow(
                        line_number,
                        "fecha u hora inexistente",
                        ",".join(row)[:200],
                    )
                )

    print(f"\nRegistros validos:     {len(sessions)}")
    print(f"Registros descartados: {len(discarded)}")
    return sessions, discarded
