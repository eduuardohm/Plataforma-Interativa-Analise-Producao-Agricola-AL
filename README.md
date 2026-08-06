# PAM Alagoas — Plataforma Interativa de Análise da Produção Agrícola

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Dash](https://img.shields.io/badge/Dash-Framework-0A66C2)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-purple)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-orange)
![NumPy](https://img.shields.io/badge/NumPy-Scientific_Computing-blue)

Aplicação desenvolvida em **Dash** e **Plotly** para exploração interativa dos dados da **Produção Agrícola Municipal (PAM/IBGE)** dos municípios de Alagoas, abrangendo o período de **2001 a 2024**.

O sistema disponibiliza visualizações interativas que auxiliam na análise espacial e temporal da produção agrícola do estado, permitindo a exploração dos dados por meio de mapas coropléticos, animações e filtros dinâmicos.

## Contexto

Este projeto foi desenvolvido como **trabalho final da disciplina de Visualização de Dados**, do **Programa de Pós-Graduação em Ciência da Computação (Mestrado)** do **Centro de Informática da Universidade Federal de Pernambuco (CIn/UFPE)**, ministrada pelo **Professor Dr. Nivan Ferreira**.

## Funcionalidades

- Visualização da produção agrícola por município em mapa coroplético;
- Exploração temporal dos dados entre 2001 e 2024;
- Bar Chart Race para análise da evolução da produção ao longo do tempo;
- Filtros interativos para cultura, indicador e ano;
- Interface web construída com Dash e Plotly.

## Demonstração

<!-- <p align="center">
  <img src="docs/map.png" width="800">
</p> -->

<p align="center">
  <img src="docs/map_recording.gif" width="800">
</p>

<p align="center">
  <img src="docs/bar_chart.png" width="800">
</p>

## Como executar

### Criando um ambiente virtual (opcional, mas recomendado)

**Linux/macOS**

Criando e ativando o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

Crie o ambiente virtual:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Execução do projeto

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute a aplicação:

```bash
python app.py
```

3. Acesse no navegador:

```
http://localhost:8050
```

## Estrutura do projeto

```text
.
├── app.py                               # Ponto de entrada da aplicação (RF01, RF02)
├── requirements.txt                     # Dependências do projeto
│
├── assets/
│   └── style.css                        # Estilos da aplicação
│
├── components/
│   ├── filtros.py                       # Componentes reutilizáveis de filtros (RNF04)
│   └── navbar.py                        # Barra de navegação entre páginas (RF02)
│
├── data/
│   ├── Producao_Agricola_Municipio.csv  # Base de dados da PAM/IBGE
│   └── municipios_2022.geojson          # Limites municipais de Alagoas
│
├── notebooks/
│   └── analise_exploratoria.ipynb       # Análise exploratória dos dados
│
├── pages/
│   ├── mapa.py                          # Página do mapa coroplético
│   └── bar_chart_race.py                # Página do Bar Chart Race
│
└── services/
    ├── data_loader.py                   # Carregamento e preparação dos dados (RF01)
    ├── map_service.py                   # Lógica do mapa coroplético (RF03–RF07)
    └── race_service.py                  # Lógica do Bar Chart Race (RF08–RF14)
```

## Competências demonstradas

- Desenvolvimento de dashboards analíticos com Dash
- Visualização geoespacial utilizando mapas coropléticos
- Manipulação de dados com Pandas
- Análise exploratória de dados (EDA)
- Construção de visualizações interativas com Plotly
- Tratamento e preparação de dados públicos
- Organização modular da aplicação

## Resultados

A aplicação permite:

- Explorar a evolução da produção agrícola entre 2001 e 2024;
- Comparar municípios de Alagoas por cultura agrícola;
- Identificar padrões espaciais da produção;
- Visualizar mudanças temporais por meio de animações;
- Apoiar análises exploratórias de dados públicos.

## Fonte dos dados

Os dados utilizados são provenientes da **Produção Agrícola Municipal (PAM)**, disponibilizada pelo **Instituto Brasileiro de Geografia e Estatística (IBGE)**, complementados com a malha geográfica dos municípios de Alagoas.

## Tecnologias utilizadas

- Python
- Dash
- Plotly
- Pandas
- NumPy 