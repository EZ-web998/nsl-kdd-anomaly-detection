# Improvement Roadmap

## Priority 1: Modeling Correctness

| Improvement | Rationale | Impact |
|---|---|---|
| Train on normal-only traffic and evaluate on attacks separately | Better matches novelty detection in real intrusion detection systems. | High |
| Add `KDDTest+.txt` evaluation | Measures generalization beyond the training file. | High |
| Replace `LabelEncoder` with `OneHotEncoder` and `ColumnTransformer` | Avoids artificial ordering in categorical fields. | High |
| Tune `contamination`, `nu`, `n_neighbors`, and `n_estimators` | Current parameters are reasonable baselines, not optimized settings. | High |

## Priority 2: Engineering Quality

| Improvement | Rationale | Impact |
|---|---|---|
| Add a saved preprocessing pipeline with `Pipeline` and `joblib` | Makes inference reproducible and less error-prone. | Medium |
| Add richer tests for preprocessing and metric generation | Prevents regressions when refactoring the notebook into modules. | Medium |
| Add a `Makefile` or task runner | Simplifies setup, tests, and experiment execution. | Medium |
| Export experiment metrics to versioned CSV/JSON | Makes model comparisons auditable. | Medium |

## Priority 3: Portfolio and Productization

| Improvement | Rationale | Impact |
|---|---|---|
| Add a Streamlit dashboard | Gives recruiters a visual demo of model behavior and tradeoffs. | Medium |
| Add confusion matrix heatmaps | Makes false positives and false negatives easier to understand. | Medium |
| Add PCA/UMAP visualization | Helps explain anomaly separation visually. | Medium |
| Add Docker support | Improves reproducibility for reviewers. | Low |

## Technical Debt

- The original notebook mixes explanation, data loading, modeling, and plotting in one file.
- The categorical encoding strategy is too simplistic for distance-based algorithms.
- One-Class SVM evaluation is only indicative because it uses a 20k sample.
- Results are currently from a single random seed and one contamination value.

## Security Considerations

- The current project downloads data from a public URL at runtime. For production, pin dataset checksums.
- Do not commit raw large datasets unless the license and repository size are acceptable.
- Any future API should validate input schema and limit request size.

## Performance Opportunities

- Use dimensionality reduction before LOF and One-Class SVM.
- Cache preprocessed feature matrices for repeated experiments.
- Evaluate Isolation Forest as the default model for larger datasets.
- Consider approximate nearest-neighbor methods if LOF-style logic is required at scale.

