from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "vgsales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"


def load_data() -> pd.DataFrame:
    """Load the video game sales dataset from the project directory."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Khong tim thay file du lieu: {DATA_PATH}")

    return pd.read_csv(DATA_PATH)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean missing values and normalize year data."""
    cleaned = df.dropna(subset=["Year", "Publisher"]).copy()
    cleaned["Year"] = cleaned["Year"].astype(int)
    cleaned.drop_duplicates(inplace=True)
    return cleaned


def save_current_plot(file_name: str) -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / file_name, dpi=160)
    plt.close()


def describe_dataset(df: pd.DataFrame, cleaned: pd.DataFrame) -> None:
    print("5 dong du lieu dau tien:")
    print(df.head())

    print(f"\nKich thuoc ban dau: {df.shape}")
    print(f"Kich thuoc sau lam sach: {cleaned.shape}")

    print("\nThong tin tong quan:")
    df.info()

    print("\nThong ke mo ta:")
    print(df.describe(include="all"))

    missing_values = df.isnull().sum()
    print("\nGia tri thieu:")
    print(missing_values[missing_values > 0])

    duplicate_rows = df.duplicated().sum()
    print(f"\nSo luong hang trung lap: {duplicate_rows}")


def create_charts(df: pd.DataFrame, cleaned: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")

    sample = df.sample(n=min(1000, len(df)), random_state=1)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=sample, x="NA_Sales", y="Global_Sales", alpha=0.5)
    plt.title("Moi quan he giua doanh thu Bac My va doanh thu toan cau")
    plt.xlabel("Doanh thu Bac My (trieu ban)")
    plt.ylabel("Doanh thu toan cau (trieu ban)")
    save_current_plot("na_sales_vs_global_sales.png")

    plt.figure(figsize=(10, 6))
    cleaned["Genre"].value_counts().head(5).plot(
        kind="bar",
        color=sns.color_palette("viridis"),
    )
    plt.title("Top 5 the loai game theo so luong")
    plt.xlabel("The loai")
    plt.ylabel("So luong game")
    plt.xticks(rotation=45)
    save_current_plot("top_5_genres.png")

    games_per_year = cleaned.groupby("Year")["Name"].count()
    plt.figure(figsize=(15, 6))
    games_per_year.plot(kind="line", marker="o")
    plt.title("So luong game phat hanh qua cac nam")
    plt.ylabel("So luong game")
    plt.xlabel("Nam")
    plt.grid(True)
    plt.xlim(1980, 2017)
    save_current_plot("games_per_year.png")

    top_5_genres = cleaned["Genre"].value_counts().head(5).index
    top_genres_data = cleaned[cleaned["Genre"].isin(top_5_genres)]
    plt.figure(figsize=(14, 8))
    sns.boxplot(data=top_genres_data, x="Genre", y="Global_Sales", hue="Genre", palette="pastel", legend=False)
    plt.title("Phan bo doanh thu toan cau cua top 5 the loai game")
    plt.xlabel("The loai")
    plt.ylabel("Doanh thu toan cau (trieu ban)")
    plt.ylim(0, 10)
    save_current_plot("global_sales_distribution_top_genres.png")


def print_insights(cleaned: pd.DataFrame) -> None:
    top_genre = cleaned["Genre"].value_counts().idxmax()
    top_platform = cleaned["Platform"].value_counts().idxmax()
    best_selling = cleaned.sort_values("Global_Sales", ascending=False).iloc[0]
    release_peak_year = cleaned.groupby("Year")["Name"].count().idxmax()

    print("\nNhan xet nhanh:")
    print(f"- The loai co nhieu game nhat: {top_genre}")
    print(f"- Nen tang co nhieu game nhat: {top_platform}")
    print(f"- Game co doanh thu toan cau cao nhat: {best_selling['Name']} ({best_selling['Global_Sales']} trieu ban)")
    print(f"- Nam co nhieu game phat hanh nhat: {release_peak_year}")
    print(f"- Bieu do da duoc luu trong thu muc: {OUTPUT_DIR}")


def main() -> None:
    original = load_data()
    cleaned = clean_data(original)
    describe_dataset(original, cleaned)
    create_charts(original, cleaned)
    print_insights(cleaned)


if __name__ == "__main__":
    main()
