import json

class DataLoader:
    """Loads JSON data from files"""
    
    def __init__(self, filepath):
        """Initialize with a file path"""
        self.filepath = filepath
        self.data = []
    
    def load_data(self):
        """Load JSON file and return data - supports both JSON array and JSONL formats"""
        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                content = file.read()
                
                # Check if file is empty
                if not content.strip():
                    print(f"Error: File is empty: {self.filepath}")
                    return []
                
                # Try to parse as regular JSON array first
                try:
                    self.data = json.loads(content)
                    
                    # Verify it's a list
                    if not isinstance(self.data, list):
                        print("Error: JSON should contain an array/list of records")
                        return []
                    
                    print(f"Loaded {len(self.data)} records (JSON array format)")
                    return self.data
                    
                except json.JSONDecodeError:
                    # If that fails, try JSONL format (one JSON object per line)
                    print("Attempting to load as JSONL (JSON Lines) format...")
                    self.data = []
                    
                    lines = content.strip().split('\n')
                    for line_num, line in enumerate(lines, 1):
                        line = line.strip()
                        if line:  # Skip empty lines
                            try:
                                record = json.loads(line)
                                self.data.append(record)
                            except json.JSONDecodeError as e:
                                print(f"Warning: Skipping invalid JSON on line {line_num}: {str(e)}")
                                continue
                    
                    if self.data:
                        print(f"Loaded {len(self.data)} records (JSONL format)")
                        return self.data
                    else:
                        print("Error: No valid JSON records found")
                        return []
                
        except FileNotFoundError:
            print(f"Error: File not found: {self.filepath}")
            print(f"Please check the file path is correct")
            return []
            
        except Exception as e:
            print(f"Error: Unexpected error loading file: {str(e)}")
            return []
    
    def get_record_count(self):
        """Return number of records"""
        return len(self.data)
    
    def get_sample_record(self):
        """Return first record as example"""
        if self.data:
            return self.data[0]
        return None