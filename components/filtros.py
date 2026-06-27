from dash import dcc, html


def filtro_card(label: str, component) -> html.Div:
    """Envelope visual padrão para qualquer filtro (label + controle)."""
    return html.Div(
        [html.Label(label, className="filtro-label"), component],
        className="filtro-card",
    )


# def cultura_dropdown(id_: str, culturas: list[str], value: str | None = None) -> dcc.Dropdown:
#     return dcc.Dropdown(
#         id=id_,
#         # options=[{"label": c, "value": c} for c in culturas],
#         options=culturas,
#         value=value if value in culturas else (culturas[0] if culturas else None),
#         clearable=False,
#         searchable=True,
#     )

def cultura_dropdown(id_, options, value=None):
    return dcc.Dropdown(
        id=id_,
        options=options,
        value=value,
        clearable=False,
        searchable=True,
    )

def variavel_dropdown(id_: str, variaveis: list[str], value: str | None = None) -> dcc.Dropdown:
    return dcc.Dropdown(
        id=id_,
        options=[{"label": v, "value": v} for v in variaveis],
        value=value if value in variaveis else (variaveis[0] if variaveis else None),
        clearable=False,
    )


def municipio_dropdown(id_: str, municipios: list[dict], value: str | None = None) -> dcc.Dropdown:
    options = [{"label": m["no_mun"], "value": m["co_mun"]} for m in municipios]
    valores_validos = {o["value"] for o in options}
    return dcc.Dropdown(
        id=id_,
        options=options,
        value=value if value in valores_validos else (options[0]["value"] if options else None),
        clearable=False,
        searchable=True,
    )


def ano_slider(id_: str, anos: list[int], value: int | None = None) -> dcc.Slider:
    ano_min, ano_max = min(anos), max(anos)
    marks = {a: str(a) for a in anos if a == ano_min or a == ano_max or a % 5 == 0}
    return dcc.Slider(
        id=id_,
        min=ano_min,
        max=ano_max,
        step=1,
        value=value if value in anos else ano_max,
        marks=marks,
        tooltip={"placement": "bottom", "always_visible": True},
    )


def n_barras_slider(id_: str, value: int = 10, minimo: int = 5, maximo: int = 15) -> dcc.Slider:
    return dcc.Slider(
        id=id_,
        min=minimo,
        max=maximo,
        step=1,
        value=value,
        marks={i: str(i) for i in range(minimo, maximo + 1)},
    )
