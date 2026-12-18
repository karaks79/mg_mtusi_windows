import json
import urllib.request
import pprint
from schemas import QueryAnalysis
from pydantic import ValidationError


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL_NAME = "text-to-sql-gemma3-1b"


def generate(prompt: str) -> dict:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        # "format": "json"
        "format": QueryAnalysis.model_json_schema()
    }

    data = json.dumps(
        payload,
        ensure_ascii=False
    ).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    opener = urllib.request.build_opener(
        urllib.request.ProxyHandler({})
    )

    with opener.open(request, timeout=60) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result


def main(question: str) -> str:
    result = generate(question)
    return result


if __name__ == "__main__":

    questions = [
        "Сколько очков набрал London City в WSL в сезоне 2025/2026 ?",
        "Покажи список клубов WSL с количество забитых и пропущенных голов за прошлый сезон.",
        "Какие клубы не имеют поражений в текущем сезоне WSL ?",
        "Покажи количество набранных очков для Chelsea за последние 5 сезонов",
        "Какой клуб стал чемпионом WSL в позапрошлом сезоне?",
    ]

    # question = "Покажи количество заказов по городам за 2026 год"
    for i, question in enumerate(questions):
        print(f"{i + 1}.{question}")
        
        result = main(question)
        response = result["response"]

        print("Ответ LLM:")
        print(response)

        try:
                
            query = QueryAnalysis.model_validate_json(response)

            if (
                query.metrics is None
                and query.dimensions is None
                and query.filters is None 
            ):
                print("Управляемый отказ: не удалось определить аналитический запрос")
            else:
                pprint.pprint(query)

        except ValidationError as e:
            print("Ошибка валидации ответа LLM:")
            print(e)
            
        print("-" * 60)