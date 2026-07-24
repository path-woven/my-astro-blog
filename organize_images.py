import os
import shutil

base_dir = r"d:\vibe x\blog\public\images"

# Post 1: digital-decay-and-web-archiving
digital_decay_dir = os.path.join(base_dir, "digital-decay-and-web-archiving")
os.makedirs(digital_decay_dir, exist_ok=True)
digital_decay_images = [
    "digital-decay-cover.png",
    "archiveteam-warrior-settings-real.png",
    "archiveteam-warrior-working-real.png",
    "archivebox-real.png",
    "pywb-replay.png",
    "kiwix-real.png",
    "zimfarm-real.png"
]

# Post 2: idle-computing
idle_computing_dir = os.path.join(base_dir, "idle-computing")
os.makedirs(idle_computing_dir, exist_ok=True)
idle_computing_images = [
    "idle-computing-cover.png",
    "fah-web.png",
    "boinc-manager.png"
]

def move_files(images, target_dir, folder_name):
    for img in images:
        src = os.path.join(base_dir, img)
        dst = os.path.join(target_dir, img)
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f"✅ Moved {img} to {folder_name}/")
        elif os.path.exists(dst):
            print(f"ℹ️ {img} is already in {folder_name}/")
        else:
            print(f"❌ Could not find {img} in public/images/")

print("Organizing images for 'digital-decay-and-web-archiving'...")
move_files(digital_decay_images, digital_decay_dir, "digital-decay-and-web-archiving")

print("\nOrganizing images for 'idle-computing'...")
move_files(idle_computing_images, idle_computing_dir, "idle-computing")

print("\n🎉 Image organization complete!")
