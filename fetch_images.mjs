import fs from 'fs';
import path from 'path';

const imagesDir = path.join(process.cwd(), 'public', 'images');
fs.mkdirSync(imagesDir, { recursive: true });

// Using the official Internet Archive logo for the ArchiveTeam setting image
const downloads = {
  'archiveteam-warrior-settings.png': [
    'https://archive.org/images/glogo.png', // Official Internet Archive Logo
    'https://upload.wikimedia.org/wikipedia/commons/8/80/Wikipedia-logo-v2.svg' // Fallback
  ]
};

async function downloadWithFetch(urls, dest) {
  for (const url of urls) {
    try {
      console.log(`  -> Fetching ${url}...`);
      const response = await fetch(url, {
        headers: {
          'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
          'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8'
        }
      });
      if (response.ok) {
        const arrayBuffer = await response.arrayBuffer();
        fs.writeFileSync(dest, Buffer.from(arrayBuffer));
        return true;
      }
    } catch (e) {}
  }
  return false;
}

async function run() {
  for (const [filename, urls] of Object.entries(downloads)) {
    const dest = path.join(imagesDir, filename);
    console.log(`Downloading ${filename}...`);
    const success = await downloadWithFetch(urls, dest);
    if (success) {
      console.log(`✅ Success! Saved ${filename}`);
    } else {
      console.log(`❌ Failed to download ${filename}`);
    }
  }
}

run();
