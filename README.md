# Netflix Movies and TV Shows Clustering

An end-to-end data analytics and unsupervised machine learning project that explores Netflix Movies and TV Shows, identifies content patterns, and groups similar titles using clustering algorithms.

## Project Overview

This project analyzes **7,787 Netflix titles** using Python, Exploratory Data Analysis (EDA), Natural Language Processing (NLP), feature engineering, dimensionality reduction, and unsupervised machine learning.

The project applies multiple clustering algorithms and uses **MiniBatchKMeans** to perform final clustering on the full dataset.

## Project Objectives

- Understand Netflix content distribution and characteristics.
- Explore ratings, countries, genres, and release years.
- Analyze textual descriptions using NLP.
- Perform numerical and categorical feature engineering.
- Apply TF-IDF and dimensionality reduction.
- Compare different clustering algorithms.
- Identify patterns and interpret the resulting clusters.
- Evaluate and document clustering performance.

## Dataset

The dataset contains **7,787 records and 12 original columns**.

Important attributes include:

- Show ID
- Title
- Type (Movie or TV Show)
- Director
- Cast
- Country
- Date Added
- Release Year
- Rating
- Duration
- Listed In (Genres)
- Description

## Project Workflow

1. Data loading and cleaning
2. Exploratory Data Analysis (EDA)
3. Text preprocessing using NLTK
4. TF-IDF vectorization
5. TruncatedSVD dimensionality reduction
6. Numerical and categorical feature engineering
7. Feature scaling and feature matrix construction
8. Clustering algorithm comparison
9. Full-dataset MiniBatchKMeans clustering
10. Cluster profiling and evaluation
11. Model and result export
12. Unit testing and project packaging

## Algorithms Used

- KMeans
- Agglomerative Clustering
- DBSCAN
- MiniBatchKMeans

## Final Clustering Results

The final MiniBatchKMeans model identified two clusters across all 7,787 titles.

| Metric | Cluster 0 | Cluster 1 |
|---|---:|---:|
| Total Titles | 4,795 | 2,992 |
| Movies | 2,935 | 2,442 |
| TV Shows | 1,860 | 550 |
| Percentage | 61.58% | 38.42% |

### Cluster Interpretation

- **Cluster 0:** Contains a larger proportion of TV Shows and relatively recent content.
- **Cluster 1:** Contains a higher proportion of Movies and relatively older content.

These clusters represent patterns in the engineered feature space. They should not be interpreted as definitive Netflix content categories.

## Model Evaluation

Evaluation metrics were calculated using a sample of 1,000 records.

| Metric | Value |
|---|---:|
| Silhouette Score | 0.1202 |
| Davies-Bouldin Score | 2.5704 |
| Calinski-Harabasz Score | 136.2037 |

The evaluation indicates relatively weak separation between clusters. The results are exploratory and highlight the limitations of grouping diverse entertainment content using unsupervised learning.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- NLTK
- SciPy
- Joblib
- Jupyter Notebook

## Project Structure

```text
Netflix_Clustering_Project/
|
|-- data/
|   |-- raw/
|   |-- processed/
|
|-- notebooks/
|   |-- Netflix_Movies_TV_Shows_Clustering.ipynb
|
|-- outputs/
|   |-- figures/
|   |-- reports/
|   |-- clustering_results.csv
|
|-- models/
|   |-- final_minibatch_kmeans_model.pkl
|
|-- src/
|   |-- analysis_utils.py
|
|-- tests/
|   |-- test_analysis_utils.py
|
|-- docs/
|   |-- project_overview.md
|   |-- methodology_and_limitations.md
|
|-- README.md
|-- requirements.txt
|-- .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/adityatambe3226-cloud/Netflix-Movies-TV-Shows-Clustering
```

### 2. Navigate to the Project Directory

```bash
cd Netflix_Clustering_Project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook inside the `notebooks` folder.

## Running Unit Tests

The project includes unit tests for the reusable analysis utilities.

Run the following command from the project root:

```bash
python -m unittest discover -s tests -v
```

## Important Notes and Limitations

- The project uses a dataset containing 7,787 Netflix titles.
- The clustering evaluation metrics are sample-based.
- The clusters are exploratory groups, not official Netflix classifications.
- The saved MiniBatchKMeans model expects a correctly prepared 371-feature input matrix. The fitted preprocessing components are not bundled as a complete prediction pipeline.
- Reproducing predictions for new titles requires the same preprocessing and feature construction procedure.
- Dataset availability and redistribution depend on the original dataset's terms.

## Documentation

Additional project documentation is available in the `docs` folder:

- `project_overview.md`
- `methodology_and_limitations.md`

## Author

**Aditya Tambe**

## Project Status

Core data cleaning, exploratory analysis, NLP, feature engineering, clustering, model evaluation, and result export are completed.

Final documentation review, packaging verification, and GitHub publication are in progress.
