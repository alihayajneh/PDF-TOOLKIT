from pypdf import PdfWriter, PdfReader
from PIL import Image
import fitz  # PyMuPDF
import os

# --- EXISTING FEATURES ---

def merge_pdfs(file_paths, output_path):
    merger = PdfWriter()
    for path in file_paths:
        merger.append(path)
    with open(output_path, "wb") as out_pos:
        merger.write(out_pos)
    merger.close()

def split_pdf(input_path, output_path, pages_list):
    reader = PdfReader(input_path)
    writer = PdfWriter()
    for p in pages_list:
        writer.add_page(reader.pages[p])
    with open(output_path, "wb") as out_pos:
        writer.write(out_pos)

def images_to_pdf(image_paths, output_path):
    if not image_paths:
        raise ValueError("No images provided.")
    images = []
    for path in image_paths:
        img = Image.open(path)
        if img.mode != "RGB":
            img = img.convert("RGB")
        images.append(img)
    images[0].save(output_path, save_all=True, append_images=images[1:])

# --- NEW FEATURES ---

def encrypt_pdf(input_path, output_path, password):
    reader = PdfReader(input_path)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    writer.encrypt(password)
    with open(output_path, "wb") as f:
        writer.write(f)

def decrypt_pdf(input_path, output_path, password):
    reader = PdfReader(input_path)
    if reader.is_encrypted:
        success = reader.decrypt(password)
        if not success:
            raise ValueError("Incorrect password.")
            
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)
    with open(output_path, "wb") as f:
        writer.write(f)

def pdf_to_images(input_path, output_dir):
    doc = fitz.open(input_path)
    base_name = os.path.splitext(os.path.basename(input_path))[0]
    for i in range(len(doc)):
        page = doc.load_page(i)
        pix = page.get_pixmap(matrix=fitz.Matrix(2.0, 2.0)) # Higher resolution
        out_path = os.path.join(output_dir, f"{base_name}_page_{i+1}.png")
        pix.save(out_path)
    doc.close()

def extract_text(input_path, output_txt_path):
    doc = fitz.open(input_path)
    text = ""
    for i in range(len(doc)):
        text += doc.load_page(i).get_text()
    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(text)
    doc.close()

def extract_images(input_path, output_dir):
    doc = fitz.open(input_path)
    img_count = 0
    for i in range(len(doc)):
        page = doc.load_page(i)
        image_list = page.get_images()
        for img_info in image_list:
            xref = img_info[0]
            base_img = doc.extract_image(xref)
            img_bytes = base_img["image"]
            ext = base_img["ext"]
            img_path = os.path.join(output_dir, f"extracted_img_{img_count}.{ext}")
            with open(img_path, "wb") as f:
                f.write(img_bytes)
            img_count += 1
    doc.close()
    return img_count

def compress_pdf(input_path, output_path):
    doc = fitz.open(input_path)
    doc.save(output_path, garbage=4, deflate=True)
    doc.close()

def watermark_pdf(input_path, output_path, watermark_text):
    doc = fitz.open(input_path)
    font_size = 60
    for i in range(len(doc)):
        page = doc.load_page(i)
        rect = page.rect
        # Calculate text width to center it
        text_len = fitz.get_text_length(watermark_text, fontsize=font_size)
        # Center point: (width - text_width)/2, (height + font_height)/2
        x = (rect.width - text_len) / 2
        y = (rect.height + font_size) / 2
        p = fitz.Point(x, y)
        
        # Insert text at the center
        # Using a lighter red (transparency-like effect)
        page.insert_text(p, watermark_text, fontsize=font_size, color=(0.9, 0.5, 0.5), rotate=0)
    doc.save(output_path)
    doc.close()

def rotate_pages(input_path, output_path, page_indices, rotation_angle):
    """
    Rotates specific pages using pypdf (more reliable than PyMuPDF set_rotation).
    rotation_angle: 90 (right) or -90 / 270 (left), or 180.
    """
    reader = PdfReader(input_path)
    writer = PdfWriter()
    # Normalize angle to 90/180/270
    norm = rotation_angle % 360
    for i, page in enumerate(reader.pages):
        if i in page_indices:
            page.rotate(norm)
        writer.add_page(page)
    with open(output_path, "wb") as f:
        writer.write(f)

def read_metadata(input_path):
    doc = fitz.open(input_path)
    meta = doc.metadata
    doc.close()
    return meta

def write_metadata(input_path, output_path, metadata_dict):
    doc = fitz.open(input_path)
    doc.set_metadata(metadata_dict)
    doc.save(output_path)
    doc.close()
