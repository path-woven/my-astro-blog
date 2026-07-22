import os
import urllib.request

def download_images():
    img_dir = r"d:\vibe x\blog\public\images"
    os.makedirs(img_dir, exist_ok=True)
    
    images = {
        "archiveteam-warrior-settings.png": "https://wiki.archiveteam.org/images/9/99/Warrior-vm-screenshot.png",
        "archivebox-dashboard.png": "https://github.com/ArchiveBox/ArchiveBox/assets/511499/e8e0b6f8-8fdf-4b7f-8124-c10d8699bdb2",
        "pywb-replay.png": "https://raw.githubusercontent.com/webrecorder/pywb/main/docs/manual/images/vue-cal.png",
        "kiwix-reader.png": "https://lh3.googleusercontent.com/16O8GjrT1i2j5PUuIvxdTalswr8YrMav8-IWOU9LbxA2ORLKs_tLlwXZd9MxXQfIZBik2yTf6sleAgQ29WnJsDAn1w=s1280-w1280-h800",
        "zimfarm-dashboard.png": "https://raw.githubusercontent.com/openzim/zimfarm/master/frontend/public/favicon.ico" # placeholder for now
    }
    
    for name, url in images.items():
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response, open(os.path.join(img_dir, name), 'wb') as out_file:
                out_file.write(response.read())
            print(f"Downloaded {name}")
        except Exception as e:
            print(f"Failed to download {name}: {e}")

if __name__ == '__main__':
    download_images()
