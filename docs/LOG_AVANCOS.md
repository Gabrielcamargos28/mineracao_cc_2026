# Log de Avanços - Projeto Final Mineração de Dados

## Etapa 1: Análise Base (Concluída)
**Arquivo:** `run_analysis.py` / `projeto_final.ipynb`
- **Coleta:** Consumo do arquivo `result_questions_pluri.xlsx`.
- **Limpeza:** Remoção de HTML, caracteres especiais e stopwords em português.
- **Técnica:** Vetorização TF-IDF (unigramas) e Clusterização K-Means (k=5).
- **Resultados:** 
    - Identificação de 5 clusters temáticos (Administração, Exatas, Humanas, Inglês, Geral).
    - Geração de Nuvens de Palavras e visualização PCA.
    - Elaboração do rascunho inicial do relatório IEEE.

## Etapa 2: Análise Aprofundada (Concluída)
**Arquivo:** `run_analysis_advanced.py`
- **Novas Técnicas Implementadas:**
    - **Bigrams:** Identificação de termos compostos (ex: "direitos fundamentais", "recursos humanos").
    - **Heatmap Cluster vs. Área:** Visualização da precisão da clusterização em relação às categorias originais.
    - **Análise de Tamanho:** Boxplots comparando a extensão das questões por área (encontrado que questões de Humanas tendem a ser mais longas).
    - **Polaridade:** Análise inicial de sentimento por cluster.
- **Arquivos Gerados:**
    - `heatmap_cluster_area.png`: Mostra a "assinatura" de cada área nos clusters.
    - `text_length_by_area.png`: Gráfico de boxplot de caracteres por área.
    - `advanced_results/top_bigrams.csv`: Lista das expressões mais importantes.

## Próximos Passos Sugeridos
1.  **Refinamento do Relatório:** Incorporar os novos gráficos no PDF final.
2.  **Dashboard Simples:** Criar um arquivo HTML com as visualizações para apresentação.
