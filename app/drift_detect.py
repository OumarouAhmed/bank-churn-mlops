import os
from typing import Dict, Any

import pandas as pd
from scipy.stats import ks_2samp


def _load_csv(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    return pd.read_csv(path)


def detect_drift(reference_file: str, production_file: str, threshold: float = 0.05) -> Dict[str, Dict[str, Any]]:
    """
    Detect data drift using the Kolmogorov-Smirnov test on numeric features.
    Returns a dict keyed by feature name with p_value/statistic and drift flag.
    """
    reference = _load_csv(reference_file)
    production = _load_csv(production_file)

    shared_columns = [col for col in reference.columns if col in production.columns]
    results: Dict[str, Dict[str, Any]] = {}

    for col in shared_columns:
        if col == "Exited":
            continue
        if not pd.api.types.is_numeric_dtype(reference[col]):
            continue

        ref_series = reference[col].dropna()
        prod_series = production[col].dropna()
        if ref_series.empty or prod_series.empty:
            continue

        statistic, p_value = ks_2samp(ref_series, prod_series)
        results[col] = {
            "p_value": float(p_value),
            "statistic": float(statistic),
            "drift_detected": bool(p_value < threshold),
            "type": "ks_2samp"
        }

    return results
