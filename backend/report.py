# backend/report.py

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
import os
from datetime import datetime


def generate_pdf_report(risk, confidence, symptoms, explanation, heatmap_path):
    filename = f"report_{datetime.now().timestamp()}.pdf"
    filepath = os.path.join("reports", filename)

    os.makedirs("reports", exist_ok=True)

    doc = SimpleDocTemplate(filepath, pagesize=A4)
    styles = getSampleStyleSheet()

    content = []

    # Title
    content.append(Paragraph("AI Anemia Detection Report", styles["Title"]))
    content.append(Spacer(1, 20))

    # Summary Table
    table_data = [
        ["Risk Level", risk],
        ["Confidence", f"{confidence}%"],
        ["Symptoms", ", ".join(symptoms) if symptoms else "None"],
        ["Date", datetime.now().strftime("%Y-%m-%d %H:%M")]
    ]

    table = Table(table_data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 1, colors.grey),
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
    ]))

    content.append(table)
    content.append(Spacer(1, 20))

    # Explanation
    content.append(Paragraph("Analysis:", styles["Heading2"]))
    for line in explanation:
        content.append(Paragraph(f"• {line}", styles["Normal"]))

    content.append(Spacer(1, 20))

    # Heatmap
    if os.path.exists(heatmap_path):
        content.append(Paragraph("AI Focus Area (Grad-CAM):", styles["Heading2"]))
        content.append(Spacer(1, 10))
        content.append(Image(heatmap_path, width=250, height=250))

    doc.build(content)

    return filepath