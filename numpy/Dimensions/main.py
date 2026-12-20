import numpy as np


def display_array_info(name, array):
    print(f"\n--- {name} ---")
    print(array)
    print(f"Dimensions: {array.ndim}")
    print(f"Shape: {array.shape}")
    print(f"Size: {array.size}")
    print(f"Data type: {array.dtype}")


def analyze_sales(sales):
    print("\n--- Sales Analysis ---")

    print(f"Total sales per product: {np.sum(sales, axis=0)}")
    print(f"Total sales per day: {np.sum(sales, axis=1)}")

    print(f"Average per product: {np.mean(sales, axis=0)}")
    print(f"Average per day: {np.mean(sales, axis=1)}")

    print(f"Highest sale: {np.max(sales)}")
    print(f"Lowest sale: {np.min(sales)}")


def demonstrate_reshape(sales):
    print("\n--- Reshaping ---")

    flattened = sales.reshape(-1)
    reshaped = flattened.reshape(2, 3)

    print(f"Original shape: {sales.shape}")
    print(f"Flattened shape: {flattened.shape}")
    print(f"Reshaped array:\n{reshaped}")


def demonstrate_flatten_vs_ravel():
    print("\n--- Flatten vs Ravel ---")

    matrix = np.array([
        [10, 20, 30],
        [40, 50, 60]
    ])

    copied = matrix.flatten()
    viewed = matrix.ravel()

    copied[0] = 999
    viewed[1] = 888

    print(f"Original matrix:\n{matrix}")
    print(f"Flatten copy: {copied}")
    print(f"Ravel view: {viewed}")


def main():
    np.random.seed(42)

    sales = np.random.randint(100, 501, size=(7, 3))

    display_array_info("Sales Dataset", sales)

    analyze_sales(sales)

    demonstrate_reshape(sales)

    demonstrate_flatten_vs_ravel()


if __name__ == "__main__":
    main()
