from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_interview_report(interview, answers, filename):
    """
    Generates Interview Report PDF
    """

    styles = getSampleStyleSheet()

    pdf = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("<b>AI Interview Report</b>", styles["Title"]))

    story.append(
        Paragraph(
            f"<b>Interview ID:</b> {interview.id}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>Status:</b> {interview.status}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>Overall Score:</b> {interview.overall_score}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>HR Score:</b> {interview.hr_score}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>Technical Score:</b> {interview.technical_score}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph(
            f"<b>Coding Score:</b> {interview.coding_score}",
            styles["Normal"],
        )
    )

    story.append(
        Paragraph("<br/><b>Interview Answers</b>", styles["Heading2"])
    )

    for i, ans in enumerate(answers, start=1):

        story.append(
            Paragraph(
                f"<b>Question {i}</b><br/>{ans.question}",
                styles["Heading3"],
            )
        )

        story.append(
            Paragraph(
                f"<b>Answer:</b><br/>{ans.answer}",
                styles["Normal"],
            )
        )

        story.append(
            Paragraph(
                f"<b>AI Feedback:</b><br/>{ans.feedback}",
                styles["Normal"],
            )
        )

        story.append(
            Paragraph(
                f"<b>Score:</b> {ans.score}/10",
                styles["Normal"],
            )
        )

        story.append(Paragraph("<br/>", styles["Normal"]))

    pdf.build(story)