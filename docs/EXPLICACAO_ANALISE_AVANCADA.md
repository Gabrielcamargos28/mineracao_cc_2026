# Explicação Técnica: Análise de Mineração de Dados (Avançada)

Este documento detalha as melhorias e novas métricas introduzidas na segunda fase da análise.

## 1. Evolução da Vetorização: N-Gramas (Bigramas)
Na análise base, olhávamos apenas palavras soltas (*unigramas*). Na avançada, incluímos **Bigramas**.
- **Por que isso importa?** Palavras como "Recursos" e "Humanos" sozinhas têm significados genéricos. Juntas, "Recursos Humanos" definem uma área específica da Administração.
- **Impacto:** Os clusters tornaram-se muito mais coesos e fáceis de interpretar.

## 2. Validação Cruzada com Mapa de Calor (Heatmap)
Cruzamos o `Cluster` gerado pela IA com a `Área` preenchida pelos professores no Excel original.
- **O que o gráfico revela:** Ele mostra a "confusão" ou "precisão" do sistema. Se a área "Engenharia" aparece 90% dentro do Cluster 2, sabemos que o Cluster 2 é de fato focado em Exatas.
- **Utilidade:** Ajuda a validar se o aprendizado de máquina está alinhado com a realidade pedagógica do IFTM.

## 3. Análise Estatística de Extensão (Boxplots)
Analisamos a quantidade de caracteres de cada questão agrupada por Área.
- **Descoberta:** Identificamos quais disciplinas exigem mais leitura do aluno. Isso é importante para medir a carga cognitiva das avaliações na plataforma Pluri.
- **Visualização:** O gráfico de Boxplot permite ver a média, os quartis e os *outliers* (questões excessivamente longas).

## 4. Análise de Polaridade (Sentimento)
Usamos a biblioteca `TextBlob` para medir o tom linguístico das questões.
- **Escala:** Vai de -1 (muito negativo) a +1 (muito positivo).
- **Aplicação:** Embora questões acadêmicas devam ser neutras, essa métrica ajuda a identificar se há áreas que utilizam termos mais carregados (ex: discussões sobre problemas sociais no Cluster de Humanas vs. termos neutros em Matemática).

## 5. Sumarização de Resultados
Os resultados agora são exportados em tabelas CSV separadas (`top_bigrams.csv`), facilitando a inclusão de dados exatos no texto do seu artigo científico.
