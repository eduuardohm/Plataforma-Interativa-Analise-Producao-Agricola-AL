import dash
from dash import html, dcc, callback, Input, Output

from services.data_loader import get_culturas, get_culturas_com_contagem, get_variaveis, get_anos
from services.map_service import build_choropleth_figure
from components.filtros import cultura_dropdown, variavel_dropdown, ano_slider, filtro_card

dash.register_page(__name__, path="/", name="Mapa Coroplético")

CULTURAS = get_culturas()
CULTURAS_OPTIONS = get_culturas_com_contagem()
VARIAVEIS = get_variaveis()
ANOS = get_anos()
CULTURA_PADRAO = "Cana-de-açúcar" if "Cana-de-açúcar" in CULTURAS else CULTURAS[0]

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
            dcc.Graph(id="mapa-grafico", style={"height": "70vh"}, config={"displaylogo": False}),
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
    return build_choropleth_figure(cultura, variavel, ano)
