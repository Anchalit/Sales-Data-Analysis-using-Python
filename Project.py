import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

CSV_PATH = Path(__file__).with_name("sales.csv")
REQUIRED_COLUMNS = {"Product", "Region", "Sales"}


def show_or_save_plot(filename: str) -> None:
    backend = plt.get_backend().lower()
    if "agg" in backend:
        plt.savefig(filename)
        plt.close()
    else:
        plt.show()


def load_sales_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")

    if path.stat().st_size == 0:
        raise ValueError(f"Data file is empty: {path}")

    data_frame = pd.read_csv(path)

    missing_columns = REQUIRED_COLUMNS - set(data_frame.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    data_frame["Sales"] = pd.to_numeric(data_frame["Sales"], errors="coerce")
    data_frame = data_frame.dropna(subset=["Sales"])

    if data_frame.empty:
        raise ValueError("Dataset has no valid Sales rows after cleaning.")

    return data_frame


def main() -> None:
    data = load_sales_data(CSV_PATH)

    # Display first 5 rows
    print("First 5 Rows of Dataset:")
    print(data.head())

    # Basic Information
    print("\nDataset Info:")
    data.info()

    # Check missing values
    print("\nMissing Values:")
    print(data.isnull().sum())

    # Total Sales
    total_sales = data["Sales"].sum()
    print("\nTotal Sales:", total_sales)

    # Sales by Product
    sales_by_product = data.groupby("Product")["Sales"].sum()
    print("\nSales by Product:")
    print(sales_by_product)

    # Sales by Region
    sales_by_region = data.groupby("Region")["Sales"].sum()
    print("\nSales by Region:")
    print(sales_by_region)

    # Visualization - Bar Chart (Product vs Sales)
    plt.figure(figsize=(6, 4))
    sales_by_product.plot(kind="bar", color="skyblue")
    plt.title("Total Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Sales")
    plt.tight_layout()
    show_or_save_plot("sales_by_product.png")

    # Visualization - Pie Chart (Region-wise Sales)
    plt.figure(figsize=(6, 6))
    sales_by_region.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Sales Distribution by Region")
    plt.ylabel("")
    plt.tight_layout()
    show_or_save_plot("sales_by_region.png")


if __name__ == "__main__":
    main()
