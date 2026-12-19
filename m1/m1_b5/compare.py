
# mg-19.12.2026 ------------------------------------------------------

import csv
from pathlib import Path

from sentence_transformers import SentenceTransformer

from models import MINILM, MPNET, DISTILUSE, REVISIONS
from search import COURSE_DOCS, search


RESULTS_DIR = Path("results")

QUERIES = [
    "Сервис на Python должен принимать HTTP-запросы и автоматически публиковать интерактивную документацию доступных методов. Что выбрать?",
    "Как упаковать приложение вместе с его окружением, чтобы запуск на другом сервере не зависел от установленных там библиотек?",
    "Нужна СУБД с реляционной структурой данных, но при этом с возможностью хранить отдельные поля в JSON и расширять функциональность.",
    "Мы уже используем PostgreSQL, но хотим искать наиболее близкие по смыслу фрагменты документов, используя их числовые представления. Не хочется переносить данные в отдельную систему.",
    "Нужен быстрый промежуточный слой для хранения временных результатов и организации очереди фоновых задач.",
    "Нужно объединить несколько последовательных операций с большой языковой моделью в единый сценарий, передавая результат одного этапа следующему.",
    "Есть локальная языковая модель. Нужно запустить её на компьютере разработчика как сервис, чтобы другие приложения могли обращаться к ней по HTTP.",
    "Для RAG требуется управляемое облачное хранилище векторов. Не хочется самостоятельно разворачивать и обслуживать инфраструктуру.",
    "Python-приложение должно получать сообщения пользователей из Telegram и отправлять ответы. Для работы с платформой используется aiogram.",
    "Политика компании запрещает отправлять запросы внешним провайдерам. Нужен инструмент, позволяющий запускать LLM на собственном компьютере и обращаться к ней локально.",
]

EXPECTED = [
    "FastAPI",
    "Docker",
    "PostgreSQL",
    "pgvector",
    "Redis",
    "LangChain",
    "Ollama",
    "Pinecone",
    "Telegram Bot API",
    "Ollama",
]

MODELS = [MINILM, MPNET, DISTILUSE]


def evaluate_model(model, model_id: str) -> tuple[list, dict]:
    doc_embeddings = model.encode(
        COURSE_DOCS,
        convert_to_tensor=True,
    )

    print("Размер массива", doc_embeddings.shape)

    hits_at_1 = 0
    hits_at_3 = 0
    details = []

    for number, (query, target) in enumerate(
        zip(QUERIES, EXPECTED),
        start=1,
    ):
        ranked = search(
            model,
            COURSE_DOCS,
            doc_embeddings,
            query,
            top_k=len(COURSE_DOCS),
        )

        rank = next(
            (
                position
                for position, (doc, _) in enumerate(ranked, start=1)
                if doc.startswith(target + " ")
            ),
            None,
        )

        if rank == 1:
            hits_at_1 += 1

        if rank is not None and rank <= 3:
            hits_at_3 += 1

        print(f"\nЗапрос: {query}")

        for position, (doc, score) in enumerate(ranked[:3], start=1):
            print(f"{position}. [{score:.2f}] {doc}")

        print(f"Ожидаемый документ: {target}; ранг: {rank or 'не найден'}")

        details.append({
            "query_number": number,
            "query": query,
            "expected_document": target,
            "rank": rank if rank is not None else "не найден",
        })

    total = len(QUERIES)

    metrics = {
        "model": model_id,
        "embedding_dimension": doc_embeddings.shape[1],
        "hit_at_1": hits_at_1,
        "hit_at_1_percent": f"{hits_at_1 / total:.0%}",
        "hit_at_3": hits_at_3,
        "hit_at_3_percent": f"{hits_at_3 / total:.0%}",
    }

    print("\nРезультаты модели:", model_id)
    print(f"Hit@1: {hits_at_1}/{total} ({hits_at_1 / total:.0%})")
    print(f"Hit@3: {hits_at_3}/{total} ({hits_at_3 / total:.0%})")

    return details, metrics


def save_results(all_details: dict, all_metrics: list) -> None:
    
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    
    with open(
        RESULTS_DIR / "comparison_details.csv",
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        fieldnames = [
            "query_number",
            "query",
            "expected_document",
            *MODELS,
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for number in range(len(QUERIES)):
            row = {
                "query_number": number + 1,
                "query": QUERIES[number],
                "expected_document": EXPECTED[number],
            }

            for model_id in MODELS:
                row[model_id] = all_details[model_id][number]["rank"]

            writer.writerow(row)

    with open(
        RESULTS_DIR / "comparison_metrics.csv",
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        fieldnames = [
            "model",
            "embedding_dimension",
            "hit_at_1",
            "hit_at_1_percent",
            "hit_at_3",
            "hit_at_3_percent",
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_metrics)

    print("\nCSV-файлы сохранены:")
    print("comparison_details.csv")
    print("comparison_metrics.csv")


def main() -> None:
    all_details = {}
    all_metrics = []

    for model_id in MODELS:
        print("\n" + "=" * 70)
        print("Модель:", model_id)
        print("=" * 70)

        model = SentenceTransformer(
            model_id,
            revision=REVISIONS[model_id],
            device="cpu",
        )

        details, metrics = evaluate_model(model, model_id)

        all_details[model_id] = details
        all_metrics.append(metrics)

        del model

    save_results(all_details, all_metrics)


if __name__ == "__main__":
    main()

# mg-19.12.2026 ------------------------------------------------------
