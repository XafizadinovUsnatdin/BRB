from paddleocr import PaddleOCR
from pathlib import Path

input_dir = Path("book_pages")
output_file = Path("kitob_ocr.txt")

ocr = PaddleOCR(
    lang="en",
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False
)

image_exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

with output_file.open("w", encoding="utf-8") as f:
    for img_path in sorted(input_dir.iterdir()):
        if img_path.suffix.lower() in image_exts:
            f.write(f"\n\n===== {img_path.name} =====\n")
            results = ocr.predict(str(img_path))

            for page_res in results:
                # chiqish formati versiyaga qarab farq qilishi mumkin
                # shuning uchun oddiy print bilan ham tekshirib ko‘ring
                f.write(str(page_res) + "\n")

print("Tayyor:", output_file)
