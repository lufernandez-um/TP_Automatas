from dataclasses import dataclass, field
from datetime import datetime
from typing import NamedTuple


class Session(NamedTuple):
    """Registro valido del CSV con los campos relevantes del ejercicio 6."""

    start: datetime
    ap_ip: str
    ap_mac: str
    input_octets: int
    output_octets: int


class DiscardedRow(NamedTuple):
    """Fila descartada del CSV: numero de linea, motivos y contenido."""

    line: int
    errors: str
    content: str


@dataclass
class ApStats:
    """Trafico acumulado de un AP (identificado por su MAC base) en el rango de fechas."""

    mac: str
    ips: set[str] = field(default_factory=set)
    sessions: int = 0
    input_octets: int = 0
    output_octets: int = 0

    @property
    def total_octets(self) -> int:
        return self.input_octets + self.output_octets
