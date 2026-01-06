import pandas as pd
import numpy as np


def main() -> None:
    """
    Generate a production-like dataset with a small drift from the reference data.
    """
    np.random.seed(7)
    reference = pd.read_csv("data/bank_churn.csv")

    production = reference.copy()
    production["Age"] = production["Age"] + np.random.randint(2, 8, size=len(production))
    production["Balance"] = production["Balance"] * np.random.uniform(1.05, 1.25, size=len(production))
    production["EstimatedSalary"] = production["EstimatedSalary"] * np.random.uniform(0.9, 1.1, size=len(production))
    production["NumOfProducts"] = np.clip(production["NumOfProducts"] + np.random.randint(0, 2, size=len(production)), 1, 4)

    production.to_csv("data/production_data.csv", index=False)
    print("production_data.csv generated")


if __name__ == "__main__":
    main()
