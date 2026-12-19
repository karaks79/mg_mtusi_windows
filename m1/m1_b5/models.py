"""Идентификаторы и проверенные ревизии локальных моделей."""

QWEN = "Qwen/Qwen3-0.6B"
SENTIMENT = "cointegrated/rubert-tiny-sentiment-balanced"
NER = "Babelscape/wikineural-multilingual-ner"
QA = "AlexKay/xlm-roberta-large-qa-multilingual-finedtuned-ru"
BART = "facebook/bart-large-cnn"
# Модели сохраняются сюда: C:\Users\grape\.cache\huggingface\hub
MINILM = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
# mg-19.12.2026 ------------------------------------------------------
MPNET = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
DISTILUSE = "sentence-transformers/distiluse-base-multilingual-cased-v2"
# mg-19.12.2026 ------------------------------------------------------

REVISIONS = {
    QWEN: "c1899de289a04d12100db370d81485cdf75e47ca",
    SENTIMENT: "e0679dd4460e48648f5d4d819ae0f505384f5a9d",
    NER: "bed6ee7a45d2827b6c90a4fd7983f0241ae0a5c1",
    QA: "6cc14366f0cc95428a695d30594a93dd6935d800",
    BART: "37f520fa929c961707657b28798b30c003dd100b",
    MINILM: "e8f8c211226b894fcb81acc59f3b34ba3efd5f42",
    # mg-19.12.2026 ------------------------------------------------------
    MPNET: "4328cf26390c98c5e3c738b4460a05b95f4911f5",
    DISTILUSE: "bfe45d0732ca50787611c0fe107ba278c7f3f889",
    # mg-19.12.2026 ------------------------------------------------------
}
