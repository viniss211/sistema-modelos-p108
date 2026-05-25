# Sistema Didático de Teoria de Filas

Este projeto é um MVP em Python com Streamlit para estudar modelos básicos de Teoria de Filas.

Nesta primeira versão, o sistema possui:

- Interface principal em português.
- Modelo M/M/1.
- Modelo M/M/s > 1.
- Estrutura separada para adicionar novos modelos depois.

## O que é necessário

1. Instale o Python 3 no computador.
2. Durante a instalação, marque a opção **Add Python to PATH**.
3. Depois de instalar, abra o terminal na pasta do projeto.

## Como rodar pelo terminal

No terminal, execute:

```bash
pip install -r requirements.txt
```

Depois execute:

```bash
streamlit run app.py
```

O sistema deve abrir automaticamente no navegador. Se não abrir, copie o endereço mostrado no terminal e cole no navegador.

## Como rodar no Windows com o arquivo run.bat

Na pasta do projeto, dê dois cliques no arquivo `run.bat`.

Ele instala as dependências do `requirements.txt` e inicia o Streamlit.

## Modelos implementados

### Modelo M/M/1

Entradas:

- λ: taxa de chegada.
- μ: taxa de atendimento.

Condição de estabilidade:

- λ < μ.

Resultados exibidos:

- ρ: taxa de ocupação do sistema.
- P0: probabilidade de o sistema estar vazio.
- L: número médio de clientes no sistema.
- Lq: número médio de clientes na fila.
- W: tempo médio no sistema.
- Wq: tempo médio na fila.

### Modelo M/M/s > 1

Entradas:

- λ: taxa de chegada.
- μ: taxa de atendimento por servidor.
- s: número de servidores.

Condição de estabilidade:

- λ < s·μ.

Resultados exibidos:

- ρ: taxa de ocupação do sistema.
- P0: probabilidade de o sistema estar vazio.
- Lq: número médio de clientes na fila.
- Wq: tempo médio na fila.
- L: número médio de clientes no sistema.
- W: tempo médio no sistema.

## Estrutura do projeto

```text
app.py
requirements.txt
README.md
run.bat
models/
  mm1.py
  mms.py
utils/
  validators.py
```

## Próximos modelos previstos

Os modelos abaixo ainda não foram implementados nesta versão:

- M/M/1/K.
- M/M/s/K.
- M/M/1/N.
- M/M/s/N.
- M/G/1.
- Modelo com prioridades.
