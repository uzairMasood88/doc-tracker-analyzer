
from collections import Counter, defaultdict

class DocumentAnalyzer:
    """Analyzes document tracking data with full functionality"""
    
    def __init__(self, data):
        """Initialize with loaded data"""
        self.data = data
        # Build country to continent mapping
        self.country_to_continent = self._build_continent_mapping()
    
    def _build_continent_mapping(self):
        """Create a simple country to continent mapping"""
        # Basic mapping - can be expanded with pycountry-convert library
        mapping = {
            # Europe
            'GB': 'Europe', 'DE': 'Europe', 'FR': 'Europe', 'IT': 'Europe', 
            'ES': 'Europe', 'NL': 'Europe', 'BE': 'Europe', 'CH': 'Europe',
            'AT': 'Europe', 'SE': 'Europe', 'NO': 'Europe', 'DK': 'Europe',
            'FI': 'Europe', 'PL': 'Europe', 'CZ': 'Europe', 'PT': 'Europe',
            'GR': 'Europe', 'IE': 'Europe', 'RO': 'Europe', 'HU': 'Europe',
            
            # North America
            'US': 'North America', 'CA': 'North America', 'MX': 'North America',
            
            # South America
            'BR': 'South America', 'AR': 'South America', 'CL': 'South America',
            'CO': 'South America', 'PE': 'South America', 'VE': 'South America',
            
            # Asia
            'CN': 'Asia', 'JP': 'Asia', 'IN': 'Asia', 'KR': 'Asia',
            'SG': 'Asia', 'TH': 'Asia', 'MY': 'Asia', 'ID': 'Asia',
            'PH': 'Asia', 'VN': 'Asia', 'PK': 'Asia', 'BD': 'Asia',
            
            # Africa
            'ZA': 'Africa', 'EG': 'Africa', 'NG': 'Africa', 'KE': 'Africa',
            'MA': 'Africa', 'TN': 'Africa', 'GH': 'Africa',
            
            # Oceania
            'AU': 'Oceania', 'NZ': 'Oceania',
        }
        return mapping
    
    # ========== HELPER FUNCTIONS ==========
    
    def get_all_document_uuids(self, limit=None):
  
        doc_uuids = set()
        for record in self.data:
            doc_id = record.get('subject_doc_id')
            if doc_id:
                doc_uuids.add(doc_id)
        
        result = list(doc_uuids)
        return result[:limit] if limit else result
    
    def get_all_visitor_uuids(self, limit=None):
  
        visitor_uuids = set()
        for record in self.data:
            visitor_id = record.get('visitor_uuid')
            if visitor_id:
                visitor_uuids.add(visitor_id)
        
        result = list(visitor_uuids)
        return result[:limit] if limit else result
    
    def get_popular_documents(self, n=10):
       
        doc_views = Counter()
        
        for record in self.data:
            doc_id = record.get('subject_doc_id')
            if doc_id:
                doc_views[doc_id] += 1
        
        return doc_views.most_common(n)
    
    def print_sample_uuids(self, n=5):
      
        print("\n" + "="*70)
        print("SAMPLE UUIDs FOR TESTING")
        print("="*70)
        
        # Show popular documents
        print("\nMOST POPULAR DOCUMENTS (by view count):")
        popular_docs = self.get_popular_documents(n)
        for i, (doc_uuid, count) in enumerate(popular_docs, 1):
            print(f"{i}. {doc_uuid} ({count} views)")
        
        # Show sample visitors
        print(f"\nSAMPLE VISITOR UUIDs (first {n}):")
        visitors = self.get_all_visitor_uuids(n)
        for i, visitor_uuid in enumerate(visitors, 1):
            print(f"{i}. {visitor_uuid}")
        
        print("="*70)
        print("TIP: Copy any UUID above to test the tasks!")
        print("="*70 + "\n")
    
    # ========== TASK IMPLEMENTATIONS ==========
    
    def count_by_country(self, doc_uuid):
        """Count views per country for a document (Task 2a)"""
        country_counts = Counter()
        
        for record in self.data:
            if record.get('subject_doc_id') == doc_uuid:
                country = record.get('visitor_country', 'Unknown')
                country_counts[country] += 1
        
        return dict(country_counts)
    
    def count_by_continent(self, doc_uuid):
        """Count views per continent for a document (Task 2b)"""
        continent_counts = Counter()
        
        for record in self.data:
            if record.get('subject_doc_id') == doc_uuid:
                country = record.get('visitor_country', 'Unknown')
                continent = self.country_to_continent.get(country, 'Other')
                continent_counts[continent] += 1
        
        return dict(continent_counts)
    
    def count_browsers_verbose(self):
        """Count views per browser - verbose version (Task 3a)"""
        browser_counts = Counter()
        
        for record in self.data:
            user_agent = record.get('visitor_useragent', 'Unknown')
            browser_counts[user_agent] += 1
        
        return dict(browser_counts)
    
    def count_browsers_simplified(self):
        """Count views per browser - simplified version (Task 3b)"""
        browser_counts = Counter()
        
        for record in self.data:
            user_agent = record.get('visitor_useragent', '')
            browser = self._extract_browser_name(user_agent)
            browser_counts[browser] += 1
        
        return dict(browser_counts)
    
    def _extract_browser_name(self, user_agent):
        """Extract main browser name from user agent string"""
        if not user_agent:
            return 'Unknown'
        
        # Check for common browsers in order
        user_agent_lower = user_agent.lower()
        
        if 'edg' in user_agent_lower or 'edge' in user_agent_lower:
            return 'Edge'
        elif 'chrome' in user_agent_lower and 'chromium' not in user_agent_lower:
            return 'Chrome'
        elif 'firefox' in user_agent_lower:
            return 'Firefox'
        elif 'safari' in user_agent_lower and 'chrome' not in user_agent_lower:
            return 'Safari'
        elif 'opera' in user_agent_lower or 'opr' in user_agent_lower:
            return 'Opera'
        elif 'msie' in user_agent_lower or 'trident' in user_agent_lower:
            return 'Internet Explorer'
        else:
            return 'Other'
    
    def get_top_readers(self, n=10):
        """Find users with most reading time (Task 4)"""
        reader_time = defaultdict(int)
        
        for record in self.data:
            user_uuid = record.get('visitor_uuid')
            read_time = record.get('event_readtime', 0)
            if user_uuid:
                reader_time[user_uuid] += read_time
        
        # Sort by time and get top N
        sorted_readers = sorted(reader_time.items(),
                              key=lambda x: x[1],
                              reverse=True)
        return sorted_readers[:n]
    
    def get_visitors_for_document(self, doc_uuid):
        """Get all visitor UUIDs who read a document (Task 5a)"""
        visitors = set()
        
        for record in self.data:
            if record.get('subject_doc_id') == doc_uuid:
                visitor = record.get('visitor_uuid')
                if visitor:
                    visitors.add(visitor)
        
        return list(visitors)
    
    def get_documents_for_visitor(self, visitor_uuid):
        """Get all document UUIDs read by a visitor (Task 5b)"""
        documents = set()
        
        for record in self.data:
            if record.get('visitor_uuid') == visitor_uuid:
                doc = record.get('subject_doc_id')
                if doc:
                    documents.add(doc)
        
        return list(documents)
    
    def get_also_likes(self, doc_uuid, visitor_uuid=None, sort_func=None):
      
        # Get all visitors who read the input document
        if visitor_uuid:
            # If specific visitor provided, use only that one
            visitors = [visitor_uuid] if visitor_uuid in self.get_visitors_for_document(doc_uuid) else []
        else:
            visitors = self.get_visitors_for_document(doc_uuid)
        
        # Get all documents read by these visitors
        related_docs = defaultdict(set)  # doc_uuid -> set of visitors
        
        for visitor in visitors:
            docs = self.get_documents_for_visitor(visitor)
            for doc in docs:
                if doc != doc_uuid:  # Exclude the input document
                    related_docs[doc].add(visitor)
        
        # Convert to list of (doc_uuid, reader_count)
        doc_list = [(doc, len(readers)) for doc, readers in related_docs.items()]
        
        # Apply sorting function if provided
        if sort_func:
            doc_list = sort_func(doc_list)
        else:
            # Default: sort by reader count (descending)
            doc_list.sort(key=lambda x: x[1], reverse=True)
        
        return doc_list
    
    def get_also_likes_top_n(self, doc_uuid, visitor_uuid=None, n=10):
        """Get top N also-liked documents sorted by reader count (Task 5d)"""
        sort_by_readers = lambda docs: sorted(docs, key=lambda x: x[1], reverse=True)
        results = self.get_also_likes(doc_uuid, visitor_uuid, sort_by_readers)
        return results[:n]
    
    def get_also_likes_graph_data(self, doc_uuid, visitor_uuid=None, n=10):
        
        # Get top N also-liked documents
        also_liked = self.get_also_likes_top_n(doc_uuid, visitor_uuid, n)
        also_doc_uuids = [doc for doc, count in also_liked]
        
        # Get all relevant visitors
        all_visitors = set()
        if visitor_uuid:
            all_visitors.add(visitor_uuid)
        
        # Build reader relationships
        doc_readers = defaultdict(list)
        
        for record in self.data:
            doc = record.get('subject_doc_id')
            visitor = record.get('visitor_uuid')
            
            if doc == doc_uuid or doc in also_doc_uuids:
                if visitor and visitor not in doc_readers[doc]:
                    doc_readers[doc].append(visitor)
                    all_visitors.add(visitor)
        
        return {
            'input_doc': doc_uuid,
            'input_visitor': visitor_uuid,
            'also_docs': also_doc_uuids,
            'doc_readers': dict(doc_readers),
            'all_visitors': list(all_visitors)
        }
    
    def get_document_stats(self):
        """Get basic statistics about documents"""
        doc_ids = set()
        visitor_ids = set()
        countries = set()
        
        for record in self.data:
            doc_ids.add(record.get('subject_doc_id'))
            visitor_ids.add(record.get('visitor_uuid'))
            countries.add(record.get('visitor_country'))
        
        return {
            'total_records': len(self.data),
            'unique_documents': len(doc_ids),
            'unique_visitors': len(visitor_ids),
            'unique_countries': len(countries)
        }