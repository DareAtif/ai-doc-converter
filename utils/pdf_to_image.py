from pdf2image import convert_from_bytes

def pdf_to_images(pdf_file, fmt="PNG"):
    images = convert_from_bytes(pdf_file.read(),poppler_path=r"D:\poppler(latest)\Library\bin")
    
    output_files = []
    
    for i, img in enumerate(images):
        file_name = f"page_{i}.{fmt.lower()}"
        img.save(file_name, fmt)
        output_files.append(file_name)
        
    return output_files