from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(text, filename):

    pdf = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    for line in text.split("\n"):
        content.append(
            Paragraph(line, styles["BodyText"])
        )

    pdf.build(content)

    return filename