from PIL import Image

def images_to_pdf(image_files):
    images = []

    for file in image_files:
        img = Image.open(file).convert("RGB")
        images.append(img)

    pdf_path = "output.pdf"
    images[0].save(pdf_path,save_all = True,append_image = images[1:])

    return pdf_path