
import json

# DATA LOADING & INSPECTION

def load_data(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def inspect_data(data):
    if not data:
        print("There is no data.")
        return

    first_transaction = data[0]

    unique_products = {
        transaction.get("product") for transaction in data
    }
    unique_categories = {
        transaction.get("category") for transaction in data
    }
    unique_regions = {
        transaction.get("region") for transaction in data
    }

    print("\n" + "=" * 45)
    print("             DATASET OVERVIEW")
    print("=" * 45)

    print(f"Total transactions: {len(data)}")
    print(f"Unique products: {len(unique_products)}")
    print(f"Dictionary keys: {', '.join(first_transaction.keys())}")

    print(f"\nAvailable categories ({len(unique_categories)}):")
    for category in sorted(unique_categories):
        print(f"  - {category}")

    print(f"\nAvailable regions ({len(unique_regions)}):")
    for region in sorted(unique_regions):
        print(f"  - {region}")


# DATA TRANSFORMATION

def revenue_per_transaction(transaction):
    return transaction.get("price", 0) * transaction.get("quantity", 0)


def add_revenue_to_transactions(data):
    for transaction in data:
        transaction["revenue"] = revenue_per_transaction(transaction)

    return data


# FILTERING

def filter_by_category(data, category):
    return [
        transaction
        for transaction in data
        if transaction.get("category", "").lower() == category.lower()
    ]


def filter_by_region(data, region):
    return [
        transaction
        for transaction in data
        if transaction.get("region", "").lower() == region.lower()
    ]


def filter_by_category_and_region(data, category, region):
    filtered_data = filter_by_category(data, category)
    return filter_by_region(filtered_data, region)


# AGGREGATION

def get_revenue_list(data):
    return [
        transaction.get("revenue", 0)
        for transaction in data
    ]


def calculate_total_revenue(data):
    return sum(get_revenue_list(data))


def calculate_average_revenue(data):
    if not data:
        return 0

    return calculate_total_revenue(data) / len(data)


def filter_revenue_by_field(data, field):
    grouped_revenue = {}

    for transaction in data:
        field_value = transaction.get(field, "")
        revenue = transaction.get("revenue", 0)

        grouped_revenue[field_value] = (
            grouped_revenue.get(field_value, 0) + revenue
        )

    return grouped_revenue


def group_revenue_by_category(data):
    return filter_revenue_by_field(data, "category")


def group_revenue_by_region(data):
    return filter_revenue_by_field(data, "region")


def analyze_categories(data):
    result = {}

    for transaction in data:
        category = transaction.get("category", "")

        if category not in result:
            result[category] = {
                "transactions": 0,
                "total_revenue": 0,
                "total_units_sold": 0,
            }

        result[category]["transactions"] += 1
        result[category]["total_revenue"] += transaction.get("revenue", 0)
        result[category]["total_units_sold"] += transaction.get("quantity", 0)

    return result


# TRANSACTION ANALYSIS

def find_highest_revenue_transaction(data):
    if not data:
        return None

    return max(
        data,
        key=lambda transaction: transaction.get("revenue", 0)
    )


def find_lowest_revenue_transaction(data):
    if not data:
        return None

    return min(
        data,
        key=lambda transaction: transaction.get("revenue", 0)
    )


def sort_transactions_by_revenue(data, descending=True):
    return sorted(
        data,
        key=lambda transaction: transaction.get("revenue", 0),
        reverse=descending
    )


# PRODUCT ANALYSIS

def find_top_selling_products(data):
    product_units = {}

    for transaction in data:
        product = transaction.get("product", "")
        quantity = transaction.get("quantity", 0)

        product_units[product] = (
            product_units.get(product, 0) + quantity
        )

    sorted_products = sorted(
        product_units.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return dict(sorted_products)


# DISPLAY FUNCTIONS

def display_transaction_revenues(data):
    print("\n" + "=" * 45)
    print("         TRANSACTION REVENUES")
    print("=" * 45)

    for transaction in data:
        print(f"\nID: {transaction.get('id')}")
        print(f"Product: {transaction.get('product')}")
        print(f"Quantity: {transaction.get('quantity')}")
        print(f"Unit price: ${transaction.get('price')}")
        print(f"Revenue: ${transaction.get('revenue', 0)}")
        print("-" * 45)


# MAIN

def main():
    data = load_data("sales.json")

    if not data:
        print("There is no data to analyze.")
        return

    add_revenue_to_transactions(data)

    inspect_data(data)

    print("\n" + "=" * 45)
    print("             SALES ANALYSIS")
    print("=" * 45)

    print(f"\nTotal revenue: ${calculate_total_revenue(data):,.2f}")
    print(f"Average transaction revenue: ${calculate_average_revenue(data):,.2f}")

    highest = find_highest_revenue_transaction(data)
    lowest = find_lowest_revenue_transaction(data)

    print("\nHIGHEST REVENUE TRANSACTION")
    print(f"Product: {highest['product']}")
    print(f"Revenue: ${highest['revenue']:,.2f}")
    print(f"Transaction ID: {highest['id']}")

    print("\nLOWEST REVENUE TRANSACTION")
    print(f"Product: {lowest['product']}")
    print(f"Revenue: ${lowest['revenue']:,.2f}")
    print(f"Transaction ID: {lowest['id']}")

    print("\nREVENUE BY CATEGORY")
    for category, revenue in group_revenue_by_category(data).items():
        print(f"{category}: ${revenue:,.2f}")

    print("\nREVENUE BY REGION")
    for region, revenue in group_revenue_by_region(data).items():
        print(f"{region}: ${revenue:,.2f}")

    print("\nCATEGORY ANALYSIS")
    for category, stats in analyze_categories(data).items():
        print(f"\n{category}")
        print(f"Transactions: {stats['transactions']}")
        print(f"Total revenue: ${stats['total_revenue']:,.2f}")
        print(f"Units sold: {stats['total_units_sold']}")

    print("\nTOP 5 SELLING PRODUCTS")
    top_products = list(find_top_selling_products(data).items())[:5]

    for product, units_sold in top_products:
        print(f"{product}: {units_sold} units")

    print("\nTOP 5 TRANSACTIONS BY REVENUE")
    top_transactions = sort_transactions_by_revenue(data)[:5]

    for transaction in top_transactions:
        print(
            f"{transaction['product']} "
            f"(ID: {transaction['id']}): "
            f"${transaction['revenue']:,.2f}"
        )


if __name__ == "__main__":
    main()
