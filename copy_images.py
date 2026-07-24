import shutil
import os

user_home = os.environ.get("USERPROFILE", r"C:\Users\user")
dest_dir = r"d:\vibe x\blog\public\images"

os.makedirs(dest_dir, exist_ok=True)

files = [
    (
        os.path.join(user_home, ".gemini", "antigravity-ide", "brain", "f6c1e9e1-a1bd-449b-8cb3-dbfde3f0adc1", "idle_computing_cover_1784726206816.png"),
        "idle-computing-cover.png"
    ),
    (
        os.path.join(user_home, ".gemini", "antigravity-ide", "brain", "4abd4600-4338-46ee-ab26-832444c6adfa", "media__1784868818377.jpg"),
        "fah-web.png"
    ),
    (
        os.path.join(user_home, ".gemini", "antigravity-ide", "brain", "4abd4600-4338-46ee-ab26-832444c6adfa", "media__1784868279434.png"),
        "boinc-manager.png"
    )
]

for src, dst_name in files:
    dst_path = os.path.join(dest_dir, dst_name)
    if os.path.exists(src):
        shutil.copy2(src, dst_path)
        print(f"✅ Successfully copied {dst_name}")
    else:
        print(f"❌ File not found: {src}")
