"""Compute Fleiss' kappa for expert panel ratings of process mining recommendations."""

import argparse
import pandas as pd
from statsmodels.stats.inter_rater import fleiss_kappa


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute Fleiss' kappa from a rating matrix CSV.")
    parser.add_argument("--input", required=True, help="Path to CSV with columns: Good,Mediocre,Bad")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    matrix = df[["Good", "Mediocre", "Bad"]].to_numpy()
    kappa = fleiss_kappa(matrix, method="fleiss")
    print(f"Items: {len(matrix)}, Fleiss' kappa: {kappa:.4f}")


if __name__ == "__main__":
    main()
