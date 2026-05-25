import streamlit as st

from models.mm1 import calculate_mm1
from models.mms import calculate_mms
from utils.validators import validate_mm1, validate_mms


RESULT_DESCRIPTIONS = {
    "rho": "Taxa de ocupação do sistema.",
    "p0": "Probabilidade de o sistema estar vazio.",
    "l": "Número médio de clientes no sistema.",
    "lq": "Número médio de clientes na fila.",
    "w": "Tempo médio no sistema.",
    "wq": "Tempo médio na fila.",
}

RESULT_HELP = {
    "rho": (
        "Mostra a parte da capacidade de atendimento que está ocupada. "
        "Exemplo: 0,75 significa 75% do tempo ocupado."
    ),
    "p0": (
        "Mostra a chance de não haver ninguém no sistema em um instante qualquer. "
        "No M/M/1 também representa a ociosidade do servidor."
    ),
    "l": (
        "Conta todos os clientes ou itens dentro do sistema: quem está esperando "
        "mais quem está sendo atendido."
    ),
    "lq": (
        "Conta apenas quem está esperando na fila, sem incluir quem já está em atendimento."
    ),
    "w": (
        "Tempo médio total no sistema: espera na fila mais tempo de atendimento. "
        "A unidade segue a unidade usada em λ e μ."
    ),
    "wq": (
        "Tempo médio antes do atendimento começar. "
        "A unidade segue a unidade usada em λ e μ."
    ),
}

RESULT_LABELS = {
    "rho": "ρ",
    "p0": "P0",
    "l": "L",
    "lq": "Lq",
    "w": "W",
    "wq": "Wq",
}


def format_result(value: float) -> str:
    return f"{value:.4f}"


def show_result_cards(results: dict[str, float], order: list[str]) -> None:
    st.subheader("Resultados")

    for row_start in range(0, len(order), 3):
        columns = st.columns(3)
        for column, key in zip(columns, order[row_start:row_start + 3]):
            with column:
                st.metric(
                    RESULT_LABELS[key],
                    format_result(results[key]),
                    help=RESULT_HELP[key],
                )
                st.caption(RESULT_DESCRIPTIONS[key])


def show_home() -> None:
    st.title("Sistema Didático de Teoria de Filas")
    st.write(
        "Este MVP ajuda a calcular e interpretar medidas básicas de modelos de filas "
        "vistos na disciplina. A ideia é permitir que o grupo teste cenários simples "
        "sem precisar programar."
    )
    st.info(
        "Escolha um modelo no menu lateral, preencha as taxas do problema e clique "
        "em calcular. Use a mesma unidade de tempo para λ e μ, por exemplo clientes "
        "por hora ou clientes por minuto."
    )

    st.markdown("### Modelos disponíveis nesta versão")
    st.write("- Modelo M/M/1: uma fila e um servidor.")
    st.write("- Modelo M/M/s > 1: uma fila com dois ou mais servidores.")


def show_mm1() -> None:
    st.title("Modelo M/M/1")
    st.write("Modelo com uma fila, um canal de atendimento e população considerada infinita.")
    st.info(
        "Em exercícios, procure primeiro a taxa de chegada λ e a taxa de atendimento μ "
        "na mesma unidade de tempo. Exemplo: se chegam 12 equipamentos por mês e a "
        "manutenção consegue atender 16 por mês, use λ = 12 e μ = 16."
    )

    arrival_rate = st.number_input(
        "λ - taxa de chegada",
        min_value=0.0,
        value=1.0,
        step=0.1,
        key="mm1_arrival_rate",
    )
    service_rate = st.number_input(
        "μ - taxa de atendimento",
        min_value=0.0,
        value=2.0,
        step=0.1,
        key="mm1_service_rate",
    )
    submitted = st.button("Calcular M/M/1", key="calculate_mm1")

    if submitted:
        errors = validate_mm1(arrival_rate, service_rate)
        if errors:
            for error in errors:
                st.error(error)
            return

        results = calculate_mm1(arrival_rate, service_rate)
        show_result_cards(results, ["rho", "p0", "l", "lq", "w", "wq"])

        st.markdown("### Fórmulas usadas")
        st.code(
            "ρ = λ / μ\n"
            "P0 = 1 - ρ\n"
            "L = λ / (μ - λ)\n"
            "Lq = λ² / [μ(μ - λ)]\n"
            "W = 1 / (μ - λ)\n"
            "Wq = λ / [μ(μ - λ)]",
            language="text",
        )


def show_mms() -> None:
    st.title("Modelo M/M/s > 1")
    st.write("Modelo com uma fila única e dois ou mais canais de atendimento em paralelo.")
    st.info(
        "Use este modelo quando o enunciado tiver uma fila única e mais de um servidor. "
        "O μ continua sendo a taxa de atendimento de cada servidor, e s é a quantidade "
        "de servidores."
    )

    arrival_rate = st.number_input(
        "λ - taxa de chegada",
        min_value=0.0,
        value=1.0,
        step=0.1,
        key="mms_arrival_rate",
    )
    service_rate = st.number_input(
        "μ - taxa de atendimento por servidor",
        min_value=0.0,
        value=1.0,
        step=0.1,
        key="mms_service_rate",
    )
    servers = st.number_input(
        "s - número de servidores",
        min_value=2,
        value=2,
        step=1,
        key="mms_servers",
    )
    submitted = st.button("Calcular M/M/s", key="calculate_mms")

    if submitted:
        errors = validate_mms(arrival_rate, service_rate, int(servers))
        if errors:
            for error in errors:
                st.error(error)
            return

        results = calculate_mms(arrival_rate, service_rate, int(servers))
        show_result_cards(results, ["rho", "p0", "lq", "wq", "l", "w"])

        st.markdown("### Fórmulas principais")
        st.code(
            "ρ = λ / (s·μ)\n"
            "P0 = 1 / [Σ((λ/μ)^n / n!) de n=0 até s-1 + (λ/μ)^s / (s!(1-ρ))]\n"
            "Lq = [P0(λ/μ)^sρ] / [s!(1-ρ)²]\n"
            "Wq = Lq / λ\n"
            "L = Lq + λ / μ\n"
            "W = L / λ",
            language="text",
        )


def main() -> None:
    st.set_page_config(
        page_title="Teoria de Filas",
        page_icon="TF",
        layout="wide",
    )

    st.sidebar.title("Menu")
    selected_page = st.sidebar.radio(
        "Escolha uma opção",
        ["Início", "Modelo M/M/1", "Modelo M/M/s > 1"],
    )

    if selected_page == "Início":
        show_home()
    elif selected_page == "Modelo M/M/1":
        show_mm1()
    else:
        show_mms()


if __name__ == "__main__":
    main()
