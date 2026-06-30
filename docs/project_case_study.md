# Project Case Study

## Business Problem

Modern organizations need to detect suspicious network activity quickly, but high-quality labeled attack data is often incomplete or unavailable. This project investigates unsupervised anomaly detection as a practical first layer for intrusion detection, using the NSL-KDD benchmark dataset.

## Solution

I built a Python machine learning workflow that loads raw NSL-KDD connection records, transforms attack labels into a binary evaluation target, preprocesses 41 network features, and compares three anomaly detection algorithms:

- Isolation Forest
- Local Outlier Factor
- One-Class SVM

The result is a reproducible experiment that shows the tradeoffs between precision, recall, F1-score, and runtime for each model.

## My Role

I acted as the data engineer and machine learning practitioner for the full project:

- Prepared the dataset and column schema.
- Built the preprocessing workflow.
- Implemented and compared multiple unsupervised models.
- Interpreted model performance.
- Documented the experiment for reproducibility and portfolio presentation.

## Technical Decisions

- Used unsupervised learning because the objective is anomaly detection without depending on labels during training.
- Converted multi-class attack labels into a binary normal/anomaly target for evaluation.
- Standardized features to reduce scale bias, especially for distance-based models.
- Sampled One-Class SVM to 20,000 rows because RBF SVM training is expensive on large tabular datasets.
- Used `contamination = 0.1` as a realistic baseline where the real anomaly rate is unknown.

## Challenges

- `contamination` strongly affects recall and false positives.
- Categorical fields were label-encoded, which is simple but introduces artificial ordering.
- LOF and One-Class SVM are sensitive to high-dimensional distance calculations.
- The notebook originally included a `wget` command that fails on Windows, so the improved version uses `urllib.request`.

## Results

At `contamination = 0.1`, Isolation Forest produced the best F1-score among the three models:

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Isolation Forest | 0.5669 | 0.6616 | 0.1422 | 0.2340 |
| Local Outlier Factor | 0.4813 | 0.2338 | 0.0502 | 0.0827 |
| One-Class SVM | 0.5545 | 0.6012 | 0.1291 | 0.2126 |

The experiment demonstrates that Isolation Forest is the strongest baseline in this setup, while also showing that recall must be improved before a production security use case.

## Skills Demonstrated

- Python data analysis
- Machine learning experimentation
- Cybersecurity dataset understanding
- Unsupervised anomaly detection
- Model evaluation and interpretation
- Reproducible research workflow
- Technical documentation

