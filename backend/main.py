import os
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from typing import List
from PIL import Image
import io

# ✅ Database imports + init
from database import init_db, save_report, get_reports
init_db()

from report import generate_pdf_report
from model import predict_from_images  # we’ll add this next

# ✅ Create folders automatically
os.makedirs("reports", exist_ok=True)
os.makedirs("heatmaps", exist_ok=True)

app = FastAPI()

# ✅ Mount static folders
app.mount("/heatmaps", StaticFiles(directory="heatmaps"), name="heatmaps")
app.mount("/reports", StaticFiles(directory="reports"), name="reports")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def read_image(upload: UploadFile):
    try:
        content = upload.file.read()
        img = Image.open(io.BytesIO(content)).convert("RGB")
        return img
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file")


@app.post("/predict")
async def predict(
    palm: UploadFile = File(...),
    eye: UploadFile = File(...),
    symptoms: List[str] = Form([])
):
    # basic type check
    if palm.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Palm must be JPG/PNG")

    if eye.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Eyelid must be JPG/PNG")

    palm_img = read_image(palm)
    eye_img = read_image(eye)

    try:
        risk, conf, explanation, heatmap = predict_from_images(
            palm_img, eye_img, symptoms
        )

        pdf_path = generate_pdf_report(
            risk,
            round(conf * 100, 2),
            symptoms,
            explanation,
            heatmap
        )

        # ✅ SAVE TO DATABASE
        save_report(
            risk,
            round(conf * 100, 2),
            symptoms,
            explanation,
            heatmap,
            pdf_path
        )

        return {
            "risk": risk,
            "confidence": round(conf * 100, 2),
            "explanation": explanation,
            "heatmap": f"http://127.0.0.1:8000/{heatmap}",
            "report": f"http://127.0.0.1:8000/{pdf_path}"
        }

    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# ✅ HISTORY API
@app.get("/history")
def history():
    data = get_reports()

    return [
        {
            "id": r[0],
            "risk": r[1],
            "confidence": r[2],
            "symptoms": r[3],
            "explanation": r[4],
            "heatmap": f"http://127.0.0.1:8000/{r[5]}",
            "report": f"http://127.0.0.1:8000/{r[6]}",
            "date": r[7],
        }
        for r in data
    ]