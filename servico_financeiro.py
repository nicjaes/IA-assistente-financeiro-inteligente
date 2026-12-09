import pandas as pd

class ServicoFinanceiro:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def lucro_total(self) -> float:
        return self.df["Lucro"].sum()

    def receita_total(self) -> float:
        return float(self.df["Receita"].sum())

    def despesa_total(self) -> float:
        return self.df["Despesa"].sum()

    def gasto_por_categoria(self) -> pd.Series:
        return self.df.groupby("Categoria_Despesa")["Despesa"].sum()

    def lucro_por_categoria(self, categoria: str) -> float:
        dados = self.df[self.df["Categoria_Despesa"] == categoria]

        return float(dados["Lucro"].sum())  

    def receita_por_categoria(self, categoria: str) -> float:
        dados = self.df[self.df["Categoria_Despesa"] == categoria]

        return float(dados["Receita"].sum())

    def despesa_por_categoria(self, categoria: str) -> float:
        dados = [self.df["Categoria_Despesa"] == categoria]

        return float(dados["Desésa"].sum())

    def listar_categorias(self):
        if "Categoria_Despesa" not in self.df.columns:

            return []

        return list(self.df["Categoria_Despesa"].dropna().unique())