\# Netflix Movies and TV Shows Clustering



\## 1. Project Introduction



This project analyzes Netflix Movies and TV Shows using data analysis, exploratory data analysis (EDA), text preprocessing, feature engineering, dimensionality reduction, and unsupervised machine learning.



The main objective is to discover patterns and similarities between Netflix titles and group them into meaningful clusters.



\## 2. Dataset



The dataset contains 7,787 Netflix titles and includes information such as:



\- Show ID

\- Content type

\- Title

\- Director

\- Cast

\- Country

\- Date added

\- Release year

\- Rating

\- Duration

\- Genres

\- Description



\## 3. Data Preparation



The project includes:



\- Missing value treatment

\- Duplicate and data quality checks

\- Date and duration processing

\- Text cleaning and normalization

\- Stopword removal while preserving important negations

\- Stemming and lemmatization



\## 4. Exploratory Data Analysis



The analysis explores:



\- Movies versus TV Shows

\- Content distribution by release year

\- Ratings and countries

\- Popular genres

\- Movie duration and TV seasons

\- Netflix content addition trends

\- Directors and descriptions

\- Relationships and distribution patterns across content attributes



More than 15 visualizations were developed to understand the dataset.



\## 5. Feature Engineering



The project uses:



\- TF-IDF vectorization with unigrams and bigrams

\- Truncated Singular Value Decomposition (SVD)

\- Country encoding

\- Genre encoding

\- Rating encoding

\- Numerical feature transformation

\- Standardization



The final clustering matrix contains 371 features.



Movie duration and TV show seasons were excluded from the final clustering features to reduce the risk of directly separating content based on content-type-related information.



\## 6. Clustering Algorithms



The following algorithms were evaluated:



\- KMeans

\- Agglomerative Clustering

\- DBSCAN

\- MiniBatchKMeans



MiniBatchKMeans was selected for full-dataset clustering because it efficiently handled all 7,787 records.



\## 7. Final Clustering Results



The final model generated two clusters across 7,787 Netflix titles.



\### Cluster 0 — More Recent Content



\- Total titles: 4,795

\- Movies: 2,935

\- TV Shows: 1,860

\- Average release year: 2018.02

\- Average content age: 2.98 years



\### Cluster 1 — Older Content



\- Total titles: 2,992

\- Movies: 2,442

\- TV Shows: 550

\- Average release year: 2007.38

\- Average content age: 13.62 years



These clusters show differences in release periods and content-type composition. They should be interpreted as exploratory groups rather than predefined Netflix content categories.



\## 8. Model Evaluation



Evaluation was performed on a 1,000-record sample.



\- Silhouette Score: 0.1202

\- Davies-Bouldin Score: 2.5704

\- Calinski-Harabasz Score: 136.2037



The evaluation indicates relatively weak cluster separation. The results are sample-based and are not an independent test-set evaluation.



The clusters are useful for exploratory analysis, but should not be interpreted as perfectly separated content categories.



\## 9. Technologies Used



\- Python

\- Pandas

\- NumPy

\- Matplotlib

\- Seaborn

\- Scikit-learn

\- NLTK

\- SciPy

\- Jupyter Notebook



\## 10. Project Outcome



The project demonstrates an end-to-end unsupervised machine learning workflow, from raw data preparation to clustering, evaluation, interpretation, and model saving.



The trained MiniBatchKMeans model is saved for reuse. However, the model expects a correctly prepared 371-feature input matrix. The saved model alone does not include the complete preprocessing and feature transformation pipeline.



\## 11. Limitations



\- Clustering is exploratory and does not represent official Netflix categories.

\- Cluster separation is relatively weak according to the evaluation metrics.

\- Evaluation metrics were calculated on a sample rather than an independent test dataset.

\- The saved clustering model requires the same feature preparation and ordering used during training.

\- Results depend on the available dataset and selected features.

