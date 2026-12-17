from datetime import date

from patterns import base_mac
from records import ApStats, Session


def traffic_by_ap(sessions: list[Session], start: date, end: date) -> list[ApStats]:
    stats: dict[str, ApStats] = {}
    for session in sessions:
        if not start <= session.start.date() <= end:
            continue

        ap: ApStats

        key = base_mac(session.ap_mac)
        if key in stats:
            ap = stats[key]
        else:
            ap = ApStats(mac=key)
            stats[key] = ap

        ap.ips.add(session.ap_ip)
        ap.sessions += 1
        ap.input_octets += session.input_octets
        ap.output_octets += session.output_octets
    return sorted(stats.values(), key=criterio, reverse=True)


def criterio(ap: ApStats):
    return ap.total_octets


def to_mb(octets: int) -> float:
    return octets / (1024 * 1024)


def print_report(
    ranking: list[ApStats], start: date, end: date, limit: int = 20
) -> None:
    if not ranking:
        print("\nNo hay sesiones en ese rango de fechas.")
        return
    print(f"\nTrafico por AP entre {start} y {end} (sesiones iniciadas en el rango)")
    print("-" * 96)
    print(
        f"{'#':>3} {'MAC del AP':<20} {'Sesiones':>9} {'Input (MB)':>12} "
        f"{'Output (MB)':>12} {'Total (MB)':>12}  {'IP(s)'}"
    )
    print("-" * 96)
    for position, ap in enumerate(ranking[:limit], start=1):
        print(
            f"{position:>3} {ap.mac:<20} {ap.sessions:>9} "
            f"{to_mb(ap.input_octets):>12.2f} {to_mb(ap.output_octets):>12.2f} "
            f"{to_mb(ap.total_octets):>12.2f}  {', '.join(sorted(ap.ips))}"
        )
    print("-" * 96)
    top_ap = ranking[0]
    print(
        f">>> El AP con MAS trafico en el periodo es {top_ap.mac} "
        f"con {to_mb(top_ap.total_octets):.2f} MB ({top_ap.sessions} sesiones)."
    )
