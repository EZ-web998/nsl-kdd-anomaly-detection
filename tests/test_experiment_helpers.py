import pandas as pd

from scripts.run_experiment import NSL_KDD_COLUMNS, prepare_features


def test_nsl_kdd_column_count():
    assert len(NSL_KDD_COLUMNS) == 43


def test_prepare_features_returns_scaled_matrix_and_binary_target():
    row = {column: 0 for column in NSL_KDD_COLUMNS}
    row.update({"protocol_type": "tcp", "service": "http", "flag": "SF", "label": "normal"})
    attack = row.copy()
    attack["label"] = "neptune"
    attack["service"] = "private"

    features, target = prepare_features(pd.DataFrame([row, attack]))

    assert features.shape == (2, 41)
    assert target.tolist() == [0, 1]

