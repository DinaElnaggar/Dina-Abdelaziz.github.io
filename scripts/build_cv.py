"""Build assets/Dina-Abdelaziz-Elnaggar-CV.pdf. Run: python3 scripts/build_cv.py"""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import HRFlowable, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer

OUT = Path(__file__).resolve().parent.parent / "assets" / "Dina-Abdelaziz-Elnaggar-CV.pdf"
BLUE = HexColor("#1f4e79")
LINK = HexColor("#1a5fb4")
GREY = HexColor("#444444")

base = ParagraphStyle("base", fontName="Helvetica", fontSize=8.6, leading=10.6, textColor=HexColor("#111111"))
name = ParagraphStyle("name", base, fontName="Helvetica-Bold", fontSize=19, leading=23, alignment=TA_CENTER)
title = ParagraphStyle("title", base, fontName="Helvetica-Bold", fontSize=10, leading=13, alignment=TA_CENTER, textColor=BLUE)
contact = ParagraphStyle("contact", base, fontSize=8.2, alignment=TA_CENTER, textColor=GREY)
section = ParagraphStyle("section", base, fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=BLUE, spaceBefore=5)
role = ParagraphStyle("role", base, fontName="Helvetica-Bold", fontSize=9.2, leading=12, spaceBefore=4)
meta = ParagraphStyle("meta", base, fontName="Helvetica-Oblique", fontSize=8.2, textColor=GREY, spaceAfter=1)
bullet = ParagraphStyle("bullet", base)


def a(url, text):
    return f'<a href="{url}" color="#1a5fb4">{text}</a>'


def heading(text):
    return [Paragraph(text, section), HRFlowable(width="100%", thickness=0.8, color=BLUE, spaceBefore=1, spaceAfter=3)]


def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(i, bullet), leftIndent=10, value="-") for i in items],
        bulletType="bullet", start="-", leftIndent=10, bulletFontSize=8, bulletColor=GREY,
    )


def job(title_text, meta_text, items):
    return [Paragraph(title_text, role), Paragraph(meta_text, meta), bullets(items)]


story = [
    Paragraph("Dina Abdelaziz El-naggar", name),
    Paragraph("Squad Lead | Full Stack Engineer | Laravel, Node.js, AWS", title),
    Paragraph(
        "New Cairo, Egypt | +20 100 031 9900 | "
        + " | ".join([
            a("mailto:dinaabdelaziz514@gmail.com", "dinaabdelaziz514@gmail.com"),
            a("https://www.linkedin.com/in/dina-elnaggar-77d", "LinkedIn"),
            a("https://github.com/DinaElnaggar", "GitHub"),
            a("https://dinaelnaggar.github.io/Dina-Abdelaziz.github.io/", "Portfolio"),
        ]),
        contact,
    ),
    Spacer(1, 4),
    *heading("Profile"),
    Paragraph(
        "Squad Lead and Full Stack Engineer with 3+ years of experience building scalable RESTful APIs, ERP systems, "
        "healthcare platforms, and marketplace/e-commerce solutions with Laravel and Node.js. Lead a development squad: "
        "plan and distribute work, review code, unblock teammates, and mentor engineers to grow their skills, while staying "
        "hands-on across backend and frontend. Experienced in HIPAA-compliant systems, AWS, Stripe and Stripe Tax, MySQL, "
        "PostgreSQL, MongoDB, API security, and production support. Use AI prompting and AI-assisted development to speed up "
        "delivery, code review, and debugging without lowering quality.",
        base,
    ),
    *heading("Skills"),
    *[Paragraph(f"<b>{k}:</b> {v}", base) for k, v in [
        ("Leadership", "Team Leadership, Code Review, Mentoring &amp; Knowledge Sharing, Task Planning &amp; Estimation, Unblocking Teams, Technical Decision-Making"),
        ("AI", "Prompt Engineering, AI-Assisted Development, LLM Tools for Coding, Review, Debugging, and Documentation"),
        ("Backend", "PHP, JavaScript, Laravel, Node.js, Express.js, NestJS, RESTful APIs, Eloquent ORM"),
        ("Frontend", "HTML5, CSS3, JavaScript, jQuery, Bootstrap, Blade, Vue.js"),
        ("Databases", "MySQL, PostgreSQL, MongoDB, SQL Server, Database Design, Query Optimization, Performance Tuning"),
        ("Cloud &amp; DevOps", "AWS S3, AWS SNS, Docker, cPanel, Git, GitHub"),
        ("Integrations", "Stripe, Stripe Tax, Payment Gateways, SMS, Email Notifications, Third-Party APIs"),
        ("Security &amp; Compliance", "HIPAA-Compliant Systems, JWT, OAuth 2.0, API Rate Limiting, PII/PHI Data Handling"),
        ("Architecture", "OOP, SOLID, MVC, Repository Pattern, Microservices, ERP Systems, Multi-Portal Platforms"),
    ]],
    *heading("Experience"),
    *job(
        "Squad Lead &amp; Full Stack Engineer - Orthoplex Solutions",
        "Jan 2026 - Present | Hybrid | Software house serving Canadian healthcare and business platforms",
        [
            "Lead a development squad: break down requirements, plan and assign tasks, and own delivery of features end to end.",
            "Review pull requests to keep code quality, security, and architecture consistent across the team's projects.",
            "Unblock teammates on technical problems and mentor engineers through pairing, code-review feedback, and knowledge sharing.",
            "Work hands-on as a full stack engineer across Canadian healthcare, privacy, ERP, marketplace, and e-commerce platforms using "
            "Laravel, Node.js, Express.js, NestJS, MySQL, PostgreSQL, MongoDB, and AWS.",
            "Contribute to HIPAA-compliant systems including TapType, a medical ERP/workflow platform, and PIISafe, a microservice that "
            "secures sensitive PII/PHI data and exposes secure integration APIs.",
            "Build integrations including Stripe, Stripe Tax, AWS S3, AWS SNS, payment flows, notifications, and external service APIs; "
            "develop Mobilerz, a Canadian multi-portal marketplace with customer, vendor, and admin portals.",
            "Use AI prompting and AI-assisted tools to speed up development, code review, debugging, and documentation for the squad.",
        ],
    ),
    *job(
        "Full Stack Developer - EEC Group",
        "Jan 2025 - Jan 2026 | Onsite | Egypt",
        [
            "Developed and maintained a large-scale ERP system using Laravel for HR, payroll, attendance, approval workflows, and internal business operations.",
            "Provided production support and bug fixing for live issues, improving reliability for 1000+ active users.",
            "Wrote and optimized complex SQL queries and Laravel Eloquent logic to improve performance and data accuracy.",
        ],
    ),
    *job(
        "Full Stack Developer - The Tailors Dev Company",
        "Jan 2024 - Jan 2025 | Hybrid | Egypt",
        [
            "Built and deployed e-commerce backend services using Laravel and MySQL, including core business workflows and admin functionality.",
            "Designed secure authentication using Laravel Sanctum and JWT, and developed RESTful APIs for mobile app consumption.",
            "Developed backend and frontend components using Laravel and Blade; integrated SMS, payment gateways, and email notifications.",
        ],
    ),
    *heading("Education"),
    Paragraph("<b>Bachelor's Degree - Management Information Systems</b> | El-Shourok Academy, Egypt | 2019 - 2023", base),
    *heading("Languages"),
    Paragraph("Arabic: Native (Written and Spoken) | English: Fluent (Written and Spoken)", base),
]

doc = SimpleDocTemplate(
    str(OUT), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=11 * mm, bottomMargin=10 * mm,
    title="Dina Abdelaziz El-naggar - CV", author="Dina Abdelaziz El-naggar",
)
doc.build(story)
print(f"Wrote {OUT}")
