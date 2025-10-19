# interface/gui.py
import requests
import gradio as gr

API_URL = "http://inference:5000/predict"  # service name in Compose

def classify_image(img_path: str):
    # Send the uploaded file directly (no Pillow/NumPy conversion)
    with open(img_path, "rb") as f:
        files = {"file": ("image.jpg", f, "image/jpeg")}
        r = requests.post(API_URL, files=files, timeout=30)
    try:
        data = r.json()
        pred = data.get("prediction", "Error")
        conf = data.get("confidence")
        return f"{pred} ({conf:.3f})" if conf is not None else pred
    except Exception:
        # Show server error text to help debugging if API failed
        return f"Server error: {r.text[:200]}"

demo = gr.Interface(
    fn=classify_image,
    inputs=gr.Image(type="filepath", label="Upload an image"),
    outputs="text",
    title="ResNet18 Image Classifier"
)

demo.launch(server_name="0.0.0.0", server_port=7860)













