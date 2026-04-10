from datasets import Dataset # This import is crucial
from ragas import evaluate

def evaluate_rag_with_raga(query, response, contexts):
    # Ragas evaluate() expects a Dataset object, which you can create from a dict
    data = {
        "question": [query],
        "answer": [response],
        "contexts": [contexts],
    }
    
    evaluation_dataset = Dataset.from_dict(data)

    evaluation_result = evaluate(
        evaluation_dataset,
        metrics=["faithfulness", "context_recall", "answer_relevancy", "context_precision"]
    )
    
    print("\n🔍 RAG Evaluation (RAGA):")
    # This converts the result to a pandas DataFrame and prints the scores
    for metric, score in evaluation_result.to_pandas().iloc[0].items():
        if metric in ["faithfulness", "context_recall", "answer_relevancy", "context_precision"]:
            print(f"{metric.capitalize()}: {score:.3f}")