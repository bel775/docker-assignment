FROM python:3.10-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# minimal libs that help Pillow/torchvision
RUN apt-get update && apt-get install -y --no-install-recommends \
    libglib2.0-0 libsm6 libxext6 libxrender1 wget curl ca-certificates \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Pre-download weights into the image
RUN python - <<'PY'
from torchvision import models
models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V2)
PY


# bring labels into the working dir so app.py can read them
RUN wget -O imagenet_classes.txt https://raw.githubusercontent.com/pytorch/hub/master/imagenet_classes.txt

COPY app.py .

EXPOSE 5000
CMD ["python", "app.py"]



