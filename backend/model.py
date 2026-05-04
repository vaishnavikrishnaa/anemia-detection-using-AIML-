import torch
import torch.nn as nn
from torchvision import models, transforms
import cv2
import numpy as np
import os

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# Load model
model = models.mobilenet_v2(weights=None)
model.classifier[1] = nn.Linear(model.last_channel, 2)
model.load_state_dict(torch.load("weights.pth", map_location=DEVICE))
model.to(DEVICE)
model.eval()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],
                         [0.229, 0.224, 0.225]),
])


def predict_image(pil_img):
    x = transform(pil_img).unsqueeze(0).to(DEVICE)
    with torch.no_grad():
        out = model(x)
        probs = torch.softmax(out, dim=1)[0]
    return probs[0].item(), probs[1].item()


# ✅ SINGLE CLEAN GRADCAM
def generate_gradcam(pil_img):
    x = transform(pil_img).unsqueeze(0).to(DEVICE)

    target_layer = model.features[-1]

    gradients = []
    activations = []

    def forward_hook(module, input, output):
        activations.append(output.detach())

    def backward_hook(module, grad_in, grad_out):
        gradients.append(grad_out[0].detach())

    handle_f = target_layer.register_forward_hook(forward_hook)
    handle_b = target_layer.register_full_backward_hook(backward_hook)

    out = model(x)
    class_idx = out.argmax()

    model.zero_grad()
    out[0, class_idx].backward()

    grad = gradients[0][0].cpu().numpy()
    act = activations[0][0].cpu().numpy()

    weights = np.mean(grad, axis=(1, 2))

    cam = np.zeros(act.shape[1:], dtype=np.float32)
    for i, w in enumerate(weights):
        cam += w * act[i]

    cam = np.maximum(cam, 0)
    cam = cv2.resize(cam, (224, 224))

    if cam.max() != 0:
        cam = cam / cam.max()

    handle_f.remove()
    handle_b.remove()

    return cam


# ✅ SAVE IN CORRECT FOLDER
def save_gradcam_image(pil_img, cam):
    os.makedirs("heatmaps", exist_ok=True)

    img = np.array(pil_img.resize((224, 224)))
    heatmap = cv2.applyColorMap(np.uint8(255 * cam), cv2.COLORMAP_JET)

    overlay = heatmap * 0.4 + img

    path = "heatmaps/heatmap.jpg"
    cv2.imwrite(path, overlay)

    return path


# ✅ CLEAN FINAL PIPELINE
def predict_from_images(palm_img, eye_img, symptoms):
    eye_a, _ = predict_image(eye_img)

    final = eye_a

    if final > 0.55:
        risk = "High"
    elif final > 0.35:
        risk = "Medium"
    else:
        risk = "Low"

    cam = generate_gradcam(eye_img)
    heatmap_path = save_gradcam_image(eye_img, cam)

    explanation = [
        f"Eyelid anemia probability: {eye_a:.2f}",
        f"Final risk score: {final:.2f}",
        f"Symptoms: {', '.join(symptoms) if symptoms else 'None'}"
    ]

    return risk, final, explanation, heatmap_path