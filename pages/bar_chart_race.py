import dash
from dash import html, dcc, callback, Input, Output

from services.data_loader import get_culturas, get_variaveis, get_municipios
from services.race_service import (
    get_race_dataframe,
    build_race_figure,
    MODO_CULTURA_FIXA,
    MODO_MUNICIPIO_FIXO,
    N_BARRAS_MIN,
    N_BARRAS_MAX,
    N_BARRAS_PADRAO,
)
from components.filtros import (
    cultura_dropdown,
    variavel_dropdown,
    municipio_dropdown,
    n_barras_slider,
    filtro_card,
)

dash.register_page(__name__, path="/bar-chart-race", name="Bar Chart Race")

CULTURAS = get_culturas()
VARIAVEIS = get_variaveis()
MUNICIPIOS = get_municipios()
CULTURA_PADRAO = "Cana-de-açúcar" if "Cana-de-açúcar" in CULTURAS else CULTURAS[0]

layout = html.Div(
    [
        html.H2("Bar Chart Race — Evolução da Produção Agrícola (2001-2024)"),
        html.P(
            "Escolha o modo de análise: acompanhe os municípios que mais produziram uma cultura ao longo do tempo, ou veja como a composição agrícola de um município específico mudou.",
            className="page-subtitle",
        ),
        html.Div(
            [
                filtro_card(
                    "Modo de análise",
                    dcc.RadioItems(
                        id="race-modo",
                        options=[
                            {"label": "Cultura Fixa (municípios competem)", "value": MODO_CULTURA_FIXA},
                            {"label": "Município Fixo (culturas competem)", "value": MODO_MUNICIPIO_FIXO},
                        ],
                        value=MODO_CULTURA_FIXA,
                        labelStyle={"display": "block"},
                    ),
                ),
                html.Div(
                    filtro_card(
                        "Cultura",
                        cultura_dropdown("race-referencia", CULTURAS, value=CULTURA_PADRAO),
                    ),
                    id="race-referencia-container",
                ),
                filtro_card(
                    "Variável agrícola",
                    variavel_dropdown("race-variavel", VARIAVEIS),
                ),
                filtro_card(
                    "Quantidade de barras",
                    n_barras_slider("race-n-barras", N_BARRAS_PADRAO, N_BARRAS_MIN, N_BARRAS_MAX),
                ),
            ],
            className="filtros-row",
        ),
        dcc.Loading(
            dcc.Graph(id="race-grafico", style={"height": "70vh"}, config={"displaylogo": False}),
            type="circle",
        ),
    ],
    className="page-container",
)


@callback(
    Output("race-referencia-container", "children"),
    Input("race-modo", "value"),
)
def atualizar_filtro_referencia(modo: str):
    if modo == MODO_MUNICIPIO_FIXO:
        return filtro_card("Município", municipio_dropdown("race-referencia", MUNICIPIOS))
    return filtro_card("Cultura", cultura_dropdown("race-referencia", CULTURAS, value=CULTURA_PADRAO))


@callback(
    Output("race-grafico", "figure"),
    Input("race-modo", "value"),
    Input("race-referencia", "value"),
    Input("race-variavel", "value"),
    Input("race-n-barras", "value"),
)
def atualizar_race(modo: str, referencia, variavel: str, n_barras: int):
    if referencia is None or variavel is None:
        return {}
    ranking_df = get_race_dataframe(modo, referencia, variavel, n_barras)
    return build_race_figure(ranking_df, variavel, n_barras)
