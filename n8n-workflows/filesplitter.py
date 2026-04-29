import json
import os

# Load the master file
with open('jarvis_master.json', 'r', encoding='utf-8') as f:
    workflows = json.load(f)

# Create a clean folder
os.makedirs('Jarvis_Workflows', exist_ok=True)

# Save each one individually
for wf in workflows:
    # Use the workflow name for the filename, scrubbed of bad characters
    clean_name = "".join([c for c in wf['name'] if c.isalnum() or c in (' ', '_')]).rstrip()
    filename = f"Jarvis_Workflows/{clean_name}.json"
    
    with open(filename, 'w') as f:
        json.dump(wf, f, indent=4)
        print(f"Exported: {filename}")