from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_report(score, matched, missing, suggestions, questions):

    filename = "ATS_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("<b>AI Resume Analyzer Report</b>", styles['Title']))
    elements.append(Paragraph(f"<b>ATS Score:</b> {score}%", styles['BodyText']))

    elements.append(Paragraph("<br/><b>Matched Skills</b>", styles['Heading2']))
    for skill in matched:
        elements.append(Paragraph(skill, styles['BodyText']))

    elements.append(Paragraph("<br/><b>Missing Skills</b>", styles['Heading2']))
    for skill in missing:
        elements.append(Paragraph(skill, styles['BodyText']))

    elements.append(Paragraph("<br/><b>Resume Suggestions</b>", styles['Heading2']))
    for tip in suggestions:
        elements.append(Paragraph(tip, styles['BodyText']))

    elements.append(Paragraph("<br/><b>Interview Questions</b>", styles['Heading2']))
    for q in questions:
        elements.append(Paragraph(q, styles['BodyText']))

    doc.build(elements)

    return filename