import os
import shutil

# 1. 建立文章專屬的圖片資料夾（嚴格遵守全域規則）
dest_dir = r"d:\vibe x\blog\public\images\no-ai-slop"
os.makedirs(dest_dir, exist_ok=True)

# 2. 複製產生的高品質 AI 意境封面圖到專屬目錄中
cover_src = r"C:\Users\user\.gemini\antigravity-ide\brain\4abd4600-4338-46ee-ab26-832444c6adfa\no_ai_slop_cover_1785064266648.png"
cover_dest = os.path.join(dest_dir, "cover.png")

if os.path.exists(cover_src):
    shutil.copyfile(cover_src, cover_dest)
    print("✅ 成功複製 AI 封面圖至專屬目錄: /images/no-ai-slop/cover.png")
else:
    print("❌ 找不到來源封面圖，請檢查路徑:", cover_src)

# 3. 清理原本誤放在 src/content/ 根目錄下的舊草稿檔，保留 src/content/posts/ 中的正確上線檔
old_file = r"d:\vibe x\blog\src\content\no-ai-slop.md"
if os.path.exists(old_file):
    os.remove(old_file)
    print("✅ 成功清理 src/content/ 下的重複草稿檔，完成發佈準備！")
