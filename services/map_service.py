from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go

from services.data_loader import load_pam_data, load_geojson

ALAGOAS_CENTER = {"lat": -9.55, "lon": -36.8}
ALAGOAS_ZOOM = 7.5

TODOS_MUNICIPIOS = (load_pam_data()[["co_mun", "no_mun"]].drop_duplicates())

HOVERTEMPLATE = (
    "<b>%{customdata[0]}</b><br>"
    "Cultura: %{customdata[1]}<br>"
    "Variável: %{customdata[2]}<br>"
    "Ano: %{customdata[3]}<br>"
    "Valor: %{customdata[4]}<extra></extra>"
)

CUSTOM_COLS = ["no_mun", "cultura", "variavel", "ano", "valor_label"]

def get_choropleth_dataframe(cultura: str, variavel: str, ano: int) -> pd.DataFrame:
    """
    Filtra a base PAM para uma combinação específica de cultura, variável
    e ano, retornando uma linha por município.
    """
    
    df = load_pam_data()
    
    filtrado = df[
        (df["produto_tipo"] == cultura)
        & (df["produto_variavel"] == variavel)
        & (df["ano"] == ano)
    ][["co_mun", "no_mun", "valor", "dado_disponivel"]]

    resultado = TODOS_MUNICIPIOS.merge(filtrado, on=["co_mun", "no_mun"], how="left")
    resultado["dado_disponivel"] = resultado["dado_disponivel"].fillna(False).astype(bool)

    return resultado

def create_base_figure(geojson):
    fig = go.Figure()

    fig.add_trace(
        go.Choroplethmap(
            geojson=geojson,
            locations=[],
            z=[],
            featureidkey="properties.CD_MUN",
            colorscale=[[0, "#d9d9d9"], [1, "#d9d9d9"]],
            showscale=False,
            marker_line_width=0.6,
            marker_line_color="#888888",
            name="Sem dado disponível",
            customdata=[],
            hovertemplate=HOVERTEMPLATE,
        )
    )

    fig.add_trace(
        go.Choroplethmap(
            geojson=geojson,
            locations=[],
            z=[],
            featureidkey="properties.CD_MUN",
            colorscale="YlGn",
            marker_line_width=0.6,
            marker_line_color="#666666",
            name="",
            customdata=[],
            hovertemplate=HOVERTEMPLATE,
        )
    )

    fig.update_layout(
        map=dict(center=ALAGOAS_CENTER, zoom=ALAGOAS_ZOOM, style="open-street-map"),
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
    )

    return fig
