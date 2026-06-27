import pandas as pd
import bar_chart_race as bcr

def gerar_bar_chart_race(
    df,
    entidade_fixa,
    valor_entidade_fixa,
    metrica,
    arquivo_saida,
    top_n=15,
    titulo=None
):
    """
    Gera um Bar Chart Race.

    entidade_fixa:
        "produto_tipo"  -> municípios competem
        "no_mun"        -> culturas competem

    valor_entidade_fixa:
        Ex:
        "Cana-de-açúcar"
        "Arapiraca"

    metrica:
        Ex:
        "Valor da produção (Mil Reais)"
        "Área colhida (Hectares)"
        "Quantidade produzida (Toneladas)"
    """

    dados = df.copy()

    dados = dados[
        dados["produto_variavel"] == metrica
    ]

    dados = dados[
        dados[entidade_fixa] == valor_entidade_fixa
    ]

    dados["valor"] = (
        dados["valor"]
        .astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
    )

    dados["valor"] = pd.to_numeric(
        dados["valor"],
        errors="coerce"
    )

    dados = dados.dropna(subset=["valor"])



    if entidade_fixa == "produto_tipo":
        eixo_competicao = "no_mun"

    elif entidade_fixa == "no_mun":
        eixo_competicao = "produto_tipo"

    else:
        raise ValueError(
            "entidade_fixa deve ser "
            "'produto_tipo' ou 'no_mun'"
        )


    agrupado = (
        dados.groupby(
            ["ano", eixo_competicao]
        )["valor"]
        .sum()
        .reset_index()
    )
    

    race_df = agrupado.pivot(
        index="ano",
        columns=eixo_competicao,
        values="valor"
    )

    race_df = race_df.fillna(0)

    race_df = race_df.sort_index()


    if titulo is None:
        if entidade_fixa == "produto_tipo":
            titulo = (f"Municípios produtores de {valor_entidade_fixa}")
        else:
            titulo = (f"Produção agrícola em {valor_entidade_fixa}")

    bcr.bar_chart_race(
        df=race_df,
        filename=arquivo_saida,
        orientation="h",
        sort="desc",
        n_bars=top_n,
        fixed_order=False,
        fixed_max=True,
        steps_per_period=20,
        interpolate_period=True,
        period_length=1200,
        # title=titulo,
        title=f"{titulo}\n{metrica}",
        bar_size=.95,
        figsize=(8, 5),
        dpi=144,
        period_label={
            "x": .98,
            "y": .15,
            "ha": "right",
            "va": "center",
            "size": 18
        }
    )

    print(
        f"Vídeo gerado com sucesso: "
        f"{arquivo_saida}"
    )
    
def main():
    ARQUIVO = "Producao_Agricola_Municipio.csv"

    CULTURA = "Cana-de-açúcar"

    TOP_N = 10

    df = pd.read_csv(ARQUIVO)

    # Cana ao longo do tempo
    # gerar_bar_chart_race(
    #     df,
    #     entidade_fixa="produto_tipo",
    #     valor_entidade_fixa="Cana-de-açúcar",
    #     metrica="Valor da produção (Mil Reais)",
    #     top_n=TOP_N,
    #     arquivo_saida="cana.mp4"
    # )
    
    print(bcr.__version__)
    
    # Evolução agrícola de Penedo
    gerar_bar_chart_race(
        df,
        entidade_fixa="no_mun",
        valor_entidade_fixa="Penedo",
        metrica="Quantidade produzida (Toneladas)",
        top_n=TOP_N,
        arquivo_saida="penedo.mp4"
    )
    
if __name__ == "__main__":
    main()