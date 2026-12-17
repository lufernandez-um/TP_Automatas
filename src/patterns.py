import re


NUMBER_PATTERN = re.compile(r"^\d+$")
SESSION_ID_PATTERN = re.compile(r"^([0-9A-Fa-f]{8}-[0-9A-Fa-f]{8})$")
CONNECTION_ID_PATTERN = re.compile(r"^[0-9a-f]{16}$")
USER_PATTERN = re.compile(r"^[A-Za-z0-9._\-]+$")
IPV4_PATTERN = re.compile(
    r"^(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
    r"(\.(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}$"
)
CONNECTION_TYPE_PATTERN = re.compile(r"^Wireless-802\.11$")

DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TIME_PATTERN = re.compile(r"^([01]\d|2[0-3]):[0-5]\d:[0-5]\d$")
AP_MAC_PATTERN = re.compile(r"^[0-9A-Fa-f]{2}(-[0-9A-Fa-f]{2}){5}:HCDD$")
CLIENT_MAC_PATTERN = re.compile(r"^[0-9A-Fa-f]{2}(-[0-9A-Fa-f]{2}){5}$")

BASE_MAC_PATTERN = re.compile(
    r"^([0-9A-Fa-f]{2}-[0-9A-Fa-f]{2}-[0-9A-Fa-f]{2}-[0-9A-Fa-f])"
    r"[0-9A-Fa-f]"
    r"(-[0-9A-Fa-f]{2}-[0-9A-Fa-f]{2})(?::HCDD)?$"
)

TERM_REASON_PATTERN = re.compile(r"^[A-Za-z]+(-[A-Za-z]+)*$")

FIELD_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("ID", NUMBER_PATTERN),
    ("ID_Sesion", SESSION_ID_PATTERN),
    ("ID_Conexión_unico", CONNECTION_ID_PATTERN),
    ("Usuario", USER_PATTERN),
    ("IP_NAS_AP", IPV4_PATTERN),
    ("Tipo__conexión", CONNECTION_TYPE_PATTERN),
    ("Inicio_de_Conexión_Dia", DATE_PATTERN),
    ("Inicio_de_Conexión_Hora", TIME_PATTERN),
    ("FIN_de_Conexión_Dia", DATE_PATTERN),
    ("FIN_de_Conexión_Hora", TIME_PATTERN),
    ("Session_Time", NUMBER_PATTERN),
    ("Input_Octects", NUMBER_PATTERN),
    ("Output_Octects", NUMBER_PATTERN),
    ("MAC_AP", AP_MAC_PATTERN),
    ("MAC_Cliente", CLIENT_MAC_PATTERN),
    ("Razon_de_Terminación_de_Sesión", TERM_REASON_PATTERN),
]


def base_mac(ap_mac: str) -> str:
    """
    Cambia el digito que varia entre las distintas bandas
    del AP por una X
    """
    return BASE_MAC_PATTERN.sub(r"\1X\2", ap_mac)
