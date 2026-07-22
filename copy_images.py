import shutil
import os

downloads = r"C:\Users\user\Downloads"
dest = r"d:\vibe x\blog\public\images"

files = {
    "Screenshot 2026-07-06 at 21-15-39 ArchiveTeam Warrior.png": "archiveteam-warrior-settings-real.png",
    "Screenshot 2026-07-06 at 21-50-03 ArchiveTeam Warrior.png": "archiveteam-warrior-working-real.png",
    "Screenshot 2026-07-07 at 23-08-18 Archived Sites.png": "archivebox-real.png",
    "Screenshot 2026-07-08 at 16-07-40 Zimfarm Pipeline.png": "zimfarm-real.png"
}

for src, dst in files.items():
    src_path = os.path.join(downloads, src)
    dst_path = os.path.join(dest, dst)
    try:
        shutil.copy2(src_path, dst_path)
        print(f"Copied {src} to {dst}")
    except Exception as e:
        print(f"Error copying {src}: {e}")
