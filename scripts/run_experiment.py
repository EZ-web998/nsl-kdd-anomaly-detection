"""Run unsupervised anomaly detection experiments on the NSL-KDD dataset."""

from __future__ import annotations

import argparse
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.svm import OneClassSVM


DATA_URL = "https://raw.githubusercontent.com/jmnwong/NSL-KDD-Dataset/master/KDDTrain%2B.txt"

NSL_KDD_COLUMNS = [
    "duration",
    "protocol_type",
    "service",
    "flag",
    "src_bytes",
    "dst_bytes",
    "land",
    "wrong_fragment",
    "urgent",
    "hot",
    "num_failed_logins",
    "logged_in",
    "num_compromised",
    "root_shell",
    "su_attempted",
    "num_root",
    "num_file_creations",
    "num_shells",
    "num_access_files",
    "num_outbound_cmds",
    "is_host_login",
    "is_guest_login",
    "count",
    "srv_count",
    "serror_rate",
    "srv_serror_rate",
    "rerror_rate",
    "srv_rerror_rate",
    "same_srv_rate",
    "diff_srv_rate",
    "srv_diff_host_rate",
    "dst_host_count",
    "dst_host_srv_count",
    "dst_host_same_srv_rate",
    "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate",
    "dst_host_srv_serror_rate",
    "dst_host_rerror_rate",
    "dst_host_srv_rerror_rate",
    "label",
    "difficulty",
]


def download_dataset(path: Path) -> None:
    """Download the NSL-KDD training file if it is not already available."""
    if path.exists():
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(DATA_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        path.write_bytes(response.read())


def load_dataset(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, names=NSL_KDD_COLUMNS)


def prepare_features(df: pd.DataFrame) -> tuple[np.ndarray, pd.Series]:
    """Create binary labels, encode categorical fields, and standardize features."""
    target = df["label"].apply(lambda value: 0 if value == "normal" else 1)
    features = df.drop(columns=["label", "difficulty"]).copy()

    for column in ["protocol_type", "service", "flag"]:
        features[column] = LabelEncoder().fit_transform(features[column])

    scaled_features = StandardScaler().fit_transform(features)
    return scaled_features, target


def metric_row(model_name: str, y_true: pd.Series, y_pred: np.ndarray) -> dict[str, float | str]:
    return {
        "Model": model_name,
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred, zero_division=0),
        "F1-score": f1_score(y_true, y_pred, zero_division=0),
    }


def run_models(
    features: np.ndarray,
    target: pd.Series,
    contamination: float,
    svm_sample_size: int,
) -> pd.DataFrame:
    isolation_forest = IsolationForest(
        n_estimators=100,
        contamination=contamination,
        random_state=42,
    )
    iso_pred = np.where(isolation_forest.fit_predict(features) == 1, 0, 1)

    lof = LocalOutlierFactor(n_neighbors=20, contamination=contamination)
    lof_pred = np.where(lof.fit_predict(features) == 1, 0, 1)

    if features.shape[0] > svm_sample_size:
        rng = np.random.default_rng(42)
        sample_indices = rng.choice(features.shape[0], svm_sample_size, replace=False)
        svm_features = features[sample_indices]
        svm_target = target.iloc[sample_indices]
    else:
        svm_features = features
        svm_target = target

    one_class_svm = OneClassSVM(kernel="rbf", gamma="scale", nu=contamination)
    svm_pred = np.where(one_class_svm.fit_predict(svm_features) == 1, 0, 1)

    return pd.DataFrame(
        [
            metric_row("Isolation Forest", target, iso_pred),
            metric_row("Local Outlier Factor", target, lof_pred),
            metric_row("One-Class SVM", svm_target, svm_pred),
        ]
    )


def save_charts(results: pd.DataFrame, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    for metric in ["F1-score", "Accuracy"]:
        plt.figure(figsize=(8, 5))
        plt.bar(results["Model"], results[metric])
        plt.title(f"Model comparison by {metric}")
        plt.xlabel("Model")
        plt.ylabel(metric)
        plt.xticks(rotation=20)
        plt.grid(axis="y")
        plt.tight_layout()
        plt.savefig(output_dir / f"{metric.lower().replace('-', '_')}_comparison.png")
        plt.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-path", type=Path, default=Path("data/KDDTrain+.txt"))
    parser.add_argument("--contamination", type=float, default=0.1)
    parser.add_argument("--svm-sample-size", type=int, default=20_000)
    parser.add_argument("--output-dir", type=Path, default=Path("reports"))
    args = parser.parse_args()

    download_dataset(args.data_path)
    dataset = load_dataset(args.data_path)
    features, target = prepare_features(dataset)
    results = run_models(features, target, args.contamination, args.svm_sample_size)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.output_dir / "model_results.csv", index=False)
    save_charts(results, args.output_dir)

    print(results.round(4).to_string(index=False))


if __name__ == "__main__":
    main()

