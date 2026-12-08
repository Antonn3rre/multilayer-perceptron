import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = "data.csv"

# data.csv has no header. Column names follow the Wisconsin Diagnostic Breast Cancer (WDBC)
# convention: id, diagnosis (B/M), then 30 features (10 measurements x mean/se/worst).
COLUMNS = [
    "id",
    "diagnosis",
    "radius_mean",
    "texture_mean",
    "perimeter_mean",
    "area_mean",
    "smoothness_mean",
    "compactness_mean",
    "concavity_mean",
    "concave_points_mean",
    "symmetry_mean",
    "fractal_dimension_mean",
    "radius_se",
    "texture_se",
    "perimeter_se",
    "area_se",
    "smoothness_se",
    "compactness_se",
    "concavity_se",
    "concave_points_se",
    "symmetry_se",
    "fractal_dimension_se",
    "radius_worst",
    "texture_worst",
    "perimeter_worst",
    "area_worst",
    "smoothness_worst",
    "compactness_worst",
    "concavity_worst",
    "concave_points_worst",
    "symmetry_worst",
    "fractal_dimension_worst",
]


def main() -> None:
    df = pd.read_csv(DATA_PATH, header=None, names=COLUMNS)

    features = COLUMNS[2:]
    n_cols = 5
    n_rows = (len(features) + n_cols - 1) // n_cols

    fig, axes = plt.subplots(n_rows, n_cols, figsize=(20, 4 * n_rows))
    axes = axes.flatten()

    for ax, feature in zip(axes, features):
        for diagnosis, color, label in [
            ("B", "tab:blue", "B (bénin)"),
            ("M", "tab:orange", "M (malin)"),
        ]:
            values = df.loc[df["diagnosis"] == diagnosis, feature]
            ax.hist(values, bins=20, alpha=0.6, color=color, label=label, density=True)
        ax.set_title(feature, fontsize=9)
        ax.tick_params(labelsize=7)

    for ax in axes[len(features) :]:
        ax.axis("off")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right")
    fig.suptitle("Distribution des features par diagnostic (B vs M)", fontsize=14)
    fig.tight_layout()
    fig.savefig("histograms.png", dpi=150)
    print("Histogrammes enregistrés dans histograms.png")
    if plt.get_backend().lower() != "agg":
        plt.show()
    plt.close(fig)


if __name__ == "__main__":
    main()
