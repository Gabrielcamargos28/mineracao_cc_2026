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
from sklearn.decomposition import PCA
from wordcloud import WordCloud
import os

# Download NLTK resources
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)

# 1. Load Data
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'result_questions_pluri.xlsx')
figures_dir = os.path.join(script_dir, 'figures')
os.makedirs(figures_dir, exist_ok=True)
df = pd.read_excel(file_path)

# 2. Preprocessing
def clean_text(text):
    if not isinstance(text, str):
        return ""
    # Remove HTML tags
    text = BeautifulSoup(text, "html.parser").get_text()
    # Remove non-alphabetic characters
    text = re.sub(r'[^a-zA-ZáàâãéèêíïóôõöúçñÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇÑ\s]', ' ', text)
    # Lowercase
    text = text.lower()
    # Remove extra spaces
    text = " ".join(text.split())
    return text

df['cleaned_text'] = df['texto_questao'].apply(clean_text)

# Stopwords in Portuguese
pt_stopwords = stopwords.words('portuguese')

# 3. Vectorization
vectorizer = TfidfVectorizer(stop_words=pt_stopwords, max_features=1000)
X = vectorizer.fit_transform(df['cleaned_text'])

# 4. Clustering (K-Means)
# Finding optimal k using Elbow Method
wcss = []
k_range = range(2, 11)
for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(10, 6))
plt.plot(k_range, wcss, 'bx-')
plt.xlabel('Number of clusters (k)')
plt.ylabel('WCSS')
plt.title('Elbow Method for Optimal k')
plt.savefig(os.path.join(figures_dir, 'elbow_method.png'))
plt.close()

# Let's pick k=5 based on initial guess or elbow
k = 5
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X)

# 5. Visualization - PCA
pca = PCA(n_components=2)
coords = pca.fit_transform(X.toarray())
df['pca1'] = coords[:, 0]
df['pca2'] = coords[:, 1]

plt.figure(figsize=(12, 8))
sns.scatterplot(x='pca1', y='pca2', hue='cluster', data=df, palette='viridis', alpha=0.7)
plt.title(f'Clusters Visualization (k={k})')
plt.savefig(os.path.join(figures_dir, 'clusters_pca.png'))
plt.close()

# 6. Word Clouds for Clusters
output_dir = os.path.join(script_dir, 'clusters_wordclouds')
os.makedirs(output_dir, exist_ok=True)

terms = vectorizer.get_feature_names_out()
for i in range(k):
    cluster_text = " ".join(df[df['cluster'] == i]['cleaned_text'])
    wordcloud = WordCloud(width=800, height=400, background_color='white', stopwords=pt_stopwords).generate(cluster_text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title(f'Cluster {i} Word Cloud')
    plt.savefig(f'{output_dir}/cluster_{i}_wordcloud.png')
    plt.close()

# 7. Cluster Analysis (Top words per cluster)
order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]
cluster_info = []
for i in range(k):
    top_words = [terms[ind] for ind in order_centroids[i, :10]]
    cluster_info.append({"cluster": i, "top_words": top_words, "count": len(df[df['cluster'] == i])})

cluster_summary = pd.DataFrame(cluster_info)
output_summary_dir = os.path.join(script_dir, 'advanced_results')
os.makedirs(output_summary_dir, exist_ok=True)
cluster_summary.to_csv(os.path.join(output_summary_dir, 'cluster_summary.csv'), index=False)

print("Analysis complete. Files saved: figures/elbow_method.png, figures/clusters_pca.png, clusters_wordclouds/, advanced_results/cluster_summary.csv")
