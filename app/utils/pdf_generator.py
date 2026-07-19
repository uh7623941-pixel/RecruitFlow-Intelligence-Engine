from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(filename, ai_analysis):

    pdf_name = f"{filename}.pdf"

    doc = SimpleDocTemplate(pdf_name, pagesize=letter)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>RecruitFlow Intelligence Engine</b>", styles["Title"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>Filename:</b> " + filename, styles["Normal"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph(ai_analysis.replace("\n", "<br/>"), styles["Normal"]))

    doc.build(story)

    return pdf_name