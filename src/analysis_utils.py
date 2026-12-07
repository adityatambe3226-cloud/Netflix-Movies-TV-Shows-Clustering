
import os
import pandas as pd


def load_csv(file_path):
    """
    Load a CSV file and return it as a pandas DataFrame.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            "File not found: {}".format(file_path)
        )

    return pd.read_csv(file_path)


def validate_cluster_results(data):
    """
    Check whether clustering results contain the required columns.
    """
    required_columns = [
        "show_id",
        "title",
        "type",
        "Cluster"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: {}".format(missing_columns)
        )

    if data.empty:
        raise ValueError("The clustering dataset is empty.")

    if data["Cluster"].isnull().any():
        raise ValueError("Cluster column contains missing values.")

    return True


def summarize_clusters(data):
    """
    Return the number of titles assigned to each cluster.
    """
    validate_cluster_results(data)

    summary = (
        data.groupby("Cluster")
        .agg(
            Total_Titles=("show_id", "count"),
            Movies=("type", lambda x: (x == "Movie").sum()),
            TV_Shows=("type", lambda x: (x.str.lower() == "tv show").sum())
        )
        .reset_index()
    )

    summary["Percentage"] = (
        summary["Total_Titles"] / len(data) * 100
    ).round(2)

    return summary
