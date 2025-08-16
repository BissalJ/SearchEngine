import os
import pysolr
from utils import compute_hash
import re
from datetime import datetime

DATA_DIR = 'data'
SOLR_URL = 'http://localhost:8983/solr/library'

solr = pysolr.Solr(SOLR_URL, always_commit=True)

def extract_text_and_metadata(file_path):
    """Extract text and metadata from text files"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract metadata from the content
        metadata = {}
        
        # Look for author
        author_match = re.search(r'Author:\s*(.+)', content)
        if author_match:
            metadata['Author'] = author_match.group(1).strip()
        
        # Look for date
        date_match = re.search(r'Date:\s*(\d{4}-\d{2}-\d{2})', content)
        if date_match:
            metadata['Creation-Date'] = date_match.group(1) + 'T00:00:00Z'
        
        return content, metadata
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return "", {}

def main():
    indexed_hashes = set()
    
    for fname in os.listdir(DATA_DIR):
        fpath = os.path.join(DATA_DIR, fname)
        
        # Only process text files for now
        if not fname.endswith('.txt'):
            continue
            
        print(f"Processing: {fname}")
        
        text, metadata = extract_text_and_metadata(fpath)
        if not text.strip():
            print(f"Skipping empty file: {fname}")
            continue
            
        doc_hash = compute_hash(text)
        if doc_hash in indexed_hashes:
            print(f"Duplicate: {fname}")
            continue
            
        indexed_hashes.add(doc_hash)
        
        doc = {
            "id": fname,
            "content_txt": text,
            "author_s": metadata.get("Author", "Unknown"),
            "date_dt": metadata.get("Creation-Date", None),
            "hash_s": doc_hash
        }
        
        try:
            solr.add([doc])
            print(f"✅ Indexed: {fname}")
        except Exception as e:
            print(f"❌ Failed to index {fname}: {e}")

if __name__ == "__main__":
    main()
