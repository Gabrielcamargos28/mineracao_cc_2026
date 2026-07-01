# Relatório do Projeto Final: Mineração de Dados em Questões Acadêmicas

**Resumo—** Este trabalho apresenta uma análise de mineração de dados aplicada a um conjunto de questões cadastradas na plataforma Pluri por professores do IFTM. Foram aplicadas técnicas de pré-processamento de texto, vetorização TF-IDF e o algoritmo de clusterização K-Means para identificar padrões e agrupamentos temáticos entre as questões. Os resultados demonstram a formação de clusters distintos que refletem as áreas de conhecimento predominantes na base de dados, como Administração, Engenharia, Ciências Sociais e Língua Inglesa.

## I. Introdução
A plataforma Pluri é uma ferramenta nova utilizada por professores do IFTM para o cadastro de questões. Devido à sua fase inicial, ainda não há dados de desempenho de alunos, tornando a análise do conteúdo das questões uma etapa fundamental para entender a distribuição e complexidade do banco de dados.

## II. Metodologia
O processo de mineração de dados seguiu as seguintes etapas:
1. **Coleta de Dados:** Extração de questões via query SQL do banco de dados da plataforma.
2. **Pré-processamento:** Limpeza de tags HTML, remoção de caracteres especiais, conversão para minúsculas e remoção de *stopwords* em português.
3. **Vetorização:** Utilização da técnica TF-IDF (*Term Frequency-Inverse Document Frequency*) para transformar o texto em vetores numéricos.
4. **Clusterização:** Aplicação do algoritmo K-Means, com a escolha do número ideal de clusters através do Método do Cotovelo.

## III. Resultados e Discussão
A análise resultou na identificação de 5 clusters principais:
- **Cluster 0 (Administração):** Focado em termos como "empresa", "objetivo" e "informação".
- **Cluster 1 (Geral/Metodologia):** Agrupa questões com termos acadêmicos genéricos.
- **Cluster 2 (Exatas/Engenharia):** Identificado por termos como "tensão", "potência" e "circuito".
- **Cluster 3 (Humanas/Atualidades):** Focado em "Brasil", "contexto" e questões sociais.
- **Cluster 4 (Língua Inglesa):** Agrupamento claro de questões em inglês.

A visualização via PCA confirmou a separação satisfatória dos grupos, embora existam sobreposições naturais entre áreas correlatas.

## IV. Conclusão
A aplicação de técnicas de *Text Mining* e clusterização permitiu uma visão estruturada do banco de questões do IFTM. Esta análise pode auxiliar os gestores da plataforma na identificação de lacunas de conteúdo e na organização automática de novos cadastros.

## Referências
[1] IEEE. "IEEE Editorial Style Manual," 2023.
[2] Pedregosa, F. et al. "Scikit-learn: Machine Learning in Python," JMLR, 2011.
