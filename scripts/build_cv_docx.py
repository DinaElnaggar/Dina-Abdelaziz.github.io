"""Build the Word CV. Run: python3 scripts/build_cv_docx.py assets/Dina-Abdelaziz-Elnaggar-CV.docx (needs python-docx)"""
import runpy, sys
from docx import Document
from docx.shared import Pt, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

BLUE = RGBColor(0x1f, 0x4e, 0x79)
d = Document()
d.styles["List Bullet"].paragraph_format.line_spacing = 1.0
for s in d.sections:
    s.top_margin = s.bottom_margin = Mm(11); s.left_margin = s.right_margin = Mm(15)
    s.page_width, s.page_height = Mm(210), Mm(297)
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(9.5)
st.paragraph_format.space_after = Pt(0); st.paragraph_format.space_before = Pt(0); st.paragraph_format.line_spacing = 1.0

def para(text="", bold=False, size=None, color=None, align=None, italic=False, after=0):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if align: p.alignment = align
    if text: r(p, text, bold, size, color, italic)
    return p

def r(p, text, bold=False, size=None, color=None, italic=False):
    run = p.add_run(text); run.bold = bold; run.italic = italic
    if size: run.font.size = Pt(size)
    if color: run.font.color.rgb = color
    return run

def link(p, url, text):
    rid = p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid)
    rr = OxmlElement("w:r"); rp = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), "1A5FB4"); rp.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rp.append(u)
    rr.append(rp); t = OxmlElement("w:t"); t.text = text; rr.append(t); h.append(rr); p._p.append(h)

def heading(text):
    p = para(text, bold=True, size=12, color=BLUE)
    p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); bt = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "6"), ("space", "1"), ("color", "1F4E79")): bt.set(qn("w:" + k), v)
    b.append(bt); pPr.append(b)

def bullet(text):
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(0); r(p, text)

def job(t, meta, items):
    p = para(t, bold=True, size=10.5); p.paragraph_format.space_before = Pt(5)
    para(meta, italic=True, size=9, color=RGBColor(0x55, 0x55, 0x55))
    for i in items: bullet(i)

para("Dina Abdelaziz El-naggar", bold=True, size=22, align=WD_ALIGN_PARAGRAPH.CENTER)
para("Squad Lead | Full Stack Engineer | Laravel, Node.js, AWS", bold=True, size=11, color=BLUE, align=WD_ALIGN_PARAGRAPH.CENTER)
p = para("New Cairo, Egypt | +20 100 031 9900 | ", size=9, align=WD_ALIGN_PARAGRAPH.CENTER)
for i, (u, t) in enumerate([("mailto:dinaabdelaziz514@gmail.com", "dinaabdelaziz514@gmail.com"),
        ("https://www.linkedin.com/in/dina-elnaggar-77d", "LinkedIn"), ("https://github.com/DinaElnaggar", "GitHub"),
        ("https://dinaelnaggar.github.io/Dina-Abdelaziz.github.io/", "Portfolio")]):
    if i: r(p, " | ", size=9)
    link(p, u, t)

heading("Profile")
para("Squad Lead and Full Stack Engineer with 3+ years of experience building scalable RESTful APIs, ERP systems, healthcare "
     "platforms, and marketplace/e-commerce solutions with Laravel and Node.js. Lead a development squad: plan and distribute work, "
     "review code, unblock teammates, and mentor engineers to grow their skills, while staying hands-on across backend and frontend. "
     "Experienced in HIPAA-compliant systems, AWS, Stripe and Stripe Tax, MySQL, PostgreSQL, MongoDB, API security, and production "
     "support. Use AI prompting and AI-assisted development to speed up delivery, code review, and debugging without lowering quality.")

heading("Skills")
for k, v in [
    ("Leadership", "Team Leadership, Code Review, Mentoring & Knowledge Sharing, Task Planning & Estimation, Unblocking Teams, Technical Decision-Making"),
    ("AI", "Prompt Engineering, AI-Assisted Development, LLM Tools for Coding, Review, Debugging, and Documentation"),
    ("Backend", "PHP, JavaScript, Laravel, Node.js, Express.js, NestJS, RESTful APIs, Eloquent ORM"),
    ("Frontend", "HTML5, CSS3, JavaScript, jQuery, Bootstrap, Blade, Vue.js"),
    ("Databases", "MySQL, PostgreSQL, MongoDB, SQL Server, Database Design, Query Optimization, Performance Tuning"),
    ("Cloud & DevOps", "AWS S3, AWS SNS, Docker, cPanel, Git, GitHub"),
    ("Integrations", "Stripe, Stripe Tax, Payment Gateways, SMS, Email Notifications, Third-Party APIs"),
    ("Security & Compliance", "HIPAA-Compliant Systems, JWT, OAuth 2.0, API Rate Limiting, PII/PHI Data Handling"),
    ("Architecture", "OOP, SOLID, MVC, Repository Pattern, Microservices, ERP Systems, Multi-Portal Platforms")]:
    p = para(); r(p, k + ": ", bold=True); r(p, v)

heading("Experience")
job("Squad Lead & Full Stack Engineer - Orthoplex Solutions",
    "Jan 2026 - Present | Hybrid | Software house serving Canadian healthcare and business platforms", [
    "Lead a development squad: break down requirements, plan and assign tasks, and own delivery of features end to end.",
    "Review pull requests to keep code quality, security, and architecture consistent across the team's projects.",
    "Unblock teammates on technical problems and mentor engineers through pairing, code-review feedback, and knowledge sharing.",
    "Work hands-on as a full stack engineer across Canadian healthcare, privacy, ERP, marketplace, and e-commerce platforms using Laravel, Node.js, Express.js, NestJS, MySQL, PostgreSQL, MongoDB, and AWS.",
    "Contribute to HIPAA-compliant systems including TapType, a medical ERP/workflow platform, and PIISafe, a microservice that secures sensitive PII/PHI data and exposes secure integration APIs.",
    "Build integrations including Stripe, Stripe Tax, AWS S3, AWS SNS, payment flows, notifications, and external service APIs; develop Mobilerz, a Canadian multi-portal marketplace with customer, vendor, and admin portals.",
    "Use AI prompting and AI-assisted tools to speed up development, code review, debugging, and documentation for the squad."])
job("Full Stack Developer - EEC Group", "Jan 2025 - Jan 2026 | Onsite | Egypt", [
    "Developed and maintained a large-scale ERP system using Laravel for HR, payroll, attendance, approval workflows, and internal business operations.",
    "Provided production support and bug fixing for live issues, improving reliability for 1000+ active users.",
    "Wrote and optimized complex SQL queries and Laravel Eloquent logic to improve performance and data accuracy."])
job("Full Stack Developer - The Tailors Dev Company", "Jan 2024 - Jan 2025 | Hybrid | Egypt", [
    "Built and deployed e-commerce backend services using Laravel and MySQL, including core business workflows and admin functionality.",
    "Designed secure authentication using Laravel Sanctum and JWT, and developed RESTful APIs for mobile app consumption.",
    "Developed backend and frontend components using Laravel and Blade; integrated SMS, payment gateways, and email notifications."])

heading("Education")
p = para(); r(p, "Bachelor's Degree - Management Information Systems", bold=True); r(p, " | El-Shourok Academy, Egypt | 2019 - 2023")
heading("Languages")
para("Arabic: Native (Written and Spoken) | English: Fluent (Written and Spoken)")

out = sys.argv[1]; d.save(out); print(out)
