from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

pdf = canvas.Canvas("questionnaire.pdf", pagesize=A4)
pdf.setFont("Helvetica-Bold", 18)
pdf.drawString(200, 800, "QUESTIONNAIRE")

pdf.setFont("Helvetica", 12)
y = 750

fields = [
    "First name:",
    "Second name:",
    "Birthday:",
    "Email:",
    "Phone number:",
    "Address:"
]

answers = {}
for field in fields:
    user_input = input(f"{field} ")
    answers[field] = user_input

for field in fields:
    pdf.drawString(100, y, field)
    pdf.drawString(220, y, answers[field])
    y -= 40

pdf.save()
print("questionnaire.pdf created!")
