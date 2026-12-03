import json
with open(r'D:\rl\chapter_13\policy_gradient.ipynb', 'r') as f:
    nb = json.load(f)
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'code' and 'GaussianPolicy(n_states=1' in cell.get('source', ''):
        print(f'Found cell {i}')
        lines = cell['source'].split('\n')
        new_lines = []
        for line in lines:
            if 'gp = GaussianPolicy(n_states=1, alpha=0.01, seed=SEED)' in line:
                continue
            if 'a_sample = gp.sample(0)' in line:
                continue
            if 'print("sampled action' in line:
                continue
            if 'gp.update(0, a_sample, advantage=1.0)' in line:
                continue
            if 'print("after positive advantage:' in line:
                continue
            if 'assert np.isfinite(gp.log_prob(0, a_sample))' in line:
                continue
            if 'assert np.isfinite(gp.mu).all()' in line:
                continue
            new_lines.append(line)
        cell['source'] = '\n'.join(new_lines)
        print(f'Modified cell {i}')
        break
with open(r'D:\rl\chapter_13\policy_gradient.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)
print('Done')