# generate_kb.py
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph

def create_demo_pdf():
    """
    Generates a demo PDF knowledge base for 'Innovate Inc.'
    """
    if not os.path.exists("documents"):
        os.makedirs("documents")

    file_path = "documents/innovate_inc_kb.pdf"
    c = canvas.Canvas(file_path, pagesize=letter)
    width, height = letter
    styles = getSampleStyleSheet()
    style = styles["Normal"]
    
    content = [
        ("Innovate Inc. Company Knowledge Base", 750, styles["h1"]),
        ("Product: Quantum Drive", 720, styles["h2"]),
        ("""The Quantum Drive is a next-generation solid-state storage device. It features a 2 Terabyte capacity, read speeds of up to 10 GB/s, and write speeds of up to 8 GB/s. It is compatible with any motherboard that has a PCIe 5.0 slot. The retail price is $299.""", 700, style),
        ("Warranty: Quantum Drive", 650, styles["h2"]),
        ("""The Quantum Drive comes with a 5-year limited warranty. This warranty covers manufacturing defects and hardware failures under normal use. It does not cover accidental damage, data loss, or damage from overclocking.""", 630, style),
        ("Product: Photon Projector", 580, styles["h2"]),
        ("""The Photon Projector is a portable 4K laser projector. It offers a brightness of 3000 ANSI lumens, HDR10+ support, and has a built-in battery that lasts for 3 hours. It can be connected via HDMI, USB-C, or wirelessly through Wi-Fi 6. The price is $749.""", 560, style),
        ("Company Return Policy", 510, styles["h2"]),
        ("""Customers can return any product within 30 days of purchase for a full refund. The product must be in its original packaging with all accessories included. To initiate a return, customers must contact support to receive a Return Merchandise Authorization (RMA) number.""", 490, style),
        ("Customer Support Tiers", 440, styles["h2"]),
        ("""We offer two support tiers. Basic Support is included with all purchases and provides email support with a 48-hour response time. Premium Support costs $49 per year and offers 24/7 phone support, live chat, and a dedicated support agent.""", 420, style),
    ]

    for text, y_pos, text_style in content:
        p = Paragraph(text, text_style)
        p.wrapOn(c, width - 100, height)
        p.drawOn(c, 50, y_pos)

    c.save()
    print(f"✅ Successfully created demo knowledge base at '{file_path}'")

if __name__ == "__main__":
    create_demo_pdf()