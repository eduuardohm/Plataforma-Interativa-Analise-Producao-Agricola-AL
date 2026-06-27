from __future__ import annotations

from time import perf_counter
import pandas as pd
import plotly.graph_objects as go

from services.data_loader import load_pam_data, load_geojson

ALAGOAS_CENTER = {"lat": -9.55, "lon": -36.8}
ALAGOAS_ZOOM = 7.5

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

    todos_municipios = (
        df[["co_mun", "no_mun"]].drop_duplicates().reset_index(drop=True)
    )
    resultado = todos_municipios.merge(filtrado, on=["co_mun", "no_mun"], how="left")
    resultado["dado_disponivel"] = resultado["dado_disponivel"].fillna(False)

    return resultado

def build_choropleth_figure(cultura: str, variavel: str, ano: int) -> go.Figure:
    """Gera o mapa coroplético para os filtros selecionados."""
    t = perf_counter()
    df = get_choropleth_dataframe(cultura, variavel, ano)
    # print(f"Loading dataframe: {perf_counter()-t}")
    
    t = perf_counter()
    geojson = load_geojson()
    # print(f"Loading geojson: {perf_counter()-t}")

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

    # com_dado = df[df["dado_disponivel"]]
    com_dado = df[df["valor"] >= 0]
    sem_dado = df[~df["dado_disponivel"]]
    # sem_dado = df[df["valor"].fillna(0) <= 0]

    hovertemplate = (
        "<b>%{customdata[0]}</b><br>"
        "Cultura: %{customdata[1]}<br>"
        "Variável: %{customdata[2]}<br>"
        "Ano: %{customdata[3]}<br>"
        "Valor: %{customdata[4]}<extra></extra>"
    )
    custom_cols = ["no_mun", "cultura", "variavel", "ano", "valor_label"]

    t = perf_counter()
    fig = go.Figure()

    if not sem_dado.empty:
        fig.add_trace(
            go.Choroplethmap(
                geojson=geojson,
                locations=sem_dado["co_mun"],
                z=[0] * len(sem_dado),
                featureidkey="properties.CD_MUN",
                colorscale=[[0, "#d9d9d9"], [1, "#d9d9d9"]],
                showscale=False,
                marker_line_width=0.6,
                marker_line_color="#888888",
                customdata=sem_dado[custom_cols].to_numpy(),
                hovertemplate=hovertemplate,
                name="Sem dado disponível",
            )
        )

    fig.add_trace(
        go.Choroplethmap(
            geojson=geojson,
            locations=com_dado["co_mun"],
            z=com_dado["valor"],
            featureidkey="properties.CD_MUN",
            colorscale="YlGn",
            colorbar=dict(title=variavel.split(" (")[0]),
            marker_line_width=0.6,
            marker_line_color="#666666",
            customdata=com_dado[custom_cols].to_numpy(),
            hovertemplate=hovertemplate,
            name="",
        )
    )

    fig.update_layout(
        map=dict(center=ALAGOAS_CENTER, zoom=ALAGOAS_ZOOM, style="open-street-map"),
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
    )
    # print(f"Loading figura: {perf_counter()-t}")

    return fig
