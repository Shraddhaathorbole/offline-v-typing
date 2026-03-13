from docx import Document
from reportlab.pdfgen import canvas


def save_txt(text, path):

    with open(path, "w") as f:
        f.write(text)


def export_docx(text, path):

    doc = Document()
    doc.add_paragraph(text)
    doc.save(path)


def export_pdf(text, path):

    c = canvas.Canvas(path)

    y = 800

    for line in text.split("\n"):
        c.drawString(50, y, line)
        y -= 20

    c.save()