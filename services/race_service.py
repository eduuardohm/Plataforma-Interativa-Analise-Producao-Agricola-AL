from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from services.data_loader import load_pam_data, TOTAL_LABEL

MODO_CULTURA_FIXA = "cultura_fixa"
MODO_MUNICIPIO_FIXO = "municipio_fixo"

N_BARRAS_MIN = 5
N_BARRAS_MAX = 15
N_BARRAS_PADRAO = 10


def _build_ranking(df_filtrado: pd.DataFrame, categoria_col: str, n_barras: int) -> pd.DataFrame:
    registros = []
    for ano, grupo in df_filtrado.groupby("ano"):
        validos = grupo.dropna(subset=["valor"]).sort_values("valor", ascending=False)
        top = validos.head(n_barras).reset_index(drop=True)
        if top.empty:
            continue
        top["rank"] = range(1, len(top) + 1)
        registros.append(top)
    if not registros:
        return pd.DataFrame(columns=[categoria_col, "valor", "ano", "rank"])
    return pd.concat(registros, ignore_index=True)


def get_race_dataframe(modo: str, referencia: str, variavel: str, n_barras: int = N_BARRAS_PADRAO) -> pd.DataFrame:
    
    df = load_pam_data()
    df = df[df["produto_variavel"] == variavel]

    if modo == MODO_CULTURA_FIXA:
        filtrado = df[df["produto_tipo"] == referencia].copy()
        categoria_col = "no_mun"
    elif modo == MODO_MUNICIPIO_FIXO:
        filtrado = df[
            (df["co_mun"] == referencia) & (df["produto_tipo"] != TOTAL_LABEL)
        ].copy()
        categoria_col = "produto_tipo"
    else:
        raise ValueError(f"Modo inválido: {modo}")

    ranking = _build_ranking(filtrado, categoria_col, n_barras)
    if ranking.empty:
        return pd.DataFrame(columns=["ano", "categoria", "valor", "rank"])

    ranking = ranking.rename(columns={categoria_col: "categoria"})
    ranking["ano"] = ranking["ano"].astype(int)
    return ranking[["ano", "categoria", "valor", "rank"]].sort_values(["ano", "rank"])


def build_race_figure(ranking_df: pd.DataFrame, variavel_label: str, n_barras: int) -> go.Figure:

    if ranking_df.empty:
        fig = go.Figure()
        fig.update_layout(
            annotations=[
                dict(
                    text="Sem dados disponíveis para esta combinação de filtros.",
                    showarrow=False,
                    font=dict(size=16),
                )
            ]
        )
        return fig

    max_valor = ranking_df["valor"].max()
    anos = sorted(ranking_df["ano"].unique())

    fig = px.bar(
        ranking_df,
        x="valor",
        y="rank",
        color="categoria",
        orientation="h",
        animation_frame="ano",
        animation_group="categoria",
        text="categoria",
        range_x=[0, max_valor * 1.15],
        labels={"valor": variavel_label, "rank": "", "ano": "Ano"},
    )

    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_yaxes(
        autorange="reversed",
        tickmode="array",
        tickvals=list(range(1, n_barras + 1)),
        ticktext=[f"{i}º" for i in range(1, n_barras + 1)],
        title=None,
    )
    fig.update_layout(
        showlegend=False,
        margin=dict(l=40, r=120, t=60, b=40),
    )

    # Controles da animação
    if fig.frames:
        primeiro_frame = fig.frames[0].name
        fig.update_layout(
            updatemenus=[
                {
                    "type": "buttons",
                    "direction": "left",
                    "x": 0.0,
                    "y": 1.12,
                    "xanchor": "left",
                    "buttons": [
                        {
                            "label": "▶ Play",
                            "method": "animate",
                            "args": [
                                None,
                                {
                                    "frame": {"duration": 800, "redraw": True},
                                    "fromcurrent": True,
                                    "transition": {"duration": 300},
                                },
                            ],
                        },
                        {
                            "label": "⏸ Pause",
                            "method": "animate",
                            "args": [
                                [None],
                                {
                                    "frame": {"duration": 0, "redraw": False},
                                    "mode": "immediate",
                                },
                            ],
                        },
                        {
                            "label": "⏮ Reiniciar",
                            "method": "animate",
                            "args": [
                                [primeiro_frame],
                                {
                                    "frame": {"duration": 0, "redraw": True},
                                    "mode": "immediate",
                                },
                            ],
                        },
                    ],
                }
            ],
            sliders=[
                {
                    **fig.layout.sliders[0].to_plotly_json(),
                    "y": -0.08,
                }
            ]
            if fig.layout.sliders
            else None,
        )

    return fig
