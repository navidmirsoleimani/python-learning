import numpy as np


def main():
    np.random.seed(42)

    days = np.arange(1, 8)
    sales = np.random.randint(100, 501, size=7)
    percentages = np.random.rand(7) * 0.20

    print("SALES REPORT")
    print("-" * 30)

    print(f"Days: {days}")
    print(f"Sales: {sales}")
    print(f"Discounts: {percentages * 100}")

    print(f"\nTotal sales: {np.sum(sales)}")
    print(f"Average daily sales: {np.mean(sales):.2f}")
    print(f"Highest daily sales: {np.max(sales)}")
    print(f"Lowest daily sales: {np.min(sales)}")

    adjusted_sales = sales * (1 - percentages)
    print(f"Adjusted sales: {adjusted_sales}")

    identity_matrix = np.eye(3)

    print("\nIDENTITY MATRIX")
    print(identity_matrix)
    print(f"Shape: {identity_matrix.shape}")
    print(f"Dtype: {identity_matrix.dtype}")


if __name__ == "__main__":
    main()