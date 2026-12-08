import os

import pandas as pd

class CarregadorExcel:
    def __init__(self, nome_arquivo: str, pasta_dados: str = "dados"):
        self.nome_arquivo = nome_arquivo

        self.pasta_dados = pasta_dados

    def obter_caminho_completo(self) -> str:
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        caminho_excel = os.path.join(pasta_atual, self.pasta_dados, self.nome_arquivo)

        return caminho_excel

    def carregar_dataframe(self) -> pd.DataFrame:
        caminho_excel = self.obter_caminho_completo()
        df = pd.read_excel(caminho_excel)

        if "Data" in df.columns:
            df["Data"] = pd.to_datetime(df["Data"])

        return df
