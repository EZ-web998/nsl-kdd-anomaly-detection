# NSL-KDD Network Anomaly Detection

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Unsupervised-green)
![Dataset](https://img.shields.io/badge/Dataset-NSL--KDD-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

Unsupervised machine learning project for detecting anomalous network connections in the NSL-KDD intrusion detection dataset. The project compares Isolation Forest, Local Outlier Factor, and One-Class SVM to classify traffic as normal or suspicious without training directly on attack labels.

## Project Overview

This repository transforms an academic notebook into a reproducible cybersecurity analytics project. It loads the NSL-KDD dataset, preprocesses 41 network features, converts attack names into a binary anomaly target for evaluation, trains three unsupervised detectors, and compares their performance using precision, recall, F1-score, accuracy, and visual analysis.

## Problem Statement

Security teams need ways to identify abnormal network behavior when labeled attack data is incomplete, expensive, or unavailable. This project explores whether unsupervised anomaly detection can separate normal traffic from attacks using statistical patterns in connection-level features.

## Features

- Automated NSL-KDD dataset download using Python standard library tools.
- Full preprocessing pipeline for categorical encoding and feature scaling.
- Binary normal/anomaly evaluation layer.
- Comparison of Isolation Forest, Local Outlier Factor, and One-Class SVM.
- Reproducible experiment script and preserved notebooks.
- Extracted charts for portfolio and GitHub presentation.
- Architecture, case study, and improvement roadmap documentation.

## Architecture Overview

```mermaid
flowchart LR
    A["NSL-KDD raw text file"] --> B["Column mapping"]
    B --> C["Exploratory data analysis"]
    C --> D["Binary target creation"]
    D --> E["Categorical encoding"]
    E --> F["Standard scaling"]
    F --> G1["Isolation Forest"]
    F --> G2["Local Outlier Factor"]
    F --> G3["One-Class SVM"]
    G1 --> H["Metrics and confusion matrix"]
    G2 --> H
    G3 --> H
    H --> I["Model comparison charts"]
```

## Technology Stack

- Python
- Pandas and NumPy for data handling
- scikit-learn for preprocessing, anomaly detection, and metrics
- Matplotlib for visualizations
- Jupyter Notebook for experimentation
- Pytest for lightweight validation

## Installation Guide

```bash
git clone https://github.com/EZ-web998/nsl-kdd-anomaly-detection.git
cd nsl-kdd-anomaly-detection
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS/Linux, activate the environment with:

```bash
source .venv/bin/activate
```

## Configuration

The main experiment can be configured with command-line arguments:

```bash
python scripts/run_experiment.py --contamination 0.1 --svm-sample-size 20000
```

Key parameters:

- `--contamination`: expected anomaly rate. The notebook uses `0.1` as a realistic unknown-rate baseline.
- `--svm-sample-size`: number of rows sampled for One-Class SVM to control runtime.
- `--data-path`: local path for `KDDTrain+.txt`.
- `--output-dir`: folder where CSV results and charts are generated.

## Usage

Run the notebook for a step-by-step educational walkthrough:

```bash
jupyter notebook notebooks/nsl_kdd_anomaly_detection_main.ipynb
```

Run the reproducible script:

```bash
python scripts/run_experiment.py
```

Run tests:

```bash
pytest
```

## Screenshots

| F1-score comparison | Accuracy comparison |
|---|---|
| ![F1-score comparison](assets/screenshots/f1_score_comparison.png) | ![Accuracy comparison](assets/screenshots/accuracy_comparison.png) |

| Attack distribution | Traffic distribution |
|---|---|
| ![Top attack types](assets/screenshots/top_attack_types.png) | ![Traffic distribution](assets/screenshots/traffic_distribution.png) |

## Results Snapshot

Using `contamination = 0.1`, Isolation Forest achieved the strongest F1-score among the tested models.

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Isolation Forest | 0.5669 | 0.6616 | 0.1422 | 0.2340 |
| Local Outlier Factor | 0.4813 | 0.2338 | 0.0502 | 0.0827 |
| One-Class SVM | 0.5545 | 0.6012 | 0.1291 | 0.2126 |

## Challenges Encountered

- Choosing a realistic `contamination` value without relying on labels.
- Handling categorical network fields in algorithms that expect numeric input.
- Managing One-Class SVM runtime on more than 125,000 rows.
- Comparing unsupervised predictions against labeled ground truth without leaking labels into training.

## Lessons Learned

- Isolation Forest is a strong baseline for tabular anomaly detection because it scales better than distance-heavy methods.
- Label encoding is simple, but one-hot encoding or target-independent embeddings would be more appropriate for categorical protocol fields.
- Recall is critical in intrusion detection, because missed attacks are more costly than many ordinary classification errors.
- Reproducible scripts make notebook experiments easier to validate and maintain.

## Future Improvements

- Train novelty-detection models only on normal traffic and test on a separate holdout set.
- Add `KDDTest+.txt` evaluation for better generalization analysis.
- Replace label encoding with one-hot encoding via `ColumnTransformer`.
- Add hyperparameter search for `contamination`, `n_neighbors`, `nu`, and `n_estimators`.
- Add PCA or UMAP visualizations for anomaly clusters.
- Package the pipeline as a reusable command-line tool or simple API.

## Author

Nasr-Eddine EZ-ZAOUI  
Software Engineering Student, ENSMR  
GitHub: [EZ-web998](https://github.com/EZ-web998)

