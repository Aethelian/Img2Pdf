import streamlit as st
from PIL import Image
import io

# Set up the web page title
st.set_page_config(page_title="Images to PDF Converter", layout="centered")

st.title("🖼️ Image to PDF Converter")
st.write("Upload your images and arrange them before converting to PDF.")

# Upload files
uploaded_files = st.file_uploader(
    "Choose Images",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:

    st.success(f"{len(uploaded_files)} image(s) uploaded successfully!")

    # Create filename list
    file_names = [file.name for file in uploaded_files]

    # Manual ordering
    st.subheader("📑 Arrange Image Order")

    ordered_names = st.multiselect(
        "Select images in the order you want:",
        options=file_names,
        default=file_names
    )

    # Validate all files selected
    if len(ordered_names) == len(file_names):

        # Reorder uploaded files
        ordered_files = []

        for name in ordered_names:
            for file in uploaded_files:
                if file.name == name:
                    ordered_files.append(file)

        image_list = []

        for uploaded_file in ordered_files:
            img = Image.open(uploaded_file).convert("RGB")
            image_list.append(img)

        # Generate PDF
        pdf_buffer = io.BytesIO()

        first_image = image_list[0]

        first_image.save(
            pdf_buffer,
            format="PDF",
            save_all=True,
            append_images=image_list[1:]
        )

        pdf_buffer.seek(0)

        output_name = st.text_input(
            "Enter PDF file name",
            value="combined_document"
        )
        output_name = output_name.strip().replace(" ", "_")

        st.download_button(
            label="📥 Download Combined PDF",
            data=pdf_buffer,
            file_name=f"{output_name}.pdf",
            mime="application/pdf"
        )

    else:
        st.warning("Please select all images in your preferred order.")
