from flask import Flask, request, jsonify
from PIL import Image
import torch
from torchvision import models

app = Flask(__name__)

# Load pretrained ResNet50 model
weights = models.ResNet50_Weights.IMAGENET1K_V2
model = models.resnet50(weights=weights)
model.eval()

# Preprocessing + labels from weights metadata
preprocess = weights.transforms()
labels = weights.meta["categories"]

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "no file"}), 400

    img = Image.open(request.files["file"].stream).convert("RGB")
    x = preprocess(img).unsqueeze(0)

    with torch.no_grad():
        logits = model(x)[0]
        probs = torch.softmax(logits, dim=0)
        conf, idx = torch.max(probs, 0)

    return jsonify({
        "model": "ResNet50",
        "prediction": labels[idx.item()],
        "confidence": round(conf.item(), 4)
    })

@app.route("/")
def root():
    return jsonify({"status": "ok", "model": "ResNet50"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)











