from datetime import date, datetime

from analysis import print_report, traffic_by_ap
from excel import export_discarded, export_report
from loader import load_csv
from patterns import DATE_PATTERN
from records import ApStats, DiscardedRow, Session

DEFAULT_CSV_PATH = "export-2019-to-now-v4.csv"


def ask_date(prompt: str) -> date:
    while True:
        text = input(prompt).strip()
        if not DATE_PATTERN.match(text):
            print("  Formato invalido. Use AAAA-MM-DD (ej: 2019-03-15).")
            continue
        try:
            return datetime.strptime(text, "%Y-%m-%d").date()
        except ValueError:
            print("  Esa fecha no existe. Intente de nuevo.")


def main() -> None:
    sessions: list[Session] | None = None
    discarded: list[DiscardedRow] = []
    ranking: list[ApStats] | None = None
    date_range: tuple[date, date] | None = None

    print("=" * 60)
    print("TP Integrador - Analisis de trafico WiFi (Ejercicio 6)")
    print("Grupo: Macarena Ardevol, Luciano Fernandez, Joaquin Basile")
    print("=" * 60)

    while True:
        print("\n--- MENU ---")
        print("1. Cargar archivo CSV")
        print("2. Ingresar rango de fechas y ver trafico por AP")
        print("3. Exportar reporte a Excel")
        print("4. Ver registros descartados")
        print("0. Salir")
        option = input("Opcion: ").strip()

        if option == "1":
            path = (
                input(f"Ruta del CSV [{DEFAULT_CSV_PATH}]: ").strip()
                or DEFAULT_CSV_PATH
            )
            try:
                sessions, discarded = load_csv(path)
                ranking = None
            except FileNotFoundError:
                print(f"  No se encontro el archivo: {path}")

        elif option == "2":
            if sessions is None:
                print("  Primero cargue el archivo CSV (opcion 1).")
                continue
            start = ask_date("  Fecha desde (AAAA-MM-DD): ")
            end = ask_date("  Fecha hasta (AAAA-MM-DD): ")
            if start > end:
                print("  La fecha 'desde' no puede ser posterior a 'hasta'.")
                continue
            ranking = traffic_by_ap(sessions, start, end)
            date_range = (start, end)
            print_report(ranking, start, end)

        elif option == "3":
            if ranking is None or date_range is None:
                print("  Primero ingrese un rango de fechas (opcion 2).")
                continue
            start, end = date_range
            export_report(ranking, start, end, f"reporte_ap_{start}_{end}.xlsx")

        elif option == "4":
            if sessions is None:
                print("  Primero cargue el archivo CSV (opcion 1).")
                continue
            print(f"\nTotal de registros descartados: {len(discarded)}")
            for row in discarded[:15]:
                print(f"  Linea {row.line}: {row.errors}")
            if discarded:
                answer = (
                    input("\nExportar todos los descartados a Excel? (s/n): ")
                    .strip()
                    .lower()
                )
                if answer == "s":
                    export_discarded(discarded, "registros_descartados.xlsx")

        elif option == "0":
            print("Chau!")
            break

        else:
            print("  Opcion invalida.")


if __name__ == "__main__":
    main()
