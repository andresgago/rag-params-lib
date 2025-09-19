# rag-params-lib

## Overview
Extracts structured parameters from queries (brand, color, size, top-k).

## Usage
```bash
cd rag-params-lib
python -m rag_params_lib "Nike black size 42"
python -m rag_params_lib "Adidas white size 42"
```

## Examples

### Query with Nike
```bash
python -m rag_params_lib "Nike black size 42"
```
```text
# Params from query
{
  "route": "products",
  "filters": {"brand": "nike", "color": "black"},
  "top_k": 10
}
```

### Query with Adidas
```bash
python -m rag_params_lib "Adidas white size 42"
```
```text
# Params from query
{
  "route": "products",
  "filters": {"brand": "adidas", "color": "white"},
  "top_k": 10
}
```

---

### Edge case (no brand/color)
```bash
python -m rag_params_lib "random text"
```
```text
# Params from query
{
  "route": "products",
  "filters": {},
  "top_k": 10
}
```
