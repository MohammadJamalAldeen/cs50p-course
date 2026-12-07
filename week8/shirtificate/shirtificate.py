from fpdf import FPDF
from fpdf.enums import Align

name = input("Name: ")

pdf = FPDF(orientation="P", unit="mm", format="A4")
pdf.set_auto_page_break(False)
pdf.add_page()

pdf.set_font("helvetica", style="B", size=40)
pdf.cell(w=0, h=20, text="CS50 Shirtificate", align="C")

pdf.image("shirtificate.png", x=Align.C, y=40, w=190)

pdf.set_font("helvetica", style="B", size=30)
pdf.set_text_color(255, 255, 255)
pdf.set_y(110)
pdf.cell(w=0, h=10, text=f"{name} took CS50", align="C")

pdf.output("shirtificate.pdf")
