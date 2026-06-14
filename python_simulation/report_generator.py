from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def generate_pdf_report(summary, output_path="outputs/waste_report.pdf"):
    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()

    content = []

    title = Paragraph("Smart Waste Management Report", styles["Title"])
    content.append(title)
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"Generated: {datetime.now()}", styles["Normal"]))
    content.append(Spacer(1, 12))

    for key, value in summary.items():
        text = f"{key.replace('_', ' ').title()}: {value}"
        content.append(Paragraph(text, styles["Normal"]))
        content.append(Spacer(1, 8))

    doc.build(content)