import os
import shutil
from pathlib import Path

ROOT = Path(r"D:\rl")

# 1. Move chapter-specific notebooks
for i in range(1, 18):
    chapter_folder = ROOT / f"chapter_{i:02d}"
    src_notes = ROOT / "notebooks" / f"chapter_{i:02d}"
    if not src_notes.exists():
        continue
    for npy in src_notes.glob("*.ipynb"):
        dst = chapter_folder / npy.name
        print(f"Moving {npy} -> {dst}")
        shutil.move(str(npy), str(dst))

# 2. Move environment notebooks
env_src = ROOT / "notebooks" / "environments"
dst_env = ROOT / "rl_envs"
if env_src.exists():
    for npy in env_src.glob("*.ipynb"):
        dst = dst_env / npy.name
        print(f"Moving {npy} -> {dst}")
        shutil.move(str(npy), str(dst))

# 3. Cleanup empty chapter subfolders in notebooks
for i in range(1, 18):
    chapter_src = ROOT / "notebooks" / f"chapter_{i:02d}"
    if chapter_src.exists() and not any(chapter_src.iterdir()):
        print(f"Removing empty {chapter_src}")
        chapter_src.rmdir()

# 4. Remove environments folder if empty
if env_src.exists() and not any(env_src.iterdir()):
    print(f"Removing empty {env_src}")
    env_src.rmdir()

print("\nDone. Verification:")
# List new locations
print("\nChapter notebooks:")
for i in range(1, 18):
    chapter = ROOT / f"chapter_{i:02d}"
    ipy = list(chapter.glob("*.ipynb"))
    print(f"  chapter_{i:02d}: {ipy}")

print("\nrl_envs notebooks:")
for npy in sorted(ROOT.rl_envs.glob("*.ipynb") if hasattr(ROOT.rl_envs, 'glob') else []):
    print(f"  {npy.name}")
