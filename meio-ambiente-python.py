# Monitoramento de Coliformes Fecais - Praias de São Luís
# Mantém o estilo de menus, match/case, validação e barras do seu código,
# adicionando funções simples e um dicionário principal.

PRAIAS_SAO_LUIS = {
    "Ponta d'Areia": {"coliformes": 1200.0, "chuva_24h": False},
    "São Marcos": {"coliformes": 280.0, "chuva_24h": False},
    "Calhau": {"coliformes": 550.0, "chuva_24h": True},
    "Olho d'Água": {"coliformes": 210.0, "chuva_24h": False},
}

LIMITE_COLIFORMES = 1000.0  # NMP/100 mL (critério didático do protótipo)

def ler_opcao_inteira(mensagem):
    while True:
        entrada = input(mensagem)
        if entrada == "":
            print("Entrada Inválida")
            continue

        valido = True
        for i in range(len(entrada)):
            caractere = entrada[i]
            if not ("0" <= caractere <= "9"):
                print("Inválido, Tente Novamente \n")
                valido = False
                break

        if valido:
            return int(entrada)

def main():
    operador = 1

    while operador != 0:
        print("=============================================")
        print("Monitoramento de Praias - São Luís (MA)")
        print("=============================================")
        print("1 - Registrar Medição / Chuva")
        print("2 - Consultar Medições das Praias")
        print("3 - Sinalizar Condição para Banho")
        print("4 - Ver Estatísticas e Gráfico")
        print("5 - Sair")
        print("=============================================")

        escolha = ler_opcao_inteira("Digite a opção: ")

        match escolha:
            case 1:
                registrar_medicao(PRAIAS_SAO_LUIS)
            case 2:
                consultar_praias(PRAIAS_SAO_LUIS)
            case 3:
                consultar_balneabilidade(PRAIAS_SAO_LUIS)
            case 4:
                ver_estatisticas(PRAIAS_SAO_LUIS)
            case 5:
                print("Até Mais")
                operador = 0
            case _:
                print("Opção Inválida")


if __name__ == "__main__":
    main()