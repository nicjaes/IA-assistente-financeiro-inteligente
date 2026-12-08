from carregador_excel import CarregadorExcel

from servico_financeiro import ServicoFinanceiro

from motor_conversacional import MotorConversacional 

from interface_tinker import AssistenteFinanceiroApp

def main():

    carregador = CarregadorExcel(
        nome_arquivo = "planilha_financeira_chat.xlsx"
        pasta_dados = "dados"
    )

    df =carregador.carregador_dataframe()
    servico = ServicoFinanceiro(df)
    motor = MotorConversacional(servico)
    app = AssistenteFinanceiroApp(motor)
    app.mainloop()

if __name__ == "__main__":
    main()