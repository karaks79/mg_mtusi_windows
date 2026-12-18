from schemas import QueryAnalysis
from pydantic import ValidationError


data = {
    "metrics": ["количество заказов", "сумма заказов"],
    "dimensions": ["город", "месяц"],
    "filters": {
        "год": 2026,
        "коллекция": "Венеция"
    }
}

# query = QueryAnalysis.model_validate(data)

response = """
{
    "metrics": ["количество заказов", "сумма заказов"],
    "dimensions": ["город", "месяц"],
    "filters": {
        "год": 2026,
        "коллекция": "Венеция"
    }
}
"""

try:
    query = QueryAnalysis.model_validate_json(response)
    print(query)
except ValidationError as e:
    print("Ошибка структуры ответа LLM:")
    print(e)

query2 = QueryAnalysis.model_validate(data)
print(query2.metrics)
print(query2.filters)

