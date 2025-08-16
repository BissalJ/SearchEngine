import json
import pysolr

SOLR_URL = 'http://localhost:8983/solr/library'
solr = pysolr.Solr(SOLR_URL, always_commit=True)

def search(query, rows=10):
    """Search function that explicitly uses content_txt field"""
    search_query = f"content_txt:{query}"
    results = solr.search(search_query, **{"rows": rows})
    return [result['id'] for result in results]

def precision_recall(retrieved, relevant):
    retrieved_set = set(retrieved)
    relevant_set = set(relevant)
    precision = len(retrieved_set & relevant_set) / len(retrieved_set) if retrieved_set else 0
    recall = len(retrieved_set & relevant_set) / len(relevant_set) if relevant_set else 0
    return precision, recall

def main():
    with open('queries.json') as f:
        queries = json.load(f)
    for q in queries:
        print(f"Query: {q['query']}")
        retrieved = search(q['query'], rows=10)
        precision, recall = precision_recall(retrieved, q['relevant'])
        print(f"Precision: {precision:.2f}, Recall: {recall:.2f}\n")

if __name__ == "__main__":
    main()

