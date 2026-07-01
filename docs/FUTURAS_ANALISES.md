# Sugestões para Análises Futuras e Aprofundamento

Para levar este projeto a um nível de publicação em periódicos ou congressos de alto impacto, aqui estão as trilhas de investigação que ainda podem ser exploradas:

## 1. Modelagem de Tópicos (LDA - Latent Dirichlet Allocation)
Diferente do K-Means (onde uma questão pertence a um único cluster), o LDA assume que uma questão pode ser uma mistura de vários tópicos.
- **O que fazer:** Aplicar LDA para descobrir os "temas latentes" que cruzam diferentes disciplinas.
- **Insight esperado:** Identificar temas transversais como "Sustentabilidade", "Ética" ou "Tecnologia" que aparecem tanto em Administração quanto em Ciências da Natureza.

## 2. Word Embeddings (Word2Vec / GloVe)
Em vez de TF-IDF (que olha apenas a frequência), usar redes neurais para entender o contexto semântico das palavras.
- **O que fazer:** Treinar um modelo Word2Vec nas questões para encontrar palavras que "andam juntas" no contexto do IFTM.
- **Insight esperado:** Descobrir sinônimos técnicos e relações contextuais que o TF-IDF não captura (ex: entender que "faturamento" e "receita" estão no mesmo contexto semântico).

## 3. Classificação Supervisionada (Benchmarking)
Agora que você tem clusters, pode usar a coluna `area` como rótulo real para treinar modelos preditivos.
- **O que fazer:** Testar algoritmos como Random Forest, SVM ou Naive Bayes para tentar prever a área de uma questão nova.
- **Insight esperado:** Criar um "classificador automático de questões" para a plataforma Pluri, facilitando a vida do professor no momento do cadastro.

## 4. Análise de Similaridade de Questões (Deteção de Redundância)
Calcular a similaridade de cosseno entre todos os pares de questões do banco.
- **O que fazer:** Identificar questões que são muito parecidas entre si (quase duplicadas).
- **Insight esperado:** Ajudar na curadoria do banco de dados, sugerindo a fusão de questões redundantes ou identificando plágio interno.

## 5. Análise de Redes de Professores (Grafo de Colaboração)
Usar a coluna `criador` para criar um grafo de relações.
- **O que fazer:** Mapear quais professores criam questões sobre temas parecidos (mesmo que em disciplinas diferentes).
- **Insight esperado:** Fomentar a colaboração interdisciplinar no IFTM, conectando professores que trabalham com temas correlatos.

## 6. Métricas de Complexidade Linguística (Readability)
Aplicar o Índice de Legibilidade de Flesch ou a métrica Guning-Fog adaptada para o Português.
- **O que fazer:** Medir o nível de escolaridade necessário para entender cada enunciado.
- **Insight esperado:** Verificar se o nível das questões está adequado ao público-alvo (Ensino Médio, Técnico ou Superior).
