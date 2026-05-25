"""Calculos do modelo de filas M/M/s com s > 1."""

from math import factorial


def calculate_mms(arrival_rate: float, service_rate: float, servers: int) -> dict[str, float]:
    """Calcula as medidas de efetividade do modelo M/M/s.

    lambda (arrival_rate): taxa media de chegada de clientes.
    mu (service_rate): taxa media de atendimento por servidor.
    s (servers): numero de servidores ou canais de atendimento.
    rho: taxa de ocupacao do sistema.
    P0: probabilidade de o sistema estar vazio.
    Lq: numero medio de clientes na fila.
    Wq: tempo medio na fila.
    L: numero medio de clientes no sistema.
    W: tempo medio no sistema.
    """
    traffic_intensity = arrival_rate / service_rate
    rho = arrival_rate / (servers * service_rate)

    sum_terms = sum(
        (traffic_intensity**n) / factorial(n)
        for n in range(servers)
    )
    waiting_term = (traffic_intensity**servers) / (
        factorial(servers) * (1 - rho)
    )
    p0 = 1 / (sum_terms + waiting_term)

    lq = (
        p0
        * (traffic_intensity**servers)
        * rho
        / (factorial(servers) * (1 - rho) ** 2)
    )
    wq = lq / arrival_rate
    l = lq + arrival_rate / service_rate
    w = l / arrival_rate

    return {
        "rho": rho,
        "p0": p0,
        "lq": lq,
        "wq": wq,
        "l": l,
        "w": w,
    }
