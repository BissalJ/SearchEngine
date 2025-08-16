import requests
import json

SOLR_URL = 'http://localhost:8983/solr/library'

def add_field(field_name, field_type, indexed=True, stored=True, required=False):
    """Add a field to the Solr schema"""
    field_data = {
        "add-field": {
            "name": field_name,
            "type": field_type,
            "indexed": indexed,
            "stored": stored,
            "required": required
        }
    }
    
    response = requests.post(
        f"{SOLR_URL}/schema",
        headers={'Content-Type': 'application/json'},
        data=json.dumps(field_data)
    )
    
    if response.status_code == 200:
        print(f"✅ Added field: {field_name}")
    else:
        print(f"❌ Failed to add field {field_name}: {response.text}")

def main():
    print("Updating Solr schema with custom fields...")
    
    # Add custom fields from our schema
    fields_to_add = [
        ("content_txt", "text_general", True, True, False),
        ("author_s", "string", True, True, False),
        ("date_dt", "pdate", True, True, False),
        ("hash_s", "string", True, True, False)
    ]
    
    for field_name, field_type, indexed, stored, required in fields_to_add:
        add_field(field_name, field_type, indexed, stored, required)
    
    print("\nSchema update completed!")
    print("You can now index documents using: python scripts/parse_and_index_simple.py")

if __name__ == "__main__":
    main()
