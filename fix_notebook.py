import json
import os

notebook_path = r'c:/Users/parki/OneDrive/Escritorio/Cas-practic-conda/notebooks/CasPractic.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# Find the cell to split
target_id = "1b65b3c5"
target_index = -1

for i, cell in enumerate(nb['cells']):
    if cell.get('id') == target_id:
        target_index = i
        break

if target_index != -1:
    original_cell = nb['cells'][target_index]
    source = original_cell['source']
    
    # Split the source content
    # We know the split point is before "import pickle"
    split_index = -1
    for idx, line in enumerate(source):
        if line.strip().startswith('import pickle'):
            split_index = idx
            break
            
    if split_index != -1:
        # Part 1: Initial Markdown
        part1_source = source[:split_index]
        # Remove trailing newlines from part 1 just in case, but keep structure
        
        # Part 2: Code
        # The code part ends before "Una vegada emmagatzemat..."
        code_start = split_index
        code_end = -1
        for idx in range(code_start, len(source)):
            if source[idx].strip().startswith('Una vegada emmagatzemat'):
                code_end = idx
                break
        
        if code_end != -1:
            part2_code = source[code_start:code_end]
            part3_text = source[code_end:]
            
            # Construct new cells
            cell1 = {
                "cell_type": "markdown",
                "id": "1b65b3c5-fixed",
                "metadata": {},
                "source": part1_source
            }
            
            cell2 = {
                "cell_type": "code",
                "execution_count": None,
                "id": "generated-fix-code",
                "metadata": {},
                "outputs": [],
                "source": part2_code
            }
            
            cell3 = {
                "cell_type": "markdown",
                "id": "generated-fix-text",
                "metadata": {},
                "source": part3_text
            }
            
            # Replace the single cell with the three new ones
            nb['cells'][target_index] = cell1
            nb['cells'].insert(target_index + 1, cell2)
            nb['cells'].insert(target_index + 2, cell3)
            
            with open(notebook_path, 'w', encoding='utf-8') as f:
                json.dump(nb, f, indent=1)
            
            print("Notebook fixed successfully!")
        else:
            print("Could not find the end of the code block.")
    else:
        print("Could not find 'import pickle' in the target cell.")
else:
    print(f"Cell with id {target_id} not found.")
