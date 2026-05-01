# MCP_FOOD_SERVER

MCP server for Claude Desktop using OpenFoodFacts API to answer Food-related queries via WSL Ubuntu.

## Tools
* **search_food(query)**: Search food products by name
* **get_food_by_barcode(barcode)**: Get nutrition info by EAN barcode

## Setup Instructions

Run the following commands in your bash terminal to set up the environment and run the server:

```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install the required dependencies
pip install -r requirement.txt

# Run the server
python server.py 