import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from bs4 import BeautifulSoup
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from textblob import TextBlob
import os

# Download NLTK resources
nltk.download('stopwords', quiet=True)

# 1. Load Data
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'result_questions_pluri.xlsx')
figures_dir = os.path.join(script_dir, 'figures')
os.makedirs(figures_dir, exist_ok=True)
df = pd.read_excel(file_path)

# 2. Preprocessing
def clean_text(text):
    if not isinstance(text, str): return ""
    text = BeautifulSoup(text, "html.parser").get_text()
    text = re.sub(r'[^a-zA-ZáàâãéèêíïóôõöúçñÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇÑ\s]', ' ', text)
    text = text.lower()
    return " ".join(text.split())

df['cleaned_text'] = df['texto_questao'].apply(clean_text)
df['text_length'] = df['cleaned_text'].apply(len)
pt_stopwords = stopwords.words('portuguese')

# 3. Advanced Vectorization (Bigrams)
# Using unigrams and bigrams to catch expressions like "direito civil"
vectorizer = TfidfVectorizer(stop_words=pt_stopwords, max_features=1000, ngram_range=(1, 2))
X = vectorizer.fit_transform(df['cleaned_text'])

# 4. Clustering (K-Means)
k = 5
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X)

# 5. Advanced Analysis: Heatmap Cluster vs Area
plt.figure(figsize=(12, 8))
ct = pd.crosstab(df['area'], df['cluster'], normalize='index')
sns.heatmap(ct, annot=True, cmap='YlGnBu')
plt.title('Consistência: Áreas Originais vs Clusters da IA')
plt.savefig(os.path.join(figures_dir, 'heatmap_cluster_area.png'))
plt.close()

# 6. Bigram Analysis per Cluster
output_dir = os.path.join(script_dir, 'advanced_results')
os.makedirs(output_dir, exist_ok=True)

feature_names = vectorizer.get_feature_names_out()
bigrams_info = []
for i in range(k):
    # Get top 10 features (including bigrams)
    center = kmeans.cluster_centers_[i]
    top_indices = center.argsort()[-10:][::-1]
    top_features = [feature_names[idx] for idx in top_indices]
    bigrams_info.append({"cluster": i, "top_features": top_features})

pd.DataFrame(bigrams_info).to_csv(f'{output_dir}/top_bigrams.csv', index=False)

# 7. Descriptive Stats: Length by Discipline
plt.figure(figsize=(15, 10))
sns.boxplot(x='text_length', y='area', data=df)
plt.title('Distribuição do Tamanho das Questões por Área')
plt.xlabel('Número de Caracteres')
plt.savefig(os.path.join(figures_dir, 'text_length_by_area.png'))
plt.close()

# 8. Sentiment Analysis (Simplified)
def get_sentiment(text):
    # TextBlob works better in English, but gives a rough idea or can be used for polarity
    return TextBlob(text).sentiment.polarity

df['polarity'] = df['cleaned_text'].apply(get_sentiment)
sentiment_summary = df.groupby('cluster')['polarity'].mean().reset_index()
sentiment_summary.to_csv(f'{output_dir}/sentiment_per_cluster.csv', index=False)

print("Advanced Analysis complete. Files saved: figures/heatmap_cluster_area.png, figures/text_length_by_area.png, advanced_results/")
