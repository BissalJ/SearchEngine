import pysolr

SOLR_URL = 'http://localhost:8983/solr/library'
solr = pysolr.Solr(SOLR_URL, always_commit=True)

def search(query, rows=10):
    print(f"Searching for: '{query}'")
    
    # Try simple query first
    try:
        results = solr.search(query, **{"rows": rows})
        print(f"Found {len(results)} results")
        
        if len(results) > 0:
            for result in results:
                score = result.get('score', 'N/A')
                score_str = f"{score:.3f}" if isinstance(score, (int, float)) else str(score)
                print(f"  {result['id']} (score: {score_str})")
        else:
            print("  No results found")
            
        return [result['id'] for result in results]
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    q = input("Enter search query: ")
    search(q)

