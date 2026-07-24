const fs = require('fs');
const path = require('path');

const userHome = process.env.USERPROFILE || 'C:\\Users\\user';
const targetDir = path.join(__dirname, 'public', 'images');

if (!fs.existsSync(targetDir)) {
  fs.mkdirSync(targetDir, { recursive: true });
}

const files = [
  {
    src: path.join(userHome, '.gemini', 'antigravity-ide', 'brain', 'f6c1e9e1-a1bd-449b-8cb3-dbfde3f0adc1', 'idle_computing_cover_1784726206816.png'),
    dest: 'idle-computing-cover.png'
  },
  {
    src: path.join(userHome, '.gemini', 'antigravity-ide', 'brain', '4abd4600-4338-46ee-ab26-832444c6adfa', 'media__1784868818377.jpg'),
    dest: 'fah-web.png'
  },
  {
    src: path.join(userHome, '.gemini', 'antigravity-ide', 'brain', '4abd4600-4338-46ee-ab26-832444c6adfa', 'media__1784868279434.png'),
    dest: 'boinc-manager.png'
  }
];

files.forEach(({ src, dest }) => {
  const destPath = path.join(targetDir, dest);
  if (fs.existsSync(src)) {
    fs.copyFileSync(src, destPath);
    console.log(`Successfully copied ${src} -> ${destPath}`);
  } else {
    console.error(`Source not found: ${src}`);
  }
});
