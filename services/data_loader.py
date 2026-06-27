from __future__ import annotations

import json
from pathlib import Path
from functools import lru_cache

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CSV_PATH = DATA_DIR / "Producao_Agricola_Municipio.csv"
GEOJSON_PATH = DATA_DIR / "municipios_2022.geojson"

PLACEHOLDER_VALUES = ["..", "...", "-", "X"]

TOTAL_LABEL = "Total"

VARIAVEL_DISPLAY_ORDER = [
    "Área plantada ou destinada à colheita (Hectares)",
    "Área colhida (Hectares)",
    "Quantidade produzida (Toneladas)",
    "Rendimento médio da produção (Quilogramas por Hectare)",
    "Valor da produção (Mil Reais)",
    "Valor da produção - percentual do total geral",
]

class DataLoadError(Exception):
    """Erro ao carregar os arquivos de dados."""
    
@lru_cache(maxsize=1)
def load_pam_data() -> pd.DataFrame:

    if not CSV_PATH.exists():
        raise DataLoadError(
            f"Arquivo de dados não encontrado em '{CSV_PATH}'. "
            "Verifique se 'Producao_Agricola_Municipio.csv' está na pasta data/."
        )

    df = pd.read_csv(CSV_PATH, dtype={"co_mun": str})

    df["valor"] = pd.to_numeric(
        df["valor"].replace(PLACEHOLDER_VALUES, pd.NA), errors="coerce"
    )
    df["dado_disponivel"] = df["valor"].notna()

    return df


@lru_cache(maxsize=1)
def load_geojson() -> dict:
    if not GEOJSON_PATH.exists():
        raise DataLoadError(
            f"Arquivo GeoJSON não encontrado em '{GEOJSON_PATH}'.")
    with open(GEOJSON_PATH, encoding="utf-8") as f:
        return json.load(f)
    

def get_culturas(include_total: bool = False) -> list[str]:
    df = load_pam_data()
    culturas = sorted(df["produto_tipo"].unique())
    if not include_total:
        culturas = [c for c in culturas if c != TOTAL_LABEL]
    return culturas


def get_culturas_com_contagem(include_total: bool = False) -> list[dict]:
    df = load_pam_data()

    if not include_total:
        df = df[df["produto_tipo"] != TOTAL_LABEL]

    contagens = (
        df[
            (df["produto_variavel"] == "Quantidade produzida (Toneladas)")
            & (df["valor"] > 0)
        ]
        .groupby("produto_tipo")["co_mun"]
        .nunique()
    )

    return [
        {
            "label": f"{cultura} ({n})",
            "value": cultura,
        }
        for cultura, n in contagens.items()
    ]


def get_variaveis() -> list[str]:
    df = load_pam_data()
    disponiveis = set(df["produto_variavel"].unique())
    ordenadas = [v for v in VARIAVEL_DISPLAY_ORDER if v in disponiveis]
    extras = sorted(disponiveis - set(ordenadas))
    return ordenadas + extras


def get_anos() -> list[int]:
    df = load_pam_data()
    return sorted(df["ano"].unique().tolist())


def get_municipios() -> list[dict]:
    df = load_pam_data()
    municipios = (
        df[["co_mun", "no_mun"]]
        .drop_duplicates()
        .sort_values("no_mun")
        .to_dict("records")
    )
    return municipios
