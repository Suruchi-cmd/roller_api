"""
Get all product IDs and names from Roller API
"""

from roller_client import RollerAPIClient


def get_all_products():
    """
    Fetch and display all products with their IDs and names
    """
    client = RollerAPIClient()

    print("=" * 80)
    print("FETCHING ALL PRODUCTS")
    print("=" * 80)
    print("\nRetrieving products from API...")

    # Get all products using the helper method
    all_products = client.get_all_pages('get_products')

    print(f"✓ Found {len(all_products)} product(s)\n")

    if not all_products:
        print("No products found.")
        return

    # Display products sorted by product ID
    print("-" * 80)
    print(f"{'Product ID':<15} {'Product Name':<50} {'Type':<15}")
    print("-" * 80)

    for product in sorted(all_products, key=lambda x: x.get('productId', 0)):
        product_id = product.get('productId', 'N/A')
        product_name = product.get('name', 'Unnamed Product')
        product_type = product.get('productType', 'N/A')

        # Truncate name if too long
        if len(product_name) > 48:
            product_name = product_name[:45] + "..."

        print(f"{str(product_id):<15} {product_name:<50} {product_type:<15}")

    print("-" * 80)
    print(f"\nTotal: {len(all_products)} products")
    print("=" * 80)

    # Show product type summary
    print("\nProduct Type Summary:")
    type_counts = {}
    for product in all_products:
        product_type = product.get('productType', 'Unknown')
        type_counts[product_type] = type_counts.get(product_type, 0) + 1

    for product_type, count in sorted(type_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {product_type}: {count} product(s)")

    print("=" * 80)


if __name__ == "__main__":
    """
    Run the script to fetch all products

    Usage:
        python get_all_products.py

    Requirements:
        - .env file with ROLLER_CLIENT_ID and ROLLER_CLIENT_SECRET
        - pip install -r requirements.txt
    """
    try:
        get_all_products()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. Created .env file with valid credentials")
        print("2. Installed requirements: pip install -r requirements.txt")
        print("3. Have network connectivity to Roller API")
