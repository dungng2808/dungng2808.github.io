from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "nguyen-tuan-dung-portfolio.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

FONT_REGULAR = Path(r"C:\Windows\Fonts\segoeui.ttf")
FONT_BOLD = Path(r"C:\Windows\Fonts\segoeuib.ttf")
FONT_LIGHT = Path(r"C:\Windows\Fonts\segoeuil.ttf")
FONT_MONO = Path(r"C:\Windows\Fonts\consola.ttf")

pdfmetrics.registerFont(TTFont("Segoe", str(FONT_REGULAR)))
pdfmetrics.registerFont(TTFont("Segoe-Bold", str(FONT_BOLD)))
pdfmetrics.registerFont(TTFont("Segoe-Light", str(FONT_LIGHT)))
pdfmetrics.registerFont(TTFont("Consolas", str(FONT_MONO)))

PAGE_W, PAGE_H = A4
INK = colors.HexColor("#121316")
PAPER = colors.HexColor("#F2F0EA")
MUTED = colors.HexColor("#70736D")
LINE = colors.HexColor("#D2D0C8")
CYAN = colors.HexColor("#58D8DC")
LIME = colors.HexColor("#D6EF68")
ORANGE = colors.HexColor("#F6A05D")
VIOLET = colors.HexColor("#B9A7FF")
PALE_CYAN = colors.HexColor("#DCEBEC")
PALE_LIME = colors.HexColor("#E8EDD8")
PALE_VIOLET = colors.HexColor("#E7E2EE")
PALE_ORANGE = colors.HexColor("#F1E4D6")


def style(name, **kwargs):
    defaults = {
        "fontName": "Segoe",
        "textColor": INK,
        "leading": 14,
        "spaceAfter": 0,
    }
    defaults.update(kwargs)
    return ParagraphStyle(name, **defaults)


S = {
    "label": style("label", fontName="Consolas", fontSize=7.2, leading=10, textColor=MUTED, tracking=0.6),
    "label_light": style("label_light", fontName="Consolas", fontSize=7.2, leading=10, textColor=colors.HexColor("#9DA19A"), tracking=0.5),
    "name": style("name", fontName="Segoe-Bold", fontSize=44, leading=43, textColor=INK),
    "hero": style("hero", fontName="Segoe-Light", fontSize=17, leading=23, textColor=MUTED),
    "section": style("section", fontName="Segoe-Bold", fontSize=27, leading=28, textColor=INK),
    "section_small": style("section_small", fontName="Segoe-Bold", fontSize=18, leading=21, textColor=INK),
    "project_title": style("project_title", fontName="Segoe-Bold", fontSize=17, leading=20, textColor=INK),
    "project_summary": style("project_summary", fontSize=9.2, leading=13, textColor=MUTED),
    "body": style("body", fontSize=9.5, leading=14, textColor=INK),
    "body_muted": style("body_muted", fontSize=8.5, leading=12.5, textColor=MUTED),
    "small": style("small", fontSize=7.8, leading=10.5, textColor=MUTED),
    "small_ink": style("small_ink", fontSize=7.8, leading=10.5, textColor=INK),
    "contact": style("contact", fontName="Consolas", fontSize=8, leading=12, textColor=INK),
}


def P(text, style_name):
    return Paragraph(text, S[style_name])


def rule(width=100):
    return Table([[""]], colWidths=[width * mm], rowHeights=[0.5], style=TableStyle([("BACKGROUND", (0, 0), (-1, -1), LINE)]))


def chip(text, bg=colors.white, fg=MUTED):
    return Table([[Paragraph(text, style("chip", fontName="Consolas", fontSize=6.8, leading=9, textColor=fg))]], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.3, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))


def chips(values, bg=colors.white):
    return Table([[chip(value, bg) for value in values]], hAlign="LEFT", style=TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))


def project_card(number, title, semester, summary, role, stack, highlights, bg):
    bullets = "".join(f"<br/><font color='#70736D'>+ {item}</font>" for item in highlights)
    content = [
        P(f"{number} / {semester.upper()}", "label"),
        Spacer(1, 5),
        P(title, "project_title"),
        Spacer(1, 5),
        P(summary, "project_summary"),
        Spacer(1, 8),
        P(f"<b>Vai trò:</b> {role}", "small_ink"),
        Spacer(1, 8),
        chips(stack, bg=colors.white),
        Spacer(1, 8),
        P(f"<b>Điểm kỹ thuật</b>{bullets}", "small_ink"),
    ]
    table = Table([[content]], colWidths=[78 * mm], style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return table


def draw_page(c: canvas.Canvas, doc):
    c.saveState()
    c.setFillColor(PAPER)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Consolas", 7)
    c.drawString(18 * mm, PAGE_H - 13 * mm, "PORTFOLIO / BACKEND DEVELOPER")
    c.setFillColor(MUTED)
    c.drawRightString(PAGE_W - 18 * mm, PAGE_H - 13 * mm, "NGUYEN TUAN DUNG / 2026")
    c.setStrokeColor(LINE)
    c.setLineWidth(0.4)
    c.line(18 * mm, PAGE_H - 17 * mm, PAGE_W - 18 * mm, PAGE_H - 17 * mm)
    c.line(18 * mm, 15 * mm, PAGE_W - 18 * mm, 15 * mm)
    c.setFont("Consolas", 7)
    c.setFillColor(MUTED)
    c.drawString(18 * mm, 9 * mm, "BUILD SYSTEMS WITH INTENT")
    c.drawRightString(PAGE_W - 18 * mm, 9 * mm, f"0{doc.page} / 03")
    if doc.page == 1:
        c.setFillColor(CYAN)
        c.circle(PAGE_W - 31 * mm, PAGE_H - 33 * mm, 9 * mm, fill=1, stroke=0)
        c.setFillColor(INK)
        c.setFont("Segoe-Bold", 13)
        c.drawCentredString(PAGE_W - 31 * mm, PAGE_H - 35 * mm, "D")
    c.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=25 * mm,
        bottomMargin=23 * mm,
        title="Nguyễn Tuấn Dũng - Portfolio",
        author="Nguyễn Tuấn Dũng",
        subject="Backend Developer Portfolio",
    )
    story = []

    # Page 1: profile
    story += [Spacer(1, 22 * mm), P("NGUYỄN TUẤN DŨNG", "name"), Spacer(1, 7), P("Backend Developer / Software Engineering Student", "hero"), Spacer(1, 12), P("Xây hệ thống có lý do.", "section_small"), Spacer(1, 8), P("Portfolio chọn lọc các project tập trung vào backend, API, kiến trúc phần mềm và cách một hệ thống phục vụ nhiều client.", "body_muted"), Spacer(1, 14), rule(174), Spacer(1, 13)]

    metrics = Table([
        [P("05", "section_small"), P(".NET + C#", "section_small"), P("API + CLIENTS", "section_small")],
        [P("project được chọn", "label"), P("trọng tâm kỹ thuật", "label"), P("MVC / WPF / Web", "label")],
    ], colWidths=[55 * mm, 55 * mm, 55 * mm], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEAFTER", (0, 0), (1, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 13),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story += [metrics, Spacer(1, 21), P("MÌNH THEO ĐUỔI", "label"), Spacer(1, 7)]

    principles = Table([
        [P("01", "label"), P("API rõ ràng", "project_title"), P("Thiết kế contract và service để nghiệp vụ dễ hiểu, dễ mở rộng.", "small")],
        [P("02", "label"), P("Kiến trúc có chủ đích", "project_title"), P("Tách trách nhiệm giữa domain, application, infrastructure và client.", "small")],
        [P("03", "label"), P("Học từ project thật", "project_title"), P("Mỗi project là một mốc để hiểu sâu hơn về dữ liệu, quyền và vận hành.", "small")],
    ], colWidths=[15 * mm, 48 * mm, 105 * mm], style=TableStyle([
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    story += [principles, Spacer(1, 18), P("NĂNG LỰC CỐT LÕI", "label"), Spacer(1, 7), chips(["ASP.NET CORE", "C#", "EF CORE", "SQL SERVER", "JWT", "CLEAN ARCHITECTURE"], bg=PALE_CYAN), Spacer(1, 20), P("github.com/dungng2808  ·  Việt Nam", "contact"), PageBreak()]

    # Page 2: featured projects
    story += [Spacer(1, 13 * mm), P("01 / FEATURED PROJECTS", "label"), Spacer(1, 6), P("Ba project nói rõ nhất về hướng Backend.", "section"), Spacer(1, 7), P("Tập trung vào vai trò, quyết định kỹ thuật và năng lực có thể chuyển sang project tiếp theo.", "body_muted"), Spacer(1, 14)]
    featured = Table([
        [project_card("01", "PRN232 Lab 2.2", "Kì 8", "Nền tảng quản lý hoạt động ngoại khóa với Web API làm trung tâm và các client MVC, WPF cùng HTML.", "Backend, phân quyền và tích hợp client", [".NET 8", "JWT", "Identity", "WPF"], ["4 role và profile mapping.", "Activity lifecycle và registration.", "Audit log, soft delete, validation, chatbot admin."], PALE_CYAN), project_card("02", "DERMORA", "Kì 8", "Sản phẩm skincare cá nhân hóa kết hợp đánh giá da, routine, sản phẩm và quản trị.", "Backend module và product features", [".NET 8", "AI", "EF CORE", "DOCKER"], ["Đánh giá da và product matching.", "AI service routing và OpenCV.", "Subscription, affiliate, admin, notification."], PALE_LIME)],
        [project_card("03", "ManagerClinic", "Kì 8", "Hệ thống quản lý phòng khám gồm API, web client và WPF client cho bệnh nhân, bác sĩ và lịch hẹn.", "Backend architecture và service-layer clients", [".NET 8", "OData", "JWT", "WPF"], ["Patient, doctor, appointment và medical service.", "Domain, Application, Infrastructure, API.", "OData, DTO, AutoMapper, validation."], PALE_VIOLET), P("", "body")],
    ], colWidths=[83 * mm, 83 * mm], rowHeights=[None, None], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story += [featured, Spacer(1, 11), Table([[P("CÁCH ĐỌC CÁC PROJECT", "label"), P("Mỗi project được nhìn qua ba lớp: bài toán nghiệp vụ, kiến trúc hệ thống và phần mình trực tiếp xây dựng.", "body_muted")]], colWidths=[43 * mm, 123 * mm], style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEABOVE", (0, 0), (-1, -1), 0.5, INK), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 12)])), PageBreak()]

    # Page 3: supporting projects, skills, timeline
    story += [Spacer(1, 13 * mm), P("02 / SUPPORTING PROJECTS", "label"), Spacer(1, 6), P("Nền tảng phía sau.", "section"), Spacer(1, 14)]
    supporting = Table([[project_card("04", "LibraryApi_4Layers", "Kì 8", "API quản lý thư viện theo mô hình 4 lớp, tập trung vào nghiệp vụ mượn và trả sách.", "Thiết kế API và application services", ["API", "DTO", "REPOSITORY", "EF CORE"], ["Books, authors, readers và borrowing.", "Service, repository và Unit of Work.", "Result/DTO cho contract rõ ràng."], PALE_ORANGE), project_card("05", "ChainStoresSalesManagement", "Kì 7", "Hệ thống quản lý chuỗi cửa hàng với domain sản phẩm, kho, đơn hàng và hoàn trả.", "Domain modelling và application structure", [".NET 8", "MVC", "LAYERED", "SQL"], ["Product, variant, serial và inventory.", "Order, purchase, restock, return, payment.", "Business, data, repository, service layers."], colors.HexColor("#EBDDE0"))]], colWidths=[83 * mm, 83 * mm], style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
    story += [supporting, Spacer(1, 18), P("03 / LEARNING JOURNEY", "label"), Spacer(1, 6), P("Từ nền tảng đến hệ thống.", "section_small"), Spacer(1, 10)]

    timeline = Table([
        [P("KÌ 4", "label"), P("KÌ 5 - 6", "label"), P("KÌ 7", "label"), P("KÌ 8 -> NAY", "label")],
        [P("Web, Java, IoT và những bài toán đầu tiên về dữ liệu, giao diện và hành vi hệ thống.", "small"), P("C# application, database và project nhóm kết nối code với nghiệp vụ.", "small"), P("Layered architecture, domain model, MVC và client-server.", "small"), P("Backend API, role-based access, multi-client system và AI features.", "small")],
    ], colWidths=[41.5 * mm] * 4, style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEABOVE", (0, 0), (-1, -1), 0.5, LINE),
        ("LINEAFTER", (0, 0), (2, -1), 0.4, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story += [timeline, Spacer(1, 20), Table([[P("LIÊN HỆ", "label"), P("Nguyễn Tuấn Dũng", "project_title"), P("github.com/dungng2808", "contact")]], colWidths=[34 * mm, 65 * mm, 67 * mm], style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEABOVE", (0, 0), (-1, -1), 0.5, INK), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 12)]))]

    doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
    print(OUTPUT)


if __name__ == "__main__":
    build_pdf()
