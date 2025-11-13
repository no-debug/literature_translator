import fitz  # PyMuPDF
import json
from pathlib import Path

def extract_pdf_structure(pdf_path, output_json):
    doc = fitz.open(pdf_path)
    results = []

    for page_index, page in enumerate(doc):
        page_dict = {"page": page_index + 1, "blocks": []}

        # 提取文字块
        text_blocks = page.get_text("blocks")
        for block in text_blocks:
            x0, y0, x1, y1, text, block_no = block
            page_dict["blocks"].append({
                "type": "text",
                "bbox": [x0, y0, x1, y1],
                "content": text.strip()
            })

        # 提取图片
        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            image_filename = f"page{page_index+1}_img{img_index+1}.{image_ext}"

            img_path = Path(output_json).parent / image_filename
            with open(img_path, "wb") as f:
                f.write(image_bytes)

            page_dict["blocks"].append({
                "type": "image",
                "bbox": [0, 0, base_image["width"], base_image["height"]],
                "image_path": image_filename
            })

        results.append(page_dict)

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"✅ 提取完成：{output_json}")