
import argparse, json

def extract_params(query: str):
    filters = {}
    for brand in ["nike","adidas","puma","reebok"]:
        if brand in query.lower():
            filters["brand"] = brand
            break
    for color in ["black","white","blue","red","green"]:
        if color in query.lower():
            filters["color"] = color
            break
    return {"route": "products", "filters": filters, "top_k": 10}

def main():
    parser = argparse.ArgumentParser(description="RAG Params CLI")
    parser.add_argument("query", type=str, help="User query")
    args = parser.parse_args()
    result = extract_params(args.query)
    print("# Params from query")
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
