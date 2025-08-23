# backend.py

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import StreamingResponse
from ultralytics import YOLO
import cv2
import numpy as np
import io

# Initialize the FastAPI app
app = FastAPI(title="YOLOv8 Insect Detection API")

# Load the trained YOLOv8 model
# This is done once when the server starts, for efficiency
model = YOLO('Models/best.pt')

@app.post("/detect/")
async def detect_insects(file: UploadFile = File(...)):
    """
    Receives an image file, performs insect detection, and returns the
    image with bounding boxes drawn on it.
    """
    # Read the contents of the uploaded file into memory
    contents = await file.read()
    
    # Convert the image bytes to a NumPy array
    np_array = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(np_array, cv2.IMREAD_COLOR)
    
    # Run the YOLO model on the image
    results = model.predict(source=image)
    
    # Get the image with the bounding boxes plotted on it
    result_image_array = results[0].plot() 
    
    # Encode the resulting image array to a JPEG format in memory
    _, encoded_image = cv2.imencode(".jpg", result_image_array)
    
    # Create a byte stream from the encoded image
    image_stream = io.BytesIO(encoded_image.tobytes())
    
    # Return the image as a streaming response
    return StreamingResponse(content=image_stream, media_type="image/jpeg")