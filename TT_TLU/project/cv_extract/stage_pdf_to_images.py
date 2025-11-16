import fitz  # PyMuPDF
import os

def pdf_to_images(pdf_path, output_dir="temp_pdf_images"):
    """
    Chuyển file PDF thành các ảnh PNG.
    Mỗi trang PDF -> 1 ảnh.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    doc = fitz.open(pdf_path)
    image_paths = []

    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=200)
        img_name = f"{os.path.basename(pdf_path)}_page_{i+1}.png"
        img_path = os.path.join(output_dir, img_name)
        pix.save(img_path)
        image_paths.append(img_path)

    doc.close()
    return image_paths
