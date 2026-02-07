import json

notebook_path = "final_language_model.ipynb"

with open(notebook_path, 'r') as f:
    nb = json.load(f)

# The target cell ID from our previous inspection is "6eafcbb2-2f7e-479c-8f48-19618ee78e29"
target_cell_id = "6eafcbb2-2f7e-479c-8f48-19618ee78e29"

new_source = [
    "# Neural Language Model Project\n",
    "\n",
    "## Neural Network Training and Evaluation\n",
    "    \n",
    "    This notebook trains a neural language model using PyTorch and evaluates its perplexity."
]

found = False
for cell in nb['cells']:
    if cell.get('id') == target_cell_id:
        cell['source'] = new_source
        found = True
        break

if found:
    with open(notebook_path, 'w') as f:
        json.dump(nb, f, indent=1)
    print("Notebook anonymized successfully.")
else:
    print(f"Error: Target cell {target_cell_id} not found.")
