\# Methodology and Limitations



\## 1. Data Cleaning



\- Loaded the original Netflix dataset.

\- Handled missing values in important columns.

\- Standardized text fields.

\- Converted `date\_added` into datetime format.

\- Extracted numeric duration values and units.

\- Checked missing values and duplicate records.



\## 2. Exploratory Data Analysis



\- Examined Movies and TV Shows distribution.

\- Analyzed ratings, countries, genres, and release years.

\- Studied movie duration and TV seasons.

\- Investigated content addition trends.

\- Created more than 15 visualizations to understand dataset patterns.



\## 3. Text Preprocessing



\- Converted descriptions to lowercase.

\- Removed punctuation and unnecessary whitespace.

\- Tokenized descriptions.

\- Removed stopwords while preserving important negations.

\- Applied stemming and lemmatization.

\- Generated cleaned descriptions for feature extraction.



\## 4. Feature Engineering



\- Applied TF-IDF with unigrams and bigrams.

\- Reduced text dimensions using TruncatedSVD.

\- Encoded country, genre, and rating features.

\- Transformed selected numerical features using logarithmic transformations where appropriate.

\- Standardized numerical features.

\- Combined numerical, categorical, and text features.

\- Applied feature weighting to balance feature groups.



The initial numerical feature group contained four features. Movie duration and TV show seasons were excluded from the final clustering matrix to reduce content-type leakage.



The final alternative feature matrix contained:



\- 2 numerical features: content age and description length

\- 69 categorical features

\- 300 text-derived features

\- 371 total features



\## 5. Clustering



KMeans, Agglomerative Clustering, and DBSCAN were compared using a 500-record evaluation sample.



MiniBatchKMeans was subsequently selected for full-dataset clustering because it efficiently handled all 7,787 Netflix records.



The final model generated two clusters.



\## 6. Evaluation



The final MiniBatchKMeans model was evaluated using a 1,000-record sample.



\- Silhouette Score: 0.1202

\- Davies-Bouldin Score: 2.5704

\- Calinski-Harabasz Score: 136.2037



The model's stability was also examined using different random seeds in earlier KMeans experiments. This stability analysis was conducted separately from the final MiniBatchKMeans model.



\## 7. Limitations



1\. The clustering model is unsupervised. There are no verified ground-truth cluster labels.



2\. The Silhouette Score indicates relatively weak separation between the final clusters.



3\. Evaluation metrics were calculated on a sample of 1,000 records, not the entire dataset.



4\. The original dataset represents a particular snapshot of Netflix content and may not reflect its current catalog.



5\. Selecting the first matching country for multi-country titles simplifies their actual geographic representation.



6\. Genre assignments are multi-label, so genre counts are not mutually exclusive.



7\. Description text and available metadata may not capture every aspect of content similarity.



8\. Cluster labels 0 and 1 are arbitrary identifiers and do not represent quality rankings or audience preferences.



9\. Movie duration and TV show seasons can strongly encode content type. These two features were excluded from the final alternative feature matrix.



10\. The saved clustering model alone is not a complete prediction pipeline. Reproducing predictions for new records requires the fitted preprocessing components and the exact feature construction procedure.



\## 8. Future Improvements



\- Build a reusable end-to-end preprocessing pipeline.

\- Experiment with alternative text representations.

\- Test additional clustering algorithms and parameters.

\- Evaluate cluster quality on larger samples.

\- Explore recommendation and content discovery applications.

\- Monitor performance when new Netflix data becomes available.

