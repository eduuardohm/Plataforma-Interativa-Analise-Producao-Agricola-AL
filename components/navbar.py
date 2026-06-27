import dash
from dash import dcc, html


def navbar() -> html.Nav:
    links = [
        dcc.Link(
            page["name"],
            href=page["path"],
            className="navbar-link",
        )
        for page in dash.page_registry.values()
    ]
    return html.Nav(
        [
            html.Div("PAM Alagoas", className="navbar-brand"),
            html.Div(links, className="navbar-links"),
        ],
        className="navbar",
    )
