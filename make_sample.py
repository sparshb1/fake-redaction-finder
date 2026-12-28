"""Create sample.pdf: fake data with two fake redactions and one legitimate dark header."""
from reportlab.pdfgen import canvas

c = canvas.Canvas("sample.pdf", pagesize=(420, 260))
c.rect(30, 205, 360, 30, fill=1)
c.setFillColorRGB(1, 1, 1)
c.drawString(40, 215, "CONFIDENTIAL MEMO (all details are fictional)")
c.setFillColorRGB(0, 0, 0)
for y, label, secret in [(165, "Name:", "Jordan Example"), (130, "Account code:", "DEMO-4821-ZX")]:
    c.drawString(40, y, label)
    c.drawString(140, y, secret)
    c.rect(137, y - 5, 130, 18, fill=1)
c.drawString(40, 90, "Status: under review")
c.save()
