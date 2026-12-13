# P3 - Atividade de Fundamentos De Computação
# Monitoramento de Coliformes Fecais nas Praias de São Luís — MA

* **Instituição:** Universidade Federal do Maranhão (UFMA)
* **Curso:** Ciência e Tecnologia
* **Disciplina:** Fundamentos da Computação
* **Docente:** Rondineli Seba Salomão
* **Discentes:** João da Rocha Pereira, Manoel Pinheiro de Moura Carvalhedo, Ricardo Victor Lima Araújo, Yuri Melo Souza
* **Descrição do Problema:** Avaliar a concentração de coliformes fecais nas praias de São Luís — MA para identificar a condição de balneabilidade e informar se o local está próprio ou impróprio para banho, prevenindo riscos à saúde pública e ao meio ambiente.
* **Fundamentos Computacionais Utilizados:** Lógica de programação, estruturas de controle (condicionais e repetição), tipos e estruturas de dados, operações de entrada, processamento e saída (E/P/S), modularidade e validação de dados.
* **Solução Proposta:** Programa que mede/processa os índices de coliformes fecais das praias de São Luís e emite uma sinalização clara indicando se a praia está própria ou imprópria para banho[cite: 1].

# 🌊 Balneabilidade em São Luís

Seja muito bem-vindo(a) a este projeto. A proposta aqui é aproximar dados técnicos de monitoramento ambiental do cotidiano de quem vive, visita ou cuida das praias de São Luís. Muitas vezes, informações importantes sobre a qualidade da água ficam dispersas ou difíceis de interpretar na hora de decidir um passeio — e este projeto nasce justamente para tornar esse acesso mais simples, transparente e humano.

### 📌 Guia Rápido de Leitura dos Status

* **`PRÓPRIA PARA BANHO`:** Concentrações de coliformes dentro do limite aceitável e sem alerta de chuva nas últimas 24 horas.
* **`IMPRÓPRIA / ATENÇÃO (CHUVA)`:** Episódio de chuva nas últimas 24 horas, com risco de escoamento superficial e drenagem urbana.
* **`IMPRÓPRIA PARA BANHO`:** Última medição acima do limite de alerta ou percentual recorrente de amostras fora da faixa aceitável.

---

## 📍 Etapa 1 – Compreensão do problema

### 🎯 Qual problema será resolvido?
A dificuldade de moradores, turistas e banhistas de São Luís consultarem de forma rápida, clara e acessível se um trecho de praia está próprio ou impróprio para banho com base na concentração de coliformes fecais (ou termotolerantes, medida em `NMP/100 mL` — Número Mais Provável por 100 mililitros) e em condições ambientais associadas, como chuvas recentes e escoamento urbano.

### 👥 Quem será beneficiado?
Frequentadores das praias ludovicenses (moradores, famílias, praticantes de esportes aquáticos, pescadores artesanais e turistas), além de iniciativas de educação ambiental, pesquisadores e ações de conscientização sobre saneamento básico e saúde pública.

### 💻 Como a computação pode contribuir?
Automatizando a leitura, validação e classificação dos dados de monitoramento por ponto de coleta, aplicando regras de decisão consistentes e auditáveis, gerando alertas visuais imediatos (ex.: `PRÓPRIA PARA BANHO`, `IMPRÓPRIA / ATENÇÃO (CHUVA)`, `IMPRÓPRIA PARA BANHO`) e permitindo consultas rápidas por praia, ponto ou histórico recente, além de consolidar resumos estatísticos do litoral.

### 🧩 Organização prática e diferenciais

* **Pontos de monitoramento:** Organização das informações por praias e trechos/pontos de coleta do litoral de São Luís (como Ponta d'Areia, São Marcos, Calhau, Olho d'Água e Araçagi), facilitando a busca por localidade.
* **Critérios e contexto ambiental:** Combinação dos indicadores microbiológicos (`NMP/100 mL`) com fatores ambientais que alteram rapidamente a qualidade da água, como chuvas nas últimas 24 horas e presença de galerias pluviais ou córregos.
* **Comunicação visual imediata:** Tradução de séries numéricas e condições climáticas em status diretos e justificativas claras, acompanhadas do histórico recente para observar tendências.
* **Acolhimento e clareza:** Linguagem acessível para que qualquer pessoa — não apenas especialistas — entenda o cenário e o motivo da sinalização antes de entrar no mar.
* **Prevenção e cuidado:** Apoia escolhas mais seguras para a saúde dos banhistas (reduzindo riscos gastrointestinais, dermatológicos ou de infecções) e para o lazer em família.
* **Educação e cidadania:** Dá visibilidade ao impacto do saneamento e do descarte irregular de resíduos sobre o ecossistema costeiro de forma construtiva e educativa.

---

## 🧠 Etapa 2 – Pensamento computacional

> *"Mais do que lidar com números isolados, a proposta traduz variáveis técnicas — como concentração de coliformes fecais e chuvas recentes — em uma sinalização compreensível e útil para o público."*

As praias da ilha de São Luís fazem parte da paisagem, do lazer e da vida cotidiana da cidade — mas avaliar se o banho de mar está propício exige atenção a variáveis ambientais concretas. Este projeto aplica os pilares do pensamento computacional para estruturar um sistema capaz de organizar pontos de coleta, processar indicadores essenciais e apresentar uma leitura direta sobre a balneabilidade de cada trecho analisado.

### 🔨 Decomposição do problema
O sistema é dividido em quatro módulos ou etapas independentes para facilitar a construção, os testes e a manutenção:

1. **Cadastro / seleção de pontos:** Organização e seleção dos trechos e pontos de monitoramento nas praias de São Luís, associando cada registro à sua localização.
2. **Entrada ou simulação de medições:** Recebimento ou simulação das séries de coliformes (`NMP/100 mL`), da ocorrência de chuva nas últimas 24h e dos parâmetros de limite adotados no modelo.
3. **Validação e classificação:** Verificação da consistência dos dados (como listas não vazias e valores não negativos) e avaliação de cada ponto segundo faixas e regras de decisão para definir o status e o motivo.
4. **Exibição e resumo:** Apresentação do painel com a sinalização individual de cada ponto, justificativa do resultado e um resumo geral consolidado das praias analisadas.

### 🔎 Identificação de padrões
A lógica do modelo considera comportamentos recorrentes observados no monitoramento costeiro e urbano:

* **Efeito das chuvas:** Concentrações mais elevadas de microrganismos indicadores costumam surgir após chuvas, impulsionadas pela lavagem de superfícies impermeáveis, enxurradas e drenagem urbana.
* **Proximidade de descargas:** Trechos próximos a saídas de drenagem pluvial, canais ou esgoto exigem atenção redobrada na interpretação dos resultados.
* **Recorrência e faixas de limite:** Analisar apenas uma medição isolada pode esconder recorrências; por isso, combinar a última leitura com o percentual de amostras acima do limite ajuda a identificar padrões ao longo do tempo.

### 🧱 Abstração
Para manter o protótipo objetivo e focado na regra de decisão, cada ponto de praia é modelado apenas pelos dados essenciais ao cálculo da balneabilidade, deixando de lado variáveis físicas e oceanográficas mais complexas (como marés, correntes, salinidade, radiação solar ou temperatura da água) nesta fase inicial:

| Atributo | Tipo / Formato | Descrição |
| :--- | :--- | :--- |
| `nome_praia` | Texto (`str`) | Nome da praia monitorada em São Luís (ex.: `"Praia de São Marcos"`) |
| `ponto_coleta` | Texto (`str`) | Identificação ou referência local do ponto amostrado (ex.: `"P02 - Próximo ao posto salva-vidas"`) |
| `historico_coliformes` | Lista numérica (`list[int \| float]`) | Sequência cronológica das medições de coliformes (`NMP/100 mL`) |
| `chuva_24h` | Booleano (`bool`) | Indica se houve chuva nas últimas 24 horas (`True` / `False`) |

### 🛠️ Definição de uma estratégia de solução
A solução será desenvolvida como um programa modular em Python com responsabilidades bem separadas:

* **Camada de dados / simulação:** Armazenar ou gerar cenários de teste com os pontos de monitoramento de São Luís.
* **Camada de regras e classificação:** Validar entradas, calcular indicadores (`ultima_medicao` e `percentual_acima`) e determinar `status` e `motivo` com base em `limite_alerta`.
* **Camada de apresentação:** Exibir um painel claro no terminal com o diagnóstico de cada ponto e um resumo geral (quantidade de pontos próprios, em atenção/chuva e impróprios).

---

## 🔄 Etapa 3 – Representação da solução

### ⚙️ Identificação das entradas, processamento e saídas

* **Entradas:**
  * Lista de pontos de monitoramento cadastrados ou simulados em São Luís.
  * Histórico de medições em `NMP/100 mL` por ponto (`amostras_nmp_100ml`).
  * Indicador booleano de chuva nas últimas 24 horas (`chuva_24h`).
  * Limite de referência configurável (`limite_alerta`, padrão `1000` NMP/100 mL) e percentual máximo tolerado de amostras acima do limite (`20%`).
* **Processamento:**
  * Validação básica dos registros (ex.: verificar se há ao menos uma amostra e se os valores são numéricos e não negativos).
  * Obtenção da medição mais recente (`ultima_medicao`) e cálculo do percentual de amostras acima de `limite_alerta` (`percentual_acima`).
  * Aplicação da regra condicional com ordem de prioridade: excesso microbiológico (`ultima_medicao > limite_alerta` ou `percentual_acima > 20%`) tem prioridade sobre o alerta isolado de chuva nas últimas 24h (`chuva_24h == VERDADEIRO`), e caso contrário o ponto é classificado como próprio.
  * Contabilização dos totais por categoria para compor o resumo geral.
* **Saídas:**
  * Para cada ponto: identificação (`praia` e `ponto`), `ultima_medicao`, `percentual_acima` (quando aplicável), `status` (`IMPRÓPRIA PARA BANHO`, `IMPRÓPRIA / ATENÇÃO (CHUVA)` ou `PRÓPRIA PARA BANHO`) e `motivo` (justificativa legível).
  * Resumo geral consolidado dos pontos analisados no painel.

### 🗂️ Representação dos dados utilizados

```text
Registro_Praia = {
    "praia": Texto (ex.: "Praia de São Marcos"),
    "ponto": Texto (ex.: "P02 - Próximo ao posto salva-vidas"),
    "amostras_nmp_100ml": Lista de números reais/inteiros (ex.: [320, 450, 280, 510, 600]),
    "chuva_24h": Booleano (Verdadeiro/Falso)
}
```

### 📊 Fluxograma e pseudocódigo

```text
[Pontos em São Luís] + [Coliformes (NMP/100 mL) & Chuva 24h]
                          │
                          ▼
             [Validação dos Dados de Entrada]
                          │
                          ▼
       [Cálculo da Última Medição e % Acima do Limite]
                          │
                          ▼
          [Classificação por Critérios e Prioridade]
                          │
                          ▼
     [Painel no Terminal com Sinalização + Resumo Geral]
```

O algoritmo percorre os pontos cadastrados em São Luís, calcula a última medição e o percentual de amostras acima do limite, prioriza alertas de limite ou chuva nas últimas 24h e exibe o status com a respectiva justificativa:

```text
INICIO
    DEFINIR limite_alerta = 1000         // NMP/100 mL (ajustável conforme critério adotado)
    DEFINIR limite_percentual = 20       // Percentual máximo de amostras acima do limite
    CARREGAR lista de pontos das praias de São Luís

    PARA CADA ponto NA lista:
        SE ponto.amostras_nmp_100ml ESTIVER VAZIA ENTAO
            EXIBIR ponto.praia, ponto.ponto, "SEM DADOS", "Nenhuma amostra registrada"
            CONTINUAR PARA PROXIMO PONTO
        FIM SE

        OBTER ultima_medicao = ultimo valor de ponto.amostras_nmp_100ml
        CONTAR qtd_acima = quantidade de valores em ponto.amostras_nmp_100ml > limite_alerta
        CALCULAR percentual_acima = (qtd_acima / total de amostras) * 100

        SE ultima_medicao > limite_alerta OU percentual_acima > limite_percentual ENTAO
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

    EXIBIR resumo geral (total de pontos, próprias, atenção/chuva e impróprias)
FIM
```

## 🚀 Evolução e Contribuições

### 🛣️ Roadmap do projeto
* **Agora:** Estruturação da lógica de balneabilidade, validação de entradas e representação dos dados por ponto em São Luís.
* **Em seguida:** Implementação do código em Python, consolidação do resumo das praias monitoradas e testes com diferentes cenários (seca, chuva recente, recorrência alta e bordas de limite).
* **Evolução com IA:** Previsão de risco pós-chuva, detecção de anomalias nas séries históricas, interface amigável e geração de orientações acessíveis para a comunidade.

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
