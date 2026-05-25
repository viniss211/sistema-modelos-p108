"""Calculos do modelo de filas M/M/1."""


def calculate_mm1(arrival_rate: float, service_rate: float) -> dict[str, float]:
    """Calcula as medidas de efetividade do modelo M/M/1.

    lambda (arrival_rate): taxa media de chegada de clientes.
    mu (service_rate): taxa media de atendimento de um servidor.
    rho: taxa de ocupacao do sistema.
    P0: probabilidade de o sistema estar vazio.
    L: numero medio de clientes no sistema.
    Lq: numero medio de clientes na fila.
    W: tempo medio no sistema.
    Wq: tempo medio na fila.
    """
    rho = arrival_rate / service_rate
    p0 = 1 - rho
    system_gap = service_rate - arrival_rate

    l = arrival_rate / system_gap
    lq = arrival_rate**2 / (service_rate * system_gap)
    w = 1 / system_gap
    wq = arrival_rate / (service_rate * system_gap)

    return {
        "rho": rho,
        "p0": p0,
        "l": l,
        "lq": lq,
        "w": w,
        "wq": wq,
    }
