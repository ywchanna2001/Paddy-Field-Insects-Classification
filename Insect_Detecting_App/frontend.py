# frontend.py

import streamlit as st
import requests
from PIL import Image
import io

# --- Configuration ---
FASTAPI_URL = "http://127.0.0.1:8000/detect/"

# --- Streamlit App ---

st.set_page_config(layout="wide", page_title="Paddy Field Insect Detector")

st.title("🌾 Paddy Field Insect Detector")
st.write("Upload an image and the YOLOv8 model will detect insects present in it.")
st.write("This app uses a FastAPI backend for the model inference.")

# Create a file uploader widget
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display columns for side-by-side view
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Image")
        st.image(uploaded_file, use_column_width=True)

    # When the file is uploaded, send it to the FastAPI backend
    with st.spinner('Running detection...'):
        # Prepare the file to be sent in the request
        files = {'file': uploaded_file.getvalue()}
        
        try:
            # Send the POST request to the backend
            response = requests.post(FASTAPI_URL, files=files)
            
            if response.status_code == 200:
                # If successful, get the image from the response
                result_image = Image.open(io.BytesIO(response.content))
                
                with col2:
                    st.subheader("Detection Results")
                    st.image(result_image, use_column_width=True)
            else:
                st.error(f"Error from server: {response.status_code} - {response.text}")

        except requests.exceptions.RequestException as e:
            st.error(f"Could not connect to the backend: {e}")
            st.error("Please make sure the FastAPI backend server is running.")