# OCR -> Uzbek book JSON

Bu papkada rasm/PDF sahifalarni OCR qilib, **kitob** ko'rinishida JSON chiqarish uchun skript bor.

## 1) Kirish (input) tuzilma

Variant A (1 ta kitob):

```
OCR/
  page_001.jpg
  page_002.jpg
```

Variant B (ko'p kitob):

```
OCR/
  Book_1/
    001.jpg
    002.jpg
  Book_2/
    001.png
    002.png
```

PDF variant:

```
OCR/
  book_1.pdf
  Book_2/
    book_2.pdf
```

## 2) Tesseract o'rnatish (Windows)

Skript `tesseract.exe` ni PATH dan yoki odatiy joylardan qidiradi.

### Variant A (tavsiya): Conda orqali

Conda bo'lsa, eng oson yo'l:

```powershell
conda create -y -n brb-ocr -c conda-forge python=3.13 tesseract
```

Keyin skriptni shu env ichidan ishlating:

```powershell
conda run -n brb-ocr python OCR/ocr_to_book_json.py --input OCR --output OCR/out --lang uzb
```

### Variant B: Windows installer orqali

Uzbek uchun Tesseract til fayli kerak:
- `uzb.traineddata` (lotin)
- agar kerak bo'lsa: `uzb_cyrl.traineddata` (kirill)

Til fayllari `tessdata/` ichida bo'lishi kerak.

PDF bilan ishlash uchun qo'shimcha kutubxona kerak:

```powershell
python -m pip install pymupdf
```

Yoki conda env ishlatayotgan bo'lsangiz:

```powershell
conda install -n brb-ocr -c conda-forge pymupdf
```

## 3) Ishlatish

OCR qilib JSON chiqarish:

```powershell
python OCR/ocr_to_book_json.py --input OCR --output OCR/out --lang uzb
```

### Engine: PaddleOCR (tesseractsiz)

Agar `tesseract` yoki `tessdata/*.traineddata` yo'q bo'lsa, `--engine paddleocr` ishlating:

```powershell
.\.venv\Scripts\python.exe OCR\ocr_to_book_json.py --engine paddleocr --input OCR\books\1771707798.pdf --output OCR\out --lang ru --max-pages 10 --no-words
```

### PaddleOCR (PDF -> JSON)

`OCR/full_pdf_ocr.py` PDF ni rasmlarga render qilib, PaddleOCR orqali sahifa-by-sahifa JSON chiqaradi:

```powershell
.\.venv\Scripts\python.exe OCR\full_pdf_ocr.py --pdf OCR\books\1771707798.pdf --out-dir OCR\out\paddleocr --profile safe
```

Output: `OCR/out/paddleocr/<book_id>_ocr.json` va `OCR/out/paddleocr/<book_id>_benchmark.json`.

### PaddleOCR GPU (conda `tf-gpu`)

Sizda GPU bo'lsa, Paddle'ning GPU build'i kerak. Masalan `tf-gpu` env (Python 3.8) ichida:

```powershell
conda activate tf-gpu
python -m pip install lmdb==1.4.1
python -m pip install OCR\_wheels\paddlepaddle_gpu-2.6.1.post120-cp38-cp38-win_amd64.whl
python -m pip install paddleocr==2.10.0 pymupdf
python -c "import paddle; print(paddle.__version__, paddle.device.is_compiled_with_cuda())"
```

Keyin:

```powershell
python OCR\full_pdf_ocr.py --pdf "OCR\books\1771707798.pdf" --out-dir OCR\out\paddleocr_gpu --device gpu --profile safe --max-pages 20
```

Eng sodda (hammasini o'zi qiladi, conda kerak):

```powershell
OCR\run_ocr.cmd
```

`run_ocr.cmd` default holatda JSONni kichikroq qilish uchun `--no-words` bilan ishga tushiradi.

Qo'shimcha tillar (masalan, aralash matn):

```powershell
python OCR/ocr_to_book_json.py --input OCR --output OCR/out --lang "uzb+rus+eng"
```

Bo'sh joylarni ko'proq saqlash (ba'zi skanlarda foydali):

```powershell
python OCR/ocr_to_book_json.py --input OCR --output OCR/out --extra-arg -c preserve_interword_spaces=1
```

Word-level bbox/conf ni JSON ga qo'shmaslik:

```powershell
python OCR/ocr_to_book_json.py --input OCR --output OCR/out --no-words
```

Tesseract yo'lini qo'lda berish:

```powershell
python OCR/ocr_to_book_json.py --tesseract "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

OCRsiz tekshirib ko'rish (skeleton JSON):

```powershell
python OCR/ocr_to_book_json.py --input OCR --output OCR/out --dry-run
```

PDF ni render rasmlarini saqlab qo'yish (debug uchun):

```powershell
python OCR/ocr_to_book_json.py --input OCR --output OCR/out --keep-pdf-renders
```

## 4) Natija (output)

`OCR/out/` ichida:
- har bir kitob uchun: `<book_id>.json`
- umumiy indeks: `books_index.json`
