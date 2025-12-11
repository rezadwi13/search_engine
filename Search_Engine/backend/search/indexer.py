import os
import json
import numpy as np
from collections import defaultdict
from typing import List, Dict, Any
from .preprocess import preprocess_text
import math

class SearchEngine:
    def __init__(self, data_path: str = None):
        """
        Initialize the search engine with optional data path.
        If data_path is provided, it will load and index the data.
        """
        # Inverted index: {term: {doc_id: tf_idf_score}}
        self.inverted_index = defaultdict(dict)
        
        # Document metadata: {doc_id: {title: str, content: str, url: str}}
        self.documents = {}
        
        # Document frequencies: {term: number of docs containing the term}
        self.doc_freq = defaultdict(int)
        
        # Total number of documents
        self.total_docs = 0
        
        # Load sample data if path is provided
        if data_path and os.path.exists(data_path):
            self.load_data(data_path)
            self.build_index()
    
    def load_data(self, file_path: str):
        """Load documents from a JSON file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        for doc in data:
            doc_id = doc.get('id')
            if doc_id is not None:
                self.documents[doc_id] = {
                    'title': doc.get('title', ''),
                    'content': doc.get('content', ''),
                    'url': doc.get('url', '#')
                }
        
        self.total_docs = len(self.documents)
    
    def build_index(self):
        """Build the inverted index from loaded documents."""
        for doc_id, doc in self.documents.items():
            # Combine title and content for indexing
            text = f"{doc['title']} {doc['content']}"
            terms = preprocess_text(text)
            
            # Calculate term frequencies for this document
            term_freq = defaultdict(int)
            for term in terms:
                term_freq[term] += 1
            
            # Update document frequencies and inverted index
            for term, freq in term_freq.items():
                self.inverted_index[term][doc_id] = freq
                self.doc_freq[term] = len(self.inverted_index[term])
    
    def calculate_tfidf(self, term: str, doc_id: str) -> float:
        """Calculate TF-IDF score for a term in a document."""
        if term not in self.inverted_index or doc_id not in self.inverted_index[term]:
            return 0.0
        
        # Term Frequency (TF)
        tf = self.inverted_index[term][doc_id]
        
        # Inverse Document Frequency (IDF)
        idf = math.log((self.total_docs) / (self.doc_freq[term] + 1)) + 1
        
        return tf * idf
    
    def search(self, query: str, top_k: int = 10) -> List[Dict[str, Any]]:
        """
        Search for documents matching the query.
        Returns a list of documents sorted by relevance.
        """
        if not self.documents:
            return []
        
        # Preprocess query
        query_terms = preprocess_text(query)
        if not query_terms:
            return []
        
        # Calculate scores for each document
        scores = defaultdict(float)
        for term in set(query_terms):  # Remove duplicate terms
            if term in self.inverted_index:
                for doc_id in self.inverted_index[term]:
                    scores[doc_id] += self.calculate_tfidf(term, doc_id)
        
        # Sort documents by score (descending)
        sorted_docs = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        # Prepare results
        results = []
        for doc_id, score in sorted_docs[:top_k]:
            doc = self.documents[doc_id].copy()
            doc['id'] = doc_id
            doc['score'] = score
            results.append(doc)
        
        return results
