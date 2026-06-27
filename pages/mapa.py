import dash
from dash import html, dcc, callback, Input, Output, Patch
import pandas as pd

from services.data_loader import get_culturas, get_culturas_com_contagem, get_variaveis, get_anos
from services.map_service import create_base_figure, load_geojson, get_choropleth_dataframe, CUSTOM_COLS
from components.filtros import cultura_dropdown, variavel_dropdown, ano_slider, filtro_card

dash.register_page(__name__, path="/", name="Mapa Coroplético")

CULTURAS = get_culturas()
CULTURAS_OPTIONS = get_culturas_com_contagem()
VARIAVEIS = get_variaveis()
ANOS = get_anos()
CULTURA_PADRAO = "Cana-de-açúcar" if "Cana-de-açúcar" in CULTURAS else CULTURAS[0]

GEOJSON = load_geojson()
BASE_FIGURE = create_base_figure(GEOJSON)

layout = html.Div(
    [
        html.H2("Mapa Coroplético — Produção Agrícola Municipal (Alagoas)"),
        html.P(
            "Selecione uma cultura, uma variável agrícola e um ano para visualizar a distribuição espacial da produção entre os municípios de Alagoas.",
            className="page-subtitle",
        ),
        html.Div(
            [
                filtro_card(
                    "Cultura",
                    cultura_dropdown("mapa-cultura", CULTURAS_OPTIONS, value=CULTURA_PADRAO),
                ),
                filtro_card(
                    "Variável agrícola",
                    variavel_dropdown("mapa-variavel", VARIAVEIS),
                ),
                filtro_card(
                    "Ano",
                    ano_slider("mapa-ano", ANOS, value=ANOS[-1]),
                ),
            ],
            className="filtros-row",
        ),
        dcc.Loading(
            dcc.Graph(
                id="mapa-grafico",
                figure=BASE_FIGURE,
                style={"height": "70vh"},
                config={"displaylogo": False},
            ),
            type="circle",
        ),
    ],
    className="page-container",
)


@callback(
    Output("mapa-grafico", "figure"),
    Input("mapa-cultura", "value"),
    Input("mapa-variavel", "value"),
    Input("mapa-ano", "value"),
)
def atualizar_mapa(cultura: str, variavel: str, ano: int):
    df = get_choropleth_dataframe(cultura, variavel, ano)

    df = df.copy()
    df["cultura"] = cultura
    df["variavel"] = variavel
    df["ano"] = ano

    df["valor_label"] = df["valor"].map(
        lambda v: f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        if pd.notna(v)
        else "Sem dado disponível"
    )

    df["valor"] = df["valor"].fillna(0)

    sem_dado = df[~df["dado_disponivel"]]
    com_dado = df[df["valor"] >= 0]

    custom_cols = ["no_mun", "cultura", "variavel", "ano", "valor_label"]

    patch = Patch()

    patch["data"][0]["locations"] = sem_dado["co_mun"]
    patch["data"][0]["z"] = [0] * len(sem_dado)
    patch["data"][0]["customdata"] = sem_dado[custom_cols].to_numpy()

    patch["data"][1]["locations"] = com_dado["co_mun"]
    patch["data"][1]["z"] = com_dado["valor"]
    patch["data"][1]["customdata"] = com_dado[custom_cols].to_numpy()

    return patch