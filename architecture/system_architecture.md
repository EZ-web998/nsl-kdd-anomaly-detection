# System Architecture

## Context

The project is a batch analytics pipeline for network intrusion detection research. It does not expose a production API or database. Instead, it reads a static dataset, applies preprocessing, trains unsupervised anomaly detectors, and produces evaluation artifacts.

## Components

| Component | Responsibility |
|---|---|
| Dataset loader | Downloads or reads `KDDTrain+.txt` and applies the 43 official NSL-KDD columns. |
| EDA notebook | Documents dataset shape, null values, label distribution, and attack frequency. |
| Preprocessing pipeline | Converts the attack labels into a binary target, encodes categorical fields, and scales numeric features. |
| Model runners | Executes Isolation Forest, LOF, and One-Class SVM. |
| Evaluation layer | Computes accuracy, precision, recall, F1-score, classification reports, and confusion matrices. |
| Visualization layer | Generates comparison charts and traffic distribution plots. |

## Data Flow

```mermaid
sequenceDiagram
    participant User
    participant Script as Experiment Script
    participant Data as NSL-KDD Dataset
    participant Prep as Preprocessing
    participant Models as ML Models
    participant Reports as Reports and Charts

    User->>Script: Run experiment
    Script->>Data: Download or load KDDTrain+.txt
    Data-->>Script: Raw connection records
    Script->>Prep: Map columns, encode categories, scale values
    Prep-->>Script: Feature matrix and evaluation target
    Script->>Models: Fit/predict anomaly detectors
    Models-->>Script: Normal/anomaly predictions
    Script->>Reports: Save metrics and charts
```

## Data Model

NSL-KDD is a file-based dataset with 43 columns:

- 41 network connection features.
- `label`, containing values such as `normal`, `neptune`, `smurf`, and other attack names.
- `difficulty`, excluded from modeling because it is metadata rather than a network feature.

The project creates:

- `target = 0` for normal traffic.
- `target = 1` for any attack label.

## Database Design

No database is required for the current scope. A future production version could store:

- Raw network events.
- Feature vectors.
- Model predictions.
- Analyst feedback.
- Model version metadata.

Suggested tables for a production extension:

```mermaid
erDiagram
    NETWORK_EVENT ||--o{ MODEL_PREDICTION : receives
    MODEL_VERSION ||--o{ MODEL_PREDICTION : generates
    NETWORK_EVENT {
        string event_id
        datetime observed_at
        string protocol_type
        string service
        string flag
        int src_bytes
        int dst_bytes
    }
    MODEL_VERSION {
        string model_id
        string algorithm
        string parameters
        datetime trained_at
    }
    MODEL_PREDICTION {
        string prediction_id
        string event_id
        string model_id
        int anomaly_flag
        float anomaly_score
    }
```

## API Structure

The current version is script-based. A future API could expose:

- `POST /predict`: submit one or more network connections for anomaly scoring.
- `GET /models`: list trained model versions.
- `GET /predictions/{id}`: inspect a prediction and score metadata.
- `POST /feedback`: capture analyst feedback for later supervised learning.

