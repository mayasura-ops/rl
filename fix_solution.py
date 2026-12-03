import re

with open(r'D:\rl\chapter_13\solution.py', 'r') as f:
    content = f.read()

# Remove the GaussianPolicy module-level demo code
# Pattern: gp = GaussianPolicy(n_states=1, alpha=0.01, seed=SEED) followed by demo code
old_pattern = r'''gp = GaussianPolicy\(n_states=1, alpha=0.01, seed=SEED\)

a_sample = gp\.sample\(0\)

print\("sampled action %.3f, log-prob %.4f" % \(a_sample, gp\.log_prob\(0, a_sample\)\)\)

gp\.update\(0, a_sample, advantage=1\.0\)


print\("after positive advantage: mu = %.4f, log_sigma = %.4f" % \(gp\.mu\[0\], gp\.log_sigma\[0\]\)\)


assert np\.isfinite\(gp\.log_prob\(0, a_sample\)\)


assert np\.isfinite\(gp\.mu\)\.all\(\) and np\.isfinite\(gp\.log_sigma\)\.all\(\)\)

'''

new_pattern = r''

if re.search(old_pattern, content, re.DOTALL):
    content = re.sub(old_pattern, new_pattern, content)
    with open(r'D:\rl\chapter_13\solution.py', 'w') as f:
        f.write(content)
    print("solution.py fixed successfully")
else:
    print("Pattern not found, trying alternative...")
    # Alternative: just remove lines containing GaussianPolicy(n_states
    if 'GaussianPolicy(n_states=1' in content:
        # Remove from the gp line to the next main section
        idx = content.find('gp = GaussianPolicy(n_states=1, alpha=0.01, seed=SEED)')
        if idx >= 0:
            # Find next 'if __name__' or end of relevant section
            idx2 = content.find('\nif __name__', idx)
            if idx2 >= 0:
                content = content[:idx] + content[idx2:]
                with open(r'D:\rl\chapter_13\solution.py', 'w') as f:
                    f.write(content)
                print("solution.py fixed (alternative 2)")
            else:
                # Just remove the problematic lines
                lines = content.split('\n')
                new_lines = []
                skip = False
                for line in lines:
                    if 'gp = GaussianPolicy(n_states=1, alpha=0.01, seed=SEED)' in line:
                        skip = True
                        continue
                    if skip:
                        if line.strip() == '' and not new_lines:
                            # Keep one blank line
                            new_lines.append(line)
                            skip = False
                        elif 'a_sample' in line or 'print(' in line or 'gp.update' in line or 'assert np.isfinite' in line:
                            continue
                        else:
                            new_lines.append(line)
                    else:
                        new_lines.append(line)
                content = '\n'.join(new_lines)
                with open(r'D:\rl\chapter_13\solution.py', 'w') as f:
                    f.write(content)
                print("solution.py fixed (alternative 3)")
    else:
        print("Could not fix solution.py")