"""
Search API module entry point
"""

from api.search import search_api, SearchAPI


def main():
    """Main entry point for search API"""
    print("Qwendive Search API")
    print("===================")
    
    # Example searches
    print("\n1. Search OpenAI Skydive:")
    skydive_results = search_api.search_skydive(max_results=10)
    print(f"Found {skydive_results.get('total_results', 0)} results")
    
    print("\n2. Search reference for 'remote control':")
    ref_results = search_api.search_reference("remote control")
    print(f"Found {ref_results.get('reference_count', 0)} references")
    
    print("\n3. Search history:")
    history = search_api.get_search_history()
    print(f"Total searches: {len(history)}")
    
    print("\n4. Search any topic:")
    topic_results = search_api.search("machine learning", max_results=5)
    print(f"Found {topic_results.get('count', 0)} results")


if __name__ == "__main__":
    main()
