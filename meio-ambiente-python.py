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

def avaliar_praia(dados_praia):
    coliformes = dados_praia["coliformes"]
    chuva = dados_praia["chuva_24h"]

    if coliformes > LIMITE_COLIFORMES:
        return "IMPRÓPRIA PARA BANHO", "Coliformes acima do limite"
    elif chuva:
        return "IMPRÓPRIA / CAUTELA", "Chuva nas últimas 24h"
    else:
        return "PRÓPRIA PARA BANHO", "Dentro do limite e sem chuva recente"

def escolher_praia(dados):
    nomes = list(dados.keys())
    
    print("=============================================")
    print("=== Praias de São Luís ===")
    print("=============================================")
    
    for i in range(len(nomes)):
        print(f"{i + 1}. {nomes[i]}")
    
    print("=============================================")

    while True:
        escolha = ler_opcao_inteira("Escolha o número da praia: ")
        
        if 1 <= escolha <= len(nomes):
            return nomes[escolha - 1]
        
        print("Opção Inválida, Digite Novamente")

def ver_estatisticas(dados):
    print("========================================")
    print("     === Estatísticas === ")
    print("========================================")

    soma = 0.0
    for info in dados.values():
        soma += info["coliformes"]

    if soma > 0:
        print(" Percentual de Coliformes por Praia: ")
        for praia, info in dados.items():
            perc = (info["coliformes"] / soma) * 100
            print(f"{praia}: {perc:.2f}%")
    else:
        print(" Não há medições registradas para gerar estatísticas. ")

    print("========================================")
    print("     === Gráfico === ")
    print("========================================")

    if soma > 0:
        for praia, info in dados.items():
            print(f"{praia}: ", end="")
            barra = int(info["coliformes"] / 50)
            for a in range(barra):
                print("█", end="")
            print("\n")
    else:
        print("Não podemos montar os Gráficos")
        
def consultar_praias(dados):
    print("== Consultar Medições das Praias ==")
    soma = 0.0

    for praia, info in dados.items():
        status, motivo = avaliar_praia(info)
        chuva_texto = "Sim" if info["chuva_24h"] else "Não"
        print(
            f"{praia}: {info['coliformes']:.1f} NMP/100mL | "
            f"Chuva 24h: {chuva_texto} -> {status} ({motivo})"
        )
        soma += info["coliformes"]

    media = soma / len(dados)
    print(f"Média geral de coliformes entre as praias: {media:.1f} NMP/100 mL")


def consultar_balneabilidade(dados):
    print("== Sinalização para Banho ==")
    proprias = 0
    improprias = 0

    for praia, info in dados.items():
        status, motivo = avaliar_praia(info)
        if status == "PRÓPRIA PARA BANHO":
            proprias += 1
            print(f"[PRÓPRIA] {praia} - {motivo}")
        else:
            improprias += 1
            print(f"[{status}] {praia} - {motivo}")

    print(f"\nResumo: {proprias} praia(s) própria(s) | {improprias} praia(s) imprópria(s)/atenção")


def registrar_medicao(dados):
    
    operador_medicao = 1
    
    while operador_medicao != 3:
        print("=============================================")
        print("=== Registrar Medição / Chuva ===")
        print("=============================================")
        print("1. Registrar Nova Medição de Coliformes")
        print("2. Atualizar Chuva nas Últimas 24h")
        print("3. Voltar ao Menu Principal")
        print("=============================================")
        
        escolha = ler_opcao_inteira("Digite a opção: ")
        
        match escolha:
            case 1:
                praia = escolher_praia(dados)
                while True:
                    valor = float(input("Digite os coliformes (NMP/100 mL): "))
                    if valor >= 0:
                        dados[praia]["coliformes"] = valor
                        print("Medição Cadastrada!")
                        break
                    else:
                        print("Valor Inválido, informe Novamente")
            case 2:
                praia = escolher_praia(dados)
                
                print("1. Sim (houve chuva nas útimas 24h)")
                print("2. Não (sem chuva nas últimas 24h)")
                
                while True:
                    op_chuva = ler_opcao_inteira("Digite a opção: ")
                    if op_chuva == 1:
                        dados[praia]["chuva_24h"] = True
                        print("Chuva registrada!")
                        break
                    elif op_chuva == 2:
                        dados[praia]["chuva_24h"] = False
                        print("Sem chuva registrada!")
                        break
                    else:
                        print("Opção Inválida, informe novamente")
            
            case 3:
                print("Voltando...")
                
                operador_medicao = 3
            
            case _:
                print("Opção Inválida")
            
if __name__ == "__main__":                            
    main()