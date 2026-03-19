import streamlit as st

from PIL import Image

st.set_page_config(
    page_title="AI File Converter Pro",
    page_icon="📁",
    layout="wide"
)

def main():
    st.title("FileWise Converter")
    #st.write("Upload your file here")

if __name__ == "__main__":
    main()

col1, col2 = st.columns([1, 4])

with col1:
    st.image("logo.png", width=100)

with col2:
    st.markdown("<h2 style='margin-top:10px;'>FileWise Converter</h2>", unsafe_allow_html=True)


from utils.pdf_to_image import pdf_to_images
from utils.image_to_pdf import images_to_pdf



# 🎨 Custom Dark UI + Drag Area
st.markdown("""
<style>

/* 🔥 Force full dark background */
.stApp {
    background-color: #0D1117;
    color: white;
}

/* 🎯 Title */
h1 {
    text-align: center;
    font-size: 40px;
}

/* 📦 Upload Box */
.upload-box {
    border: 2px dashed #444;
    padding: 40px;
    border-radius: 15px;
    text-align: center;
    background-color: #161B22;
    margin-bottom: 20px;
}

/* 🚀 FIXED BUTTON STYLE (IMPORTANT SELECTOR) */
div.stButton > button {
    width: 100%;
    height: 60px;
    font-size: 18px;
    font-weight: bold;
    background-color: #2EA043;
    color: white;
    border-radius: 12px;
    border: none;
}

/* 🔥 Hover effect */
div.stButton > button:hover {
    background-color: #238636;
    transform: scale(1.02);
}

/* 📥 Download button */
div.stDownloadButton > button {
    width: 100%;
    height: 45px;
    background-color: #21262D;
    color: #58A6FF;
    border-radius: 10px;
}

/* 📂 File uploader fix */
section[data-testid="stFileUploader"] {
    background-color: #161B22;
    padding: 20px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# Title
#st.markdown("<h1>🚀 Smart File Converter Pro</h1>", unsafe_allow_html=True)
#st.markdown("<p>Convert files instantly with clean UI</p>", unsafe_allow_html=True)

# Select Option
option = st.selectbox(
    "Choose Conversion Type",
    ["PDF to JPG", "PDF to PNG", "Image to PDF"]
)

# Upload Logic
if option in ["PDF to JPG", "PDF to PNG"]:
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"], label_visibility="collapsed")

    if uploaded_file:
        st.success("✅ File Uploaded Successfully")

        fmt = "JPEG" if option == "PDF to JPG" else "PNG"

        if st.button("🚀 Convert Now"):
            with st.spinner("Converting..."):
                images = pdf_to_images(uploaded_file, fmt)

            st.success("✅ Conversion Done!")

            for img_path in images:
                with open(img_path, "rb") as f:
                    st.download_button(
                        label=f"⬇ Download {img_path}",
                        data=f,
                        file_name=img_path
                    )

elif option == "Image to PDF":
    uploaded_files = st.file_uploader(
        "Upload Images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True,
        label_visibility="collapsed"
    )

    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} Files Uploaded")

        if st.button("🚀 Convert to PDF"):
            with st.spinner("Creating PDF..."):
                pdf_path = images_to_pdf(uploaded_files)

            st.success("✅ PDF Ready!")

            with open(pdf_path, "rb") as f:
                st.download_button(
                    label="⬇ Download PDF",
                    data=f,
                    file_name="output.pdf"
                )