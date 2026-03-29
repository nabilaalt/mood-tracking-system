import json, ast

with open('data_preparation.ipynb', encoding='utf-8') as f:
    nb = json.load(f)

for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'code':
        source_lines = cell['source']
        filtered = []
        for line in source_lines:
            if line.strip().startswith('!') or line.strip().startswith('%'):
                filtered.append('')
            else:
                filtered.append(line)
        source = ''.join(filtered)
        try:
            ast.parse(source)
        except SyntaxError as e:
            print(f'Cell {i} syntax error: {e.msg} at line {e.lineno}')
            print('Source:')
            print(''.join(source_lines))
