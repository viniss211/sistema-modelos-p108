"""Validacoes compartilhadas pelos modelos de filas."""


def validate_positive_rate(value: float, message: str) -> str | None:
    if value <= 0:
        return message
    return None


def validate_mm1(arrival_rate: float, service_rate: float) -> list[str]:
    errors = []

    arrival_error = validate_positive_rate(
        arrival_rate,
        "A taxa de chegada deve ser maior que zero.",
    )
    service_error = validate_positive_rate(
        service_rate,
        "A taxa de atendimento deve ser maior que zero.",
    )

    if arrival_error:
        errors.append(arrival_error)
    if service_error:
        errors.append(service_error)

    if not errors and arrival_rate >= service_rate:
        errors.append("O sistema não é estável, pois λ precisa ser menor que μ.")

    return errors


def validate_mms(arrival_rate: float, service_rate: float, servers: int) -> list[str]:
    errors = []

    arrival_error = validate_positive_rate(
        arrival_rate,
        "A taxa de chegada deve ser maior que zero.",
    )
    service_error = validate_positive_rate(
        service_rate,
        "A taxa de atendimento deve ser maior que zero.",
    )

    if arrival_error:
        errors.append(arrival_error)
    if service_error:
        errors.append(service_error)
    if servers <= 1:
        errors.append("O número de servidores deve ser maior que 1.")

    if not errors and arrival_rate >= servers * service_rate:
        errors.append("O sistema não é estável, pois λ precisa ser menor que s·μ.")

    return errors
