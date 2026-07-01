# Explicação Técnica: Análise de Mineração de Dados (Base)

Este documento detalha a metodologia aplicada na primeira fase do projeto de mineração das questões da plataforma Pluri.

## 1. Objetivo
Identificar agrupamentos naturais (clusters) no banco de questões para entender como os temas estão distribuídos sem a necessidade de intervenção humana.

## 2. Processamento dos Dados (Pipeline)

### A. Limpeza de Texto (Text Cleaning)
As questões originais continham muitas "sujeiras" de formatação. O script realizou:
- **Remoção de HTML:** Uso da biblioteca `BeautifulSoup` para extrair apenas o texto visível, eliminando tags como `<p>`, `<div>` e `<img>`.
- **Normalização:** Conversão de todo o texto para minúsculas.
- **Limpeza de Caracteres:** Remoção de pontuação, números e símbolos, mantendo apenas letras e acentuação da língua portuguesa.

### B. Remoção de Stopwords
Palavras que não carregam sentido semântico (como "de", "a", "o", "que", "em") foram removidas. Isso foca o algoritmo nas palavras que realmente definem o assunto (ex: "administração", "elétrons").

### C. Vetorização TF-IDF
Transformamos o texto em números usando o **TF-IDF (Term Frequency-Inverse Document Frequency)**.
- **TF:** Dá importância para palavras que aparecem muito em uma questão.
- **IDF:** Diminui a importância de palavras que aparecem em *todas* as questões (palavras comuns demais).
- **Resultado:** Uma matriz numérica onde cada questão é um ponto no espaço.

## 3. O Algoritmo K-Means
Utilizamos o K-Means para agrupar as questões.
- **Método do Cotovelo (Elbow Method):** Executamos o algoritmo com vários valores de `k` (2 a 10). O gráfico gerado mostrou onde o ganho de precisão começa a estabilizar, justificando a escolha de **5 clusters**.

## 4. Visualização
- **PCA (Principal Component Analysis):** Como é impossível visualizar dados em 1000 dimensões, o PCA "achata" os dados para 2 dimensões para que possamos ver os grupos em um gráfico de dispersão.
- **WordClouds:** Nuvens de palavras que mostram visualmente os termos mais frequentes de cada grupo.
