# P3 - Atividade de Fundamentos De Computação
Docente: Rondineli Seba Salomão
Discentes:João da Rocha Pereira, Manoel Pinheiro de Moura Carvalhedo, Ricardo Victor Lima Araùjo, Yuri Melo Souza
🌊 Balneabilidade em São Luís

Informação clara, acessível e confiável para aproveitar o litoral ludovicense com mais segurança, saúde e consciência ambiental.

Seja muito bem-vindo(a) a este projeto! A ideia aqui é aproximar dados técnicos de monitoramento ambiental do cotidiano de quem vive, visita ou cuida das praias de São Luís. Muitas vezes, informações importantes sobre a qualidade da água ficam dispersas ou difíceis de interpretar na hora de decidir um passeio — e este projeto nasce justamente para tornar esse acesso mais simples, transparente e humano.

📍 Etapa 1 – Compreensão do problema

Qual problema será resolvido? A dificuldade de moradores, turistas e banhistas de São Luís consultarem de forma rápida, clara e acessível se um trecho de praia está próprio ou impróprio para banho com base na concentração de coliformes fecais (medida em NMP/100 mL) e em condições ambientais associadas (como chuvas recentes).

Quem será beneficiado? Frequentadores das praias ludovicenses (moradores, famílias, praticantes de esportes aquáticos e turistas), além de projetos de educação ambiental e conscientização sobre saneamento e saúde pública.

Como a computação pode contribuir? Automatizando a leitura e classificação dos dados de monitoramento por ponto de coleta, aplicando regras de decisão consistentes, gerando alertas visuais imediatos (ex.: PRÓPRIA, ATENÇÃO / CHUVA RECENTE, IMPRÓPRIA) e permitindo consultas rápidas por praia ou histórico recente.

🧩 Como o projeto se organiza na prática

Para que a informação faça sentido no dia a dia de quem consulta, o projeto é pensado em torno de três pilares principais:

Pontos de monitoramento: Organização das informações por trechos/pontos de coleta do litoral, facilitando a busca por localidade.

Critérios e contexto ambiental: Combinação dos indicadores de coliformes fecais (NMP/100 mL) com fatores que influenciam a qualidade da água, como episódios de chuva recente.

Comunicação visual imediata: Tradução dos resultados em status diretos (PRÓPRIA, ATENÇÃO / CHUVA RECENTE, IMPRÓPRIA) e visualização do histórico recente para acompanhar tendências ao longo do tempo.

💡 O que torna essa iniciativa especial

Acolhimento e clareza: Pensado para qualquer pessoa — não apenas para especialistas — entender rapidamente o cenário antes de ir à praia.

Prevenção e cuidado: Apoia escolhas mais seguras para a saúde dos banhistas e para o lazer em família.

Educação e cidadania: Contribui para dar visibilidade ao tema do saneamento e da preservação costeira de forma construtiva e educativa.

🗺️ Visão de evolução do projeto

Este repositório está estruturado a partir da Etapa 1 – Compreensão do problema, estabelecendo a base conceitual e o propósito da solução. A partir daqui, o projeto pode evoluir naturalmente para:

Definição detalhada das regras de classificação e estrutura dos dados de entrada;

Desenvolvimento da lógica de processamento e consulta por ponto ou período;

Criação de uma interface amigável e responsiva para visualização rápida dos status e históricos.

🤝 Contribuições e feedback

Sugestões, ideias de melhoria, correções ou trocas de experiência sobre dados ambientais, educação costeira ou desenvolvimento são super bem-vindas! Sinta-se à vontade para abrir uma issue ou compartilhar suas impressões.

📍 Etapa 2 – Pensamento Computacional· Modelagem lógica para o monitoramento da qualidade da água e sinalização clara para o litoral ludovicense.

📌 Sobre o Projeto

As praias de São Luís fazem parte da paisagem, do lazer e da vida cotidiana da cidade — mas avaliar se o banho de mar está propício exige atenção a fatores ambientais concretos. Este projeto aplica os pilares do pensamento computacional para estruturar um sistema capaz de organizar pontos de coleta, processar indicadores essenciais e apresentar uma leitura direta sobre a balneabilidade de cada trecho analisado.

Mais do que lidar com números isolados, a proposta traduz variáveis técnicas (como concentração de coliformes fecais e chuvas recentes) em uma sinalização compreensível e útil para o público.


🧠 Pensamento Computacional Aplicado

1. Decomposição do Problema
O sistema é dividido em quatro etapas independentes para tornar a construção, a manutenção e a verificação mais claras:

1. Cadastro / seleção de pontos:Organização e escolha dos pontos de monitoramento nas praias de São Luís.
2. Entrada ou simulação de medições:Registro ou simulação dos níveis de coliformes fecais (`NMP/100 mL`) e da ocorrência de chuva nas últimas 24h.
3. Validação e classificação:Avaliação de cada amostra ou ponto com base em faixas e critérios definidos para determinar a condição de balneabilidade.
4. Exibição e resumo:Apresentação da sinalização final de cada ponto e de um resumo geral das praias analisadas.

2. Identificação de Padrões
A lógica do modelo considera comportamentos recorrentes observados no monitoramento costeiro e urbano:

* Efeito das chuvas:Concentrações mais altas de coliformes costumam aparecer após chuvas, impulsionadas pelo escoamento superficial e pela drenagem.
* Proximidade de descargas:Áreas próximas a saídas de drenagem ou esgoto merecem atenção especial na leitura dos resultados.
* Avaliação periódica e faixas:A classificação apoia-se em faixas de limite e na recorrência das medições para acompanhar mudanças ao longo do tempo.

3. Abstração
Para manter o protótipo objetivo e focado na regra de decisão, cada ponto de praia é representado apenas pelos dados essenciais, deixando de lado complexidades físicas externas ao escopo do protótipo:

| Atributo | Descrição |
| :--- | :--- |
| `nome_praia` | Nome da praia monitorada em São Luís |
| `ponto_coleta` | Identificação ou localização específica do ponto amostrado |
| `historico_coliformes` | Registros das medições de coliformes fecais (`NMP/100 mL`) |
| `chuva_24h` | Indicador/registro de ocorrência de chuva nas últimas 24 horas |

#4. Estratégia de Solução
A solução será desenvolvida como um programa modular em Python com as seguintes responsabilidades principais:

* Armazenar os dados dos pontos de monitoramento de São Luís.
* Calcular a condição atual de cada ponto segundo faixas e critérios estabelecidos no código.
* Exibir um painel no terminal com sinalização clara e resumo geral para o usuário.

🔄 Visão Geral do Fluxo

[Pontos em São Luís] + [Coliformes (NMP/100 mL) & Chuva 24h]
                          │
                          ▼
          [Validação e Classificação por Faixas]
                          │
                          ▼
     [Painel no Terminal com Sinalização + Resumo Geral]


Registro_Praia = {
    "praia": Texto (ex.: "Praia de São Marcos"),
    "ponto": Texto (ex.: "P02 - Próximo ao posto salva-vidas"),
    "amostras_nmp_100ml": Lista de números reais/inteiros (ex.: [320, 450, 280, 510, 600]),
    "chuva_24h": Booleano (Verdadeiro/Falso)
}
```[cite: 1]

---

## 🔄 Fluxo da Solução

O algoritmo percorre os pontos cadastrados em São Luís, calcula a última medição e o percentual de amostras acima do limite, prioriza alertas de limite ou chuva nas últimas 24h e exibe o status com a respectiva justificativa[cite: 1, 2]:

```text
INICIO
    DEFINIR limite_alerta = 1000   // NMP/100 mL (ajustável conforme critério adotado)
    CARREGAR lista de pontos das praias de São Luís

    PARA CADA ponto NA lista:
        OBTER ultima_medicao = ultimo valor de ponto.amostras_nmp_100ml
        CALCULAR percentual_acima = (quantidade de amostras > limite_alerta / total de amostras) * 100

        SE ultima_medicao > limite_alerta OU percentual_acima > 20 ENTAO
            status = "IMPRÓPRIA PARA BANHO"
            motivo = "Coliformes acima do limite aceitável"
        SENAO SE ponto.chuva_24h == VERDADEIRO ENTAO
            status = "IMPRÓPRIA / ATENÇÃO (CHUVA)"
            motivo = "Evitar banho nas 24h após chuva"
        SENAO
            status = "PRÓPRIA PARA BANHO"
            motivo = "Parâmetros dentro do limite"
        FIM SE

        EXIBIR ponto.praia, ponto.ponto, ultima_medicao, status, motivo
    FIM PARA
FIM
```[cite: 2]

---

## 🚀 Onde Queremos Chegar

- **Agora:** estruturação da lógica de balneabilidade, validação de entradas e representação dos dados por ponto em São Luís[cite: 1, 2].
- **Em seguida:** implementação do código, consolidação do resumo das praias monitoradas e testes com diferentes cenários[cite: 1, 2].
- **Evolução com IA:** previsão de risco pós-chuva, detecção de anomalias e geração de orientações acessíveis para a comunidade.

---

## 🌴 Feito com Carinho por São Luís

Se você quer somar ideias, sugerir melhorias, contribuir com código ou ajudar na parte de dados e IA, este repositório está de portas abertas. Abra uma *issue* ou envie um *pull request* — toda colaboração ajuda a cuidar melhor das nossas praias.
```
Etapa 5 – Reflexão crítica
João da Rocha Pereira
 * Aprendizados: Entendi melhor a lógica e a organização por trás do projeto.
 * Qualidade da água e saúde ambiental em São Luís: Aproximou o tema da realidade local e do dia a dia.
 * Dificuldades e como foram superadas: Tive alguns percalços no caminho, mas fomos ajustando juntos e deu tudo certo.
Manoel Pinheiro de Moura Carvalhedo
 * Aprendizados: Reforcei pontos importantes de programação e estruturação.
 * Qualidade da água e saúde ambiental em São Luís: Mostrou como aplicar o conteúdo a uma questão da cidade.
 * Dificuldades e como foram superadas: Houve uns tropeços iniciais, resolvidos com calma e conversa na equipe.
Ricardo Victor Lima Araújo
 * Aprendizados: Ganhei mais clareza na hora de estruturar o raciocínio.
 * Qualidade da água e saúde ambiental em São Luís: Deu mais sentido prático ligar a ideia a um problema real daqui.
 * Dificuldades e como foram superadas: Enfrentei algumas partes mais travadas, mas conseguimos contornar testando.
Yuri Melo Souza
 * Aprendizados: Pratiquei bastante a lógica e a visão geral do desenvolvimento.
 * Qualidade da água e saúde ambiental em São Luís: Conectou o trabalho a algo próximo da nossa realidade.
 * Dificuldades e como foram superadas: Surgiram certas dúvidas durante o processo, superadas alinhando com o grupo.
