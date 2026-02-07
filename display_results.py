import json

notebook_path = "final_language_model.ipynb"

with open(notebook_path, 'r') as f:
    nb = json.load(f)

def update_cell_source(cell_id, new_source_list):
    for cell in nb['cells']:
        if cell.get('id') == cell_id:
            cell['source'] = new_source_list
            print(f"Updated cell {cell_id}")
            return
    print(f"Cell {cell_id} not found!")

# ID: ceb8dd1f-eec8-48a7-80e7-a64383120bb7
# "## Here you'll run negative_log_probability_for_sequence on the elements of the lists sequences and sequences_shuffled."

comparison_source = [
    "total_neg_log_prob = 0\n",
    "count = 0\n",
    "for seq in sequences:\n",
    "    total_neg_log_prob += negative_log_probability_for_sequence(clf, embeddings, vocabulary, index_to_word, seq)\n",
    "    count += 1\n",
    "\n",
    "print(f\"Average negative log prob for original sequences: {total_neg_log_prob / count}\")\n",
    "\n",
    "total_neg_log_prob_shuffled = 0\n",
    "count_shuffled = 0\n",
    "for seq in sequences_shuffled:\n",
    "    total_neg_log_prob_shuffled += negative_log_probability_for_sequence(clf, embeddings, vocabulary, index_to_word, seq)\n",
    "    count_shuffled += 1\n",
    "\n",
    "print(f\"Average negative log prob for shuffled sequences: {total_neg_log_prob_shuffled / count_shuffled}\")"
]

update_cell_source("ceb8dd1f-eec8-48a7-80e7-a64383120bb7", comparison_source)

with open(notebook_path, 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook updated.")
