"""
Search API module for web research and information gathering

Features:
- Search the web for any topic
- Search OpenAI Skydive specifically
- Access reference images and videos
- Store search results for context
"""

import requests
import json
from typing import Optional, List, Dict, Any
from pathlib import Path


class SearchAPI:
    """
    Search API for web research
    
    Features:
    - Web search (Google, DuckDuckGo, Bing)
    - Image/video search
    - Context-aware search history
    - Reference collection
    """
    
    def __init__(self):
        self.search_history = []
        self.reference_images = []
        self.reference_videos = []
        self.search_timeout = 10
        
    def search(self, query: str, engine: str = "google", 
               image_only: bool = False, video_only: bool = False,
               max_results: int = 10) -> Dict[str, Any]:
        """
        Perform a web search
        
        Args:
            query: Search query
            engine: Search engine (google, duckduckgo, bing)
            image_only: Return only images
            video_only: Return only videos
            max_results: Maximum number of results
            
        Returns:
            Dict containing search results
        """
        url = "https://www.googleapis.com/customsearch/v1"
        
        params = {
            "q": query,
            "key": "YOUR_API_KEY_HERE",  # Add your Google Custom Search API key
            "hl": "en",
            "num": max_results,
            "cx": "custom:your_search_engine_id"  # Add your custom search engine ID
        }
        
        try:
            response = requests.get(url, params=params, timeout=self.search_timeout)
            response.raise_for_status()
            
            results = response.json()
            
            if results.get("error"):
                return self._handle_error(results)
            
            self._add_to_history(query)
            
            # Filter by type
            if image_only:
                results = [r for r in results if "image" in r]
            elif video_only:
                results = [r for r in results if "video" in r]
            
            return {
                "query": query,
                "engine": engine,
                "results": results,
                "count": len(results)
            }
            
        except Exception as e:
            print(f"Search error: {e}")
            return {"error": str(e)}
    
    def search_skydive(self, query: str = "OpenAI Skydive",
                       max_results: int = 20) -> Dict[str, Any]:
        """
        Search specifically about OpenAI Skydive
        
        Args:
            query: Additional query terms
            max_results: Maximum number of results
            
        Returns:
            Dict containing Skydive search results
        """
        full_query = f"OpenAI Skydive {query}" if query else "OpenAI Skydive"
        
        # Search for articles and explanations
        articles = self.search(full_query, max_results=max_results)
        
        # Search for images
        images = self.search(f"OpenAI Skydive {query}", image_only=True, max_results=10)
        
        # Search for videos
        videos = self.search(f"OpenAI Skydive {query}", video_only=True, max_results=5)
        
        # Store references
        self._add_references(articles, images, videos)
        
        return {
            "query": full_query,
            "articles": articles,
            "images": images,
            "videos": videos,
            "total_results": articles.get("count", 0) + images.get("count", 0) + videos.get("count", 0)
        }
    
    def search_reference(self, topic: str) -> Dict[str, Any]:
        """
        Search for reference images and videos on a topic
        
        Args:
            topic: Topic to search for
            
        Returns:
            Dict containing reference results
        """
        articles = self.search(topic, max_results=10)
        images = self.search(topic, image_only=True, max_results=10)
        
        self._add_references(articles, images, [])
        
        return {
            "query": topic,
            "articles": articles,
            "images": images,
            "reference_count": len(self.reference_images) + len(self.reference_videos)
        }
    
    def get_search_history(self) -> List[Dict[str, Any]]:
        """Get search history"""
        return self.search_history
    
    def clear_history(self):
        """Clear search history"""
        self.search_history = []
    
    def _add_to_history(self, query: str):
        """Add query to search history"""
        self.search_history.append({
            "query": query,
            "timestamp": self._get_timestamp()
        })
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _add_references(self, articles, images, videos):
        """Add search results to reference collection"""
        if "results" in articles and articles["results"]:
            for result in articles["results"][:5]:
                self.reference_images.append({
                    "source": result.get("snippet", "")[:50],
                    "url": result.get("link", "")
                })
    
    def _handle_error(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Handle search API errors"""
        return {
            "error": data.get("error", {}).get("message", "Unknown error"),
            "details": data.get("error", {}).get("details", [])
        }


# Global search API instance
search_api = SearchAPI()
