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
PALE_ROSE = colors.HexColor("#F2E0E5")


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
    c.drawString(18 * mm, PAGE_H - 13 * mm, "PORTFOLIO / SOFTWARE ENGINEERING")
    c.setFillColor(MUTED)
    c.drawRightString(PAGE_W - 18 * mm, PAGE_H - 13 * mm, "NGUYEN TUAN DUNG / 2026")
    c.setStrokeColor(LINE)
    c.setLineWidth(0.4)
    c.line(18 * mm, PAGE_H - 17 * mm, PAGE_W - 18 * mm, PAGE_H - 17 * mm)
    c.line(18 * mm, 15 * mm, PAGE_W - 18 * mm, 15 * mm)
    c.setFont("Consolas", 7)
    c.setFillColor(MUTED)
    c.drawString(18 * mm, 9 * mm, "BUILD SYSTEMS WITH CONTEXT")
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
    story += [Spacer(1, 22 * mm), P("NGUYỄN TUẤN DŨNG", "name"), Spacer(1, 7), P("Software Engineering Portfolio", "hero"), Spacer(1, 12), P("Build systems with context.", "section_small"), Spacer(1, 8), P("Portfolio chọn lọc các project Java Web, C# application, ASP.NET Core product và nghiên cứu AI cho software testing.", "body_muted"), Spacer(1, 14), rule(174), Spacer(1, 13)]

    metrics = Table([
        [P("05", "section_small"), P("JAVA + C#", "section_small"), P("AI + TESTING", "section_small")],
        [P("project được chọn", "label"), P("web và application", "label"), P("research workflow", "label")],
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
        [P("01", "label"), P("Business workflow", "project_title"), P("Đọc bài toán từ catalog, order, inventory, course đến product operations.", "small")],
        [P("02", "label"), P("Architecture", "project_title"), P("Tách UI, business logic, data access và service integration theo trách nhiệm.", "small")],
        [P("03", "label"), P("Quality mindset", "project_title"), P("Đánh giá test bằng compile, execution, coverage, mutation và maintainability.", "small")],
    ], colWidths=[15 * mm, 48 * mm, 105 * mm], style=TableStyle([
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ]))
    story += [principles, Spacer(1, 18), P("NĂNG LỰC CỐT LÕI", "label"), Spacer(1, 7), chips(["JAVA", "SERVLET/JSP", "C#", "WPF", "ASP.NET CORE", "AI TESTING"], bg=PALE_CYAN), Spacer(1, 20), P("github.com/dungng2808  ·  Việt Nam", "contact"), PageBreak()]

    # Page 2: featured projects
    story += [Spacer(1, 13 * mm), P("01 / SELECTED PROJECTS", "label"), Spacer(1, 6), P("Product, operation và application.", "section"), Spacer(1, 7), P("Mỗi project được trình bày bằng bài toán, cấu trúc kỹ thuật và focus triển khai được xác nhận từ source code.", "body_muted"), Spacer(1, 14)]
    featured = Table([
        [project_card("01", "DERMORA", "Kì 8", "Nền tảng skincare cá nhân hóa kết nối assessment, routine, product và admin operations.", "Backend services, AI integration và product features", [".NET 8", "AI", "EF CORE", "HANGFIRE"], ["Assessment, routine hub và product matching.", "AI resolver, OpenCV, Cloudinary, push notification.", "Payment webhook, affiliate và audit log."], PALE_LIME), project_card("02", "ChainStores<br/>Sales Management", "Kì 5", "Hệ thống Java web cho POS, tồn kho, chuyển kho, purchase, return và reporting.", "Java web layers và business-domain implementation", ["JAVA", "SERVLET/JSP", "JDBC", "SQL SERVER"], ["Role cho Super Admin, Shop Owner, Cashier, Customer.", "Variant, serial, restock và return workflow.", "Invoice PDF, payment, coupon, dashboard, audit log."], PALE_CYAN)],
        [project_card("03", "Life Skills Management", "Kì 5", "Ứng dụng desktop quản lý khóa học kỹ năng sống, lịch học, assessment và chứng chỉ.", "WPF application, business logic và data access layers", ["C#", ".NET 8", "WPF", "EF CORE"], ["BLL, DAL, repository và GUI tách lớp.", "Course, enrollment, schedule, feedback và payment.", "Report, backup/restore, notification, admin tools."], PALE_VIOLET), P("", "body")],
    ], colWidths=[83 * mm, 83 * mm], rowHeights=[None, None], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    story += [featured, Spacer(1, 11), Table([[P("CÁCH ĐỌC CÁC PROJECT", "label"), P("Mỗi project được nhìn qua ba lớp: bài toán nghiệp vụ, cấu trúc hệ thống và focus kỹ thuật được trình bày trong portfolio.", "body_muted")]], colWidths=[43 * mm, 123 * mm], style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEABOVE", (0, 0), (-1, -1), 0.5, INK), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 12)])), PageBreak()]

    # Page 3: supporting projects, skills, timeline
    story += [Spacer(1, 13 * mm), P("02 / MORE SELECTED WORK", "label"), Spacer(1, 6), P("Commerce foundation & research.", "section"), Spacer(1, 14)]
    supporting = Table([[project_card("04", "Shoe E-commerce Platform", "Kì 4", "Java web storefront với catalog, product variants, cart, order flow và admin area.", "Java web development và e-commerce workflow", ["JAVA 17", "SERVLET/JSP", "JDBC", "VIETQR"], ["Product, size, color, image và cart.", "Login, account filter và order management.", "Admin product, variant, order, account operations."], PALE_ORANGE), project_card("05", "ARROW", "Kì 9", "Repository-aware workflow để sinh, validate, repair và đánh giá Java unit test bằng LLM.", "Pipeline design, adaptive repair và quality evaluation", ["PYTHON", "JAVA", "LITELLM", "PIT"], ["Repository context: build, JDK, module, test style.", "Error classification, checkpoint và rollback.", "Compile, pass, coverage, mutation, test smells."], PALE_ROSE)]], colWidths=[83 * mm, 83 * mm], style=TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 6)]))
    story += [supporting, Spacer(1, 18), P("03 / LEARNING JOURNEY", "label"), Spacer(1, 6), P("Từ nền tảng đến hệ thống.", "section_small"), Spacer(1, 10)]

    timeline = Table([
        [P("KÌ 4", "label"), P("KÌ 5", "label"), P("KÌ 8", "label"), P("KÌ 9", "label")],
        [P("Java web commerce: catalog, cart, order và admin workflow.", "small"), P("Business applications: chain store operations và C# WPF management.", "small"), P("ASP.NET Core product: AI services, payment, notification và admin operations.", "small"), P("AI testing research: repository context, adaptive repair và quality metrics.", "small")],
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
