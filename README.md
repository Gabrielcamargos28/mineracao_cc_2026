# Mineração de Dados em Questões Acadêmicas (Plataforma Pluri - IFTM)

Este repositório contém o projeto de mineração de dados e processamento de linguagem natural (PLN) aplicado ao banco de questões cadastradas por professores do IFTM na plataforma **Pluri**. 

O objetivo do projeto é analisar semanticamente os enunciados das questões, identificar agrupamentos temáticos naturais (clusters) sem supervisão humana, e analisar a complexidade e distribuição das disciplinas.

---

## 📝 Artigo e Notebook (Acesso Rápido)

Para facilitar a correção e avaliação, você pode acessar diretamente os arquivos principais nos links abaixo:

* 📄 **[Artigo Científico em PDF](./artigo/Artigo_CC_Mineracao.pdf)**: Relatório completo estruturado no formato ACM/IEEE.
* 📓 **[Notebook do Projeto (Jupyter)](./projeto_final.ipynb)**: Todo o pipeline executado passo a passo com visualizações interativas.
* 🐍 **Scripts de Execução**: [Análise Base](./run_analysis.py) | [Análise Avançada](./run_analysis_advanced.py)

---

## 📂 Estrutura do Repositório

O projeto foi estruturado de forma limpa e organizada para facilidade de leitura e reprodução dos experimentos:

```text
├── advanced_results/          # Resultados da análise avançada (bigramas, sentimento e resumo)
│   ├── cluster_summary.csv        # Resumo dos clusters com palavras-chave principais e contagem
│   ├── sentiment_per_cluster.csv  # Análise de sentimento (polaridade média) por cluster
│   └── top_bigrams.csv            # Principais bigramas identificados em cada cluster
├── artigo/                    # Artigo científico escrito em formato LaTeX
│   ├── artigo.tex                 # Código-fonte LaTeX estruturado no padrão ACM/IEEE
│   ├── references.bib             # Referências bibliográficas no formato BibTeX
│   └── Artigo_CC_Mineracao.pdf    # Artigo final compilado e formatado em PDF
├── clusters_wordclouds/       # Nuvens de palavras para cada um dos 5 clusters gerados
│   ├── cluster_0_wordcloud.png
│   ├── cluster_1_wordcloud.png
│   └── ...
├── docs/                      # Documentação auxiliar e especificações do projeto
│   ├── especificacao1.txt             # Diretrizes originais do trabalho
│   ├── template_artigo.txt            # Template LaTeX utilizado como base
│   ├── LOG_AVANCOS.md                 # Registro de marcos alcançados
│   ├── EXPLICACAO_ANALISE_BASE.md     # Detalhes da abordagem inicial (unigramas)
│   ├── EXPLICACAO_ANALISE_AVANCADA.md # Detalhes da abordagem avançada (bigramas/sentimento)
│   └── relatorio_draft.md             # Rascunho inicial em markdown do relatório
├── figures/                   # Gráficos e visualizações gerados pelos scripts
│   ├── elbow_method.png               # Método do cotovelo para definição do K ótimo
│   ├── clusters_pca.png               # Projeção bidimensional (PCA) dos clusters
│   ├── heatmap_cluster_area.png       # Matriz de consistência (Áreas originais vs Clusters da IA)
│   └── text_length_by_area.png        # Distribuição de tamanho das questões por área
├── .gitignore                 # Arquivo de exclusão para o Git (ignora temporários do LaTeX e caches)
├── result_questions_pluri.xlsx# Dataset de entrada contendo as questões extraídas da plataforma Pluri
├── projeto_final.ipynb        # Jupyter Notebook interativo contendo todo o fluxo do projeto
├── run_analysis.py            # Script Python para execução da análise base
└── run_analysis_advanced.py   # Script Python para execução da análise avançada
```

---

## 🛠️ Tecnologias e Dependências

O pipeline foi construído utilizando **Python** e as seguintes bibliotecas principais:

- **Manipulação de Dados:** `pandas`, `numpy`, `openpyxl`
- **Visualização Gráfica:** `matplotlib`, `seaborn`
- **Processamento de Texto (PLN):** `nltk`, `beautifulsoup4`, `wordcloud`, `textblob`
- **Machine Learning:** `scikit-learn` (K-Means, TF-IDF, PCA)

### Instalação das dependências:
```bash
pip install pandas numpy openpyxl matplotlib seaborn nltk beautifulsoup4 wordcloud textblob scikit-learn
```

---

## 🚀 Como Executar as Análises

1. **Análise Base (Unigramas e Visualização Clássica):**
   Gera o método do cotovelo para determinar o número ideal de clusters, projeta os dados em 2D usando PCA e plota as nuvens de palavras correspondentes a cada grupo:
   ```bash
   python run_analysis.py
   ```

2. **Análise Avançada (Bigramas, Sentimento e Relação de Áreas):**
   Adiciona análise de termos compostos (n-gramas de tamanho 2), estatísticas de extensão dos textos por disciplina, cálculo de sentimento/polaridade e mapeamento térmico para validar a precisão da IA frente às categorias informadas pelos professores:
   ```bash
   python run_analysis_advanced.py
   ```

3. **Notebook Interativo:**
   Caso prefira inspecionar o passo a passo com trechos de visualização imediata, abra e execute o arquivo `projeto_final.ipynb`.

---

## 📊 Principais Resultados Obtidos

- **Identificação de 5 Clusters:** O algoritmo separou com alta distinção os tópicos predominantes da plataforma Pluri:
  - **Cluster 0:** Administração e Gestão de Empresas.
  - **Cluster 1:** Conteúdos Gerais/Metodológicos acadêmicos.
  - **Cluster 2:** Exatas, Circuitos e Engenharia.
  - **Cluster 3:** Ciências Humanas, História e Atualidades do Brasil.
  - **Cluster 4:** Língua Inglesa (agrupamento linguístico imediato).
- **Extensão do Texto:** Verificou-se que as questões da área de Ciências Humanas possuem enunciados significativamente maiores, impondo uma maior carga cognitiva de leitura em comparação com disciplinas técnicas e de cálculo.
- **Validação Cruzada:** O cruzamento das áreas originais cadastradas com os clusters gerados por IA provou alta aderência e consistência, indicando o potencial da ferramenta para etiquetamento automatizado de novas questões.
