import openfoodfacts
from mcp.server.fastmcp import FastMCP

# Initialize the FastMCP server
mcp = FastMCP("food-api")

@mcp.tool()
def search_food(query: str) -> str:
    """Search for food products by name."""
    api = openfoodfacts.API(user_agent="mcp-food-lab/1.0")
    results = api.product.text_search(query)
    products = results.get("products", [])

    if not products:
        return f"No products found for: {query}"

    output = []
    # Get the top 3 results
    for p in products[:3]:
        name = p.get("product_name", "Unknown")
        brand = p.get("brands", "Unknown brand")
        nutri = p.get("nutriscore_grade", "N/A").upper()
        cal = p.get("nutriments", {}).get("energy-kcal_100g", "N/A")

        output.append(f"Product: {name}\nBrand: {brand}\nNutriScore: {nutri}\nCalories: {cal} kcal/100g")

    return "\n---\n".join(output)

@mcp.tool()
def get_food_by_barcode(barcode: str) -> str:
    """Get detailed nutrition info by product barcode.
    Example: 3017620422003 for Nutella."""
    api = openfoodfacts.API(user_agent="mcp-food-lab/1.0")
    p = api.product.get(barcode)

    if not p:
        return f"No product found for barcode: {barcode}"

    # Extract detailed nutritional info
    return f"""Product: {p.get('product_name', 'N/A')}
Brand: {p.get('brands', 'N/A')}
NutriScore: {p.get('nutriscore_grade', 'N/A').upper()}
Calories: {p.get('nutriments', {}).get('energy-kcal_100g', 'N/A')} kcal/100g
Protein: {p.get('nutriments', {}).get('proteins_100g', 'N/A')} g/100g
Fat: {p.get('nutriments', {}).get('fat_100g', 'N/A')} g/100g
Carbs: {p.get('nutriments', {}).get('carbohydrates_100g', 'N/A')} g/100g"""

if __name__ == "__main__":
    # This allows the script to run locally
    mcp.run()