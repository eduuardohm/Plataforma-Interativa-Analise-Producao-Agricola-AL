import dash
from dash import html

from components.navbar import navbar
from services.data_loader import load_pam_data, load_geojson, DataLoadError

app = dash.Dash(
    __name__,
    use_pages=True,
    suppress_callback_exceptions=True,
    title="PAM Alagoas",
)

try:
    load_pam_data()
    load_geojson()
    _erro_inicializacao = None
except DataLoadError as exc:
    _erro_inicializacao = str(exc)

if _erro_inicializacao:
    app.layout = html.Div(
        html.Div(
            [
                html.H2("Erro ao carregar os dados"),
                html.P(_erro_inicializacao),
            ],
            className="erro-inicializacao",
        )
    )
else:
    app.layout = html.Div(
        [
            navbar(),
            html.Main(dash.page_container, className="page-content"),
        ]
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8050)
