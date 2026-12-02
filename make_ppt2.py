# -*- coding: utf-8 -*-
"""SIOT Connect - formal project presentation deck (12 core sections + thank-you)."""
import os
from pptx import Presentation
from pptx.util import Inches as In, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = r"C:\Users\kadup\OneDrive\Documents\Default Project\SIOT Connect"
NAVY   = RGBColor(0x02, 0x28, 0x4F)
NAVY2  = RGBColor(0x0A, 0x3D, 0x75)
SKY    = RGBColor(0x7F, 0xC1, 0xF5)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
INK    = RGBColor(0x1B, 0x2A, 0x3E)
MUT    = RGBColor(0x5B, 0x70, 0x8C)
GREEN  = RGBColor(0x2A, 0xA3, 0x2A)
ORANGE = RGBColor(0xF2, 0x82, 0x22)
YELLOW = RGBColor(0xF0, 0xB4, 0x00)
RED    = RGBColor(0xDD, 0x31, 0x23)
CARD   = RGBColor(0xEE, 0xF4, 0xFB)

prs = Presentation()
prs.slide_width = In(13.333)
prs.slide_height = In(7.5)
BLANK = prs.slide_layouts[6]

def slide_bg(s, color=NAVY):
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = color

def box(s, x, y, w, h, shape=MSO_SHAPE.ROUNDED_RECTANGLE, fill=None, line=None, shadow=False):
    sp = s.shapes.add_shape(shape, In(x), In(y), In(w), In(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(1.2)
    sp.shadow.inherit = False
    try: sp.adjustments[0] = 0.08
    except Exception: pass
    return sp

def txt(s, x, y, w, h, runs, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
        anchor=MSO_ANCHOR.TOP, line_spacing=1.0, font='Segoe UI'):
    tb = s.shapes.add_textbox(In(x), In(y), In(w), In(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    if isinstance(runs, str):
        runs = [(runs, {})]
    first = True
    for text, opt in runs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = opt.get('align', align)
        p.line_spacing = opt.get('ls', 1)
        p.space_after = Pt(opt.get('space_after', 0))
        r = p.add_run(); r.text = text
        f = r.font
        f.size = Pt(opt.get('size', size)); f.bold = opt.get('bold', bold)
        f.color.rgb = opt.get('color', color); f.name = opt.get('font', font)
        f.italic = opt.get('italic', False)
    return tb

def bullets(s, x, y, w, h, items, size=14, color=INK, gap=6, marker="▸", mcolor=None, bold_lead=True):
    tb = s.shapes.add_textbox(In(x), In(y), In(w), In(h))
    tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap); p.line_spacing = 1.04
        if isinstance(it, str):
            it = (it, None)
        lead, rest = (it[0], it[1] or '')
        r0 = p.add_run(); r0.text = marker + "  "
        r0.font.color.rgb = mcolor or SKY; r0.font.bold = True; r0.font.size = Pt(size)
        r1 = p.add_run(); r1.text = lead
        r1.font.bold = bold_lead; r1.font.color.rgb = color; r1.font.size = Pt(size); r1.font.name = 'Segoe UI'
        if rest:
            r2 = p.add_run(); r2.text = rest
            r2.font.bold = False; r2.font.color.rgb = color; r2.font.size = Pt(size); r2.font.name = 'Segoe UI'
    return tb

def header(s, n, title, sub=None):
    slide_bg(s, WHITE)
    box(s, 0, 0, 13.333, 0.16, MSO_SHAPE.RECTANGLE, NAVY)
    box(s, 0.45, 0.38, 11.9, 1.0, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
    txt(s, 0.75, 0.44, 11.2, 0.5, f"{n}.  {title}", 26, NAVY, True)
    if sub:
        txt(s, 0.78, 0.94, 11.4, 0.4, sub, 13, MUT)
    # tree logo chip top-right
    s.shapes.add_picture(os.path.join(BASE, 'icon-192.png'), In(12.25), In(0.34), height=In(0.78))

def arrow(s, x, y, w, h=0.5, color=NAVY2):
    return box(s, x, y, w, h, MSO_SHAPE.RIGHT_ARROW, color)

def down_arrow(s, x, y, w=0.5, h=0.5, color=NAVY2):
    return box(s, x, y, w, h, MSO_SHAPE.DOWN_ARROW, color)

# =====================================================================
# 1. TITLE
# =====================================================================
s = prs.slides.add_slide(BLANK)
slide_bg(s, NAVY)
box(s, 0, 0, 13.333, 7.5, MSO_SHAPE.RECTANGLE, NAVY)
box(s, 0.4, 0.35, 12.53, 6.7, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2, SKY)
# college logo + banner row
try:
    s.shapes.add_picture(os.path.join(BASE, 'college-logo.jpeg'), In(0.75), In(0.55), height=In(1.15))
except Exception:
    pass
txt(s, 2.15, 0.52, 9.2, 0.55, "Saraswati Institute of Technology, Kharghar", 22, WHITE, True)
txt(s, 2.18, 1.06, 9.0, 0.4, "Department of Information Technology  |  Knowledge • Excellence • Progress", 13, SKY)
box(s, 0.75, 1.95, 11.83, 0.05, MSO_SHAPE.RECTANGLE, RGBColor(0x3F, 0x6E, 0xA0))
# app logo + project title
s.shapes.add_picture(os.path.join(BASE, 'icon-512.png'), In(0.78), In(2.25), height=In(1.25))
txt(s, 2.25, 2.28, 10.0, 0.8, [("SIOT ", {'size': 40, 'bold': True, 'color': WHITE}),
                               ("CONNECT", {'size': 40, 'bold': True, 'color': SKY})])
txt(s, 2.28, 3.08, 10.0, 0.45, "SMART CAMPUS MANAGEMENT SYSTEM  —  PROJECT REPORT PRESENTATION", 14, SKY, True)
txt(s, 2.28, 3.5, 10.0, 0.4, "Under the Guidance of  Prof. Jyoti Shinde", 16, YELLOW, True)
# team table
box(s, 0.75, 4.15, 11.83, 2.55, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0x0F, 0x4C, 0x8C), None)
txt(s, 1.0, 4.28, 3.0, 0.4, "PROJECT TEAM", 13, SKY, True)
hdr = ["Student Name", "Roll No.", "Enrollment No."]
xx = [1.0, 7.6, 9.4]
for i, htxt in enumerate(hdr):
    txt(s, xx[i], 4.68, 3.6, 0.35, htxt, 12.5, SKY, True)
team = [("Kadu Pratham Narayan",    "26", "24112120106"),
        ("Bhosale Mayur Prakash",   "27", "24112120107"),
        ("Bhoir Anuj Dnyaneshwar",  "38", "24112120119"),
        ("Thakare Akash Laxman",    "39", "24112120120")]
for r, (nm, rl, en) in enumerate(team):
    yy = 5.08 + r * 0.4
    txt(s, 1.0, yy, 6.2, 0.35, nm, 13, WHITE)
    txt(s, 7.6, yy, 0.8, 0.35, rl, 13, WHITE)
    txt(s, 9.4, yy, 2.6, 0.35, en, 13, WHITE)
txt(s, 0.75, 6.86, 12.0, 0.35, "Academic Year 2026–27", 11, SKY)

# =====================================================================
# 2. INDEX
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 2, "Index — Table of Contents",
       "Structure of this presentation (15 slides)")
items = [
    ("1", "Title"), ("2", "Index"), ("3", "Abstract"), ("4", "Introduction"),
    ("5", "Literature Survey"), ("6", "Technical Specifications (Hardware / Software)"),
    ("7", "Methodology"), ("8", "Block Diagram / Flow Chart"),
    ("9", "Data Flow Diagram (DFD)"), ("10", "System Modules"),
    ("11", "App Walkthrough (Screenshots)"), ("12", "Advantages & Disadvantages"),
    ("13", "Conclusion"), ("14", "References"),
]
for i, (n, t) in enumerate(items):
    col, row = i // 7, i % 7
    x = 0.9 + col * 6.2; y = 1.82 + row * 0.72
    box(s, x, y, 5.9, 0.6, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, None)
    box(s, x + 0.12, y + 0.1, 0.42, 0.4, MSO_SHAPE.OVAL, NAVY2)
    txt(s, x + 0.12, y + 0.125, 0.42, 0.34, n, 12, WHITE, True, PP_ALIGN.CENTER)
    txt(s, x + 0.7, y + 0.11, 5.1, 0.42, t, 13.5, INK, True)

# =====================================================================
# 3. ABSTRACT
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 3, "Abstract", "One-paragraph summary of the project")
txt(s, 0.75, 1.75, 11.9, 2.5, [
    ("Problem:  ", {'bold': True, 'color': NAVY}),
    ("Campus life at Saraswati Institute of Technology runs across scattered WhatsApp groups, "
     "paper notices, manual attendance registers and physical complaint boxes. Communication is slow, "
     "records are unverifiable, and nothing works when the internet drops.", {}),
], 15)
txt(s, 0.75, 3.15, 11.9, 3.4, [
    ("Solution — SIOT Connect:  ", {'bold': True, 'color': NAVY}),
    ("a native Android smart-campus app with three roles (HOD/Admin, Staff/Sub-admin, Student) "
     "across five departments (IT, Computer, Mechanical, Civil, Automobile) with strict department-level "
     "data isolation. It digitizes notices, assignments and announcements (with image upload), "
     "implements a two-step attendance flow (staff verification → final upload), a learning hub, a "
     "private certificate locker, and an anonymous complaint box with automatic spam detection. "
     "An offline-first data layer keeps every tab readable without connectivity and auto-uploads "
     "changes when the network returns. The app is wrapped natively (Capacitor → Android Gradle SDK) "
     "and ships as a ~4 MB APK (“SIOT Connect” v1.2) that installs on any Android device.", {}),
])
box(s, 0.75, 6.35, 11.83, 0.75, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 1.0, 6.45, 11.4, 0.55, [("Keywords:  ", {'bold': True, 'color': NAVY, 'size': 12.5}),
    ("Smart Campus · Offline-first · Role-based access · Spam detection · Attendance verification · Android APK", {'size': 12.5, 'color': INK})])

# =====================================================================
# 4. INTRODUCTION
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 4, "Introduction", "Background, problem statement and objectives")
box(s, 0.6, 1.72, 5.95, 5.3, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 1.86, 5.5, 0.4, "Background & Problem Statement", 16, NAVY, True)
bullets(s, 0.85, 2.35, 5.5, 4.5, [
    ("Fragmented updates — ", "notices, assignments and events travel by word of mouth or social media groups."),
    ("Manual attendance — ", "paper registers can be proxy-marked and delay final records."),
    ("Silent complaints — ", "students hesitate to report issues openly; junk/spam floods in."),
    ("No offline support — ", "most web portals break the moment campus internet drops."),
    ("No single device app — ", "students juggle sites that work only when online."),
], 13.5, INK, 7, "▸", NAVY2)
box(s, 6.75, 1.72, 5.95, 5.3, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 7.0, 1.86, 5.5, 0.4, "Objectives", 16, NAVY, True)
bullets(s, 7.0, 2.35, 5.5, 4.6, [
    ("One app for the campus ", "— notices, assignments, news, attendance, learning and complaints."),
    ("Three clear roles ", "— HOD (Admin), Staff (Sub-admin) and Student, each with its own dashboard."),
    ("Five departments, isolated data ", "— IT, Computer, Mechanical, Civil, Automobile."),
    ("Trustworthy attendance ", "— staff-verified, then final upload."),
    ("Honest feedback ", "— anonymous complaints to staff; HOD accountable view; spam filtered."),
    ("Personal growth ", "— learning hub + private certificate locker for every student."),
    ("Works offline ", "— everything viewable; queued posts auto-upload when online."),
], 13.5, INK, 6, "✓", GREEN)

# =====================================================================
# 5. LITERATURE SURVEY
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 5, "Literature Survey", "Existing systems studied and the gap SIOT Connect fills")
rows = [
    ("Google Classroom / Moodle Mobile", "Class content, assignments and grading for one classroom/portal", "No department-wide notices, no complaint system, weak offline support"),
    ("College ERP web portals", "Fees, results, timetables on a browser-based dashboard", "Desktop-first, connectivity dependent, no mobile-native experience"),
    ("WhatsApp / paper notices", "Fast informal broadcast used everywhere today", "No records, no roles, no ownership, easily missed or faked"),
    ("PWA / offline-first research (MDN, web.dev)", "Service workers + local storage make web apps resilient", "Adopted here: offline cache + queued uploads inside the app"),
    ("DigiLocker (Govt. of India)", "Personal document wallet", "Inspired our private certificate locker design"),
    ("Capacitor / Ionic framework docs", "Wraps web apps into native Android/iOS shells", "Adopted here for the native APK build with device-grade feel"),
]
yy = 2.0
txt(s, 0.65, yy, 3.6, 0.4, "System / Source studied", 14, NAVY, True)
txt(s, 4.45, yy, 4.6, 0.4, "What it offers", 14, NAVY, True)
txt(s, 9.25, yy, 3.6, 0.4, "Gap → our solution", 14, RED, True)
for i, (a, b, c) in enumerate(rows):
    y = 2.42 + i * 0.78
    box(s, 0.6, y, 12.15, 0.7, MSO_SHAPE.ROUNDED_RECTANGLE, CARD if i % 2 == 0 else RGBColor(0xE2, 0xEC, 0xF7), None)
    txt(s, 0.78, y + 0.06, 3.55, 0.58, a, 12, INK, True)
    txt(s, 4.45, y + 0.06, 4.6, 0.58, b, 12, INK)
    txt(s, 9.25, y + 0.06, 3.4, 0.58, c, 12, MUT)
txt(s, 0.65, 7.06, 12.2, 0.4,
    "Takeaway: no single existing tool combines role-based campus content, verified attendance, anonymous-moderated complaints and offline-first delivery — SIOT Connect is built exactly on that gap.",
    12.5, NAVY, True)

# =====================================================================
# 6. TECHNICAL SPECIFICATIONS
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 6, "Technical Specifications", "Hardware & Software requirements")
box(s, 0.6, 1.72, 5.95, 2.4, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 1.84, 5.5, 0.4, "HARDWARE — Client / target device", 14, NAVY, True)
bullets(s, 0.85, 2.28, 5.6, 1.8, [
    "Android 8.0+ smartphone (any brand or size)",
    "Minimum 2 GB RAM · ~5 MB free storage for the APK",
    "Camera & gallery (for image / certificate uploads)",
    "Internet connection needed only for initial live sync",
], 12.5, INK, 4, "▸", NAVY2)
box(s, 0.6, 4.3, 5.95, 2.7, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 4.42, 5.5, 0.4, "HARDWARE — Development machine", 14, NAVY, True)
bullets(s, 0.85, 4.86, 5.6, 2.0, [
    "Windows 11 PC · 8 GB+ RAM",
    "Android SDK (API 36) + Android Studio JBR (JDK 21)",
    "Gradle 8.14.3 build toolchain",
    "Chrome-based WebView inside the Android system",
], 12.5, INK, 4, "▸", NAVY2)
box(s, 6.75, 1.72, 5.95, 5.28, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 7.0, 1.84, 5.5, 0.4, "SOFTWARE", 14, NAVY, True)
bullets(s, 7.0, 2.28, 5.6, 4.6, [
    ("Front end:  ", "HTML5, CSS3 (glassmorphism + animations), vanilla JavaScript (ES6+)"),
    ("App shell:  ", "Capacitor 8 native wrapper → Android Gradle SDK → APK"),
    ("Data layer:  ", "Web-Storage (device sandbox) with per-user sessions; role & department isolation enforced in code"),
    ("Offline:  ", "Service Worker cache v5 + queued upload pipeline"),
    ("Security logic:  ", "spam-scoring heuristics, anonymous views, HOD approval gate"),
    ("Tooling:  ", "Python (report/icon pipeline), MS Word/PPT, aapt for APK inspection"),
], 12.5, INK, 5, "▸", NAVY2)

# =====================================================================
# 7. METHODOLOGY
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 7, "Methodology", "Iterative (Agile-style) development process followed")
steps = [
    ("1. Requirement Study", "College workflow observation; role and permission mapping"),
    ("2. System Design", "3 roles × 5 departments matrix; tab map; data schema"),
    ("3. UI / UX Design", "Glassmorphism theme, animated logo, 480px mobile-first layout"),
    ("4. Module Development", "Auth & registration, publishing, attendance, complaints, learning, certificates"),
    ("5. Offline Layer", "Service-worker cache, queued uploads, online/offline events"),
    ("6. Native Packaging", "Capacitor wrap → Gradle build → signed debug APK + launcher icons"),
    ("7. Testing & Demo", "Role-wise feature testing across accounts; screenshots for the report"),
]
step_w = 1.62
x0 = 0.55
for i, (t, d) in enumerate(steps):
    x = x0 + i * (step_w + 0.14)
    y = 2.1
    box(s, x, y, step_w, 2.5, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2 if i % 2 == 0 else NAVY, None)
    txt(s, x + 0.09, y + 0.12, step_w - 0.18, 0.6, t, 12.5, WHITE, True, PP_ALIGN.CENTER)
    txt(s, x + 0.09, y + 0.78, step_w - 0.18, 1.6, d, 10.5, SKY, False, PP_ALIGN.CENTER)
    if i < 6:
        arrow(s, x + step_w + 0.005, y + 1.0, 0.13, 0.45, SKY)
box(s, 0.6, 5.0, 12.15, 1.9, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 5.12, 11.6, 0.4, "Special design decisions", 14, NAVY, True)
bullets(s, 0.85, 5.55, 11.7, 1.3, [
    ("Spam filter:  ", "score-based heuristics (URLs, ALL-CAPS, repeated characters/words, spam keywords, length) → score ≥ 3 flags the complaint."),
    ("HOD gate:  ", "self-registered staff accounts exist only after HOD approval — the registration form offers no HOD role."),
    ("Attendance workflow:  ", "staff verifies each student (Present/Absent + verifier name) → only then 'Upload final attendance' closes the session."),
], 12.5, INK, 4, "▸", NAVY2)

# =====================================================================
# 8. BLOCK DIAGRAM / FLOW CHART
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 8, "Block Diagram / Flow Chart", "High-level architecture of SIOT Connect")
# column 1: users
users_box = [("STUDENT", GREEN), ("STAFF (Sub-admin)", ORANGE), ("HOD (Admin)", RED)]
uy = 2.2
for t, c in users_box:
    box(s, 0.7, uy, 2.5, 0.8, MSO_SHAPE.ROUNDED_RECTANGLE, c, None)
    txt(s, 0.7, uy + 0.17, 2.5, 0.5, t, 13, WHITE, True, PP_ALIGN.CENTER)
    uy += 1.05
arrow(s, 3.35, 3.2, 0.75)
arrow(s, 3.35, 3.2, 0.75)
# app module column
box(s, 4.25, 1.75, 4.3, 4.7, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 4.4, 1.85, 4.0, 0.4, "SIOT CONNECT APP", 15, NAVY, True, PP_ALIGN.CENTER)
mods = ["Login (FY / SY / TY) + Create account", "Notices · Assignments · News",
        "Attendance (verify → final upload)", "Learning Hub + Certificates",
        "Complaints (spam filter)", "Users (HOD) + Profile"]
my = 2.32
for m in mods:
    box(s, 4.42, my, 3.95, 0.58, MSO_SHAPE.ROUNDED_RECTANGLE, WHITE, SKY)
    txt(s, 4.55, my + 0.1, 3.7, 0.4, m, 11.5, INK, False, PP_ALIGN.CENTER)
    my += 0.66
arrow(s, 8.7, 3.2, 0.75)
# data + sync
box(s, 9.6, 1.75, 3.15, 2.6, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2, None)
txt(s, 9.75, 1.87, 2.85, 0.4, "DATA LAYER", 14, WHITE, True, PP_ALIGN.CENTER)
txt(s, 9.75, 2.32, 2.85, 1.9, "• Device local storage bay role/department\n• Service Worker cache\n• Queued 'pending upload' items\n• Login session + year", 11.5, SKY)
box(s, 9.6, 4.6, 3.15, 1.85, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 9.75, 4.72, 2.85, 0.4, "NETWORK SYNC", 13.5, NAVY, True, PP_ALIGN.CENTER)
arrow(s, 9.62, 4.42, 0.4, 0.2, NAVY2)
box(s, 9.6, 4.4, 0.01, 0.01, MSO_SHAPE.RECTANGLE, NAVY)
down_arrow(s, 11.0, 4.4, 0.34, 0.2, NAVY2)
txt(s, 9.78, 5.18, 2.8, 1.2, "Auto-upload when online\n'Pending upload' badge resolves\nOffline: continue working", 11.5, INK)
txt(s, 0.65, 6.95, 12.2, 0.4,
    "Every arrow respects ROLE + DEPARTMENT — an IT user can reach only IT data, through any module.",
    12.5, NAVY, True)

# =====================================================================
# 9. DFD
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 9, "Data Flow Diagram (DFD)", "Level 0 (context) and Level 1 (expanded publish + complaint flows)")
txt(s, 0.65, 1.7, 6.0, 0.4, "LEVEL 0 — Context Diagram", 15, NAVY, True)
# entities
def entity(x, y, w, h, label, color):
    box(s, x, y, w, h, MSO_SHAPE.RECTANGLE, color, None)
    txt(s, x, y + 0.12, w, 0.4, label, 12, WHITE, True, PP_ALIGN.CENTER)
entity(0.7, 2.3, 1.7, 0.75, "Student", GREEN)
entity(0.7, 3.35, 1.7, 0.75, "Staff", ORANGE)
entity(0.7, 4.4, 1.7, 0.75, "HOD", RED)
arrow(s, 2.5, 2.32, 0.75, 0.36, NAVY2)
arrow(s, 2.5, 3.37, 0.75, 0.36, NAVY2)
arrow(s, 2.5, 4.42, 0.75, 0.36, NAVY2)
box(s, 3.4, 2.75, 3.1, 1.75, MSO_SHAPE.OVAL, NAVY2, None)
txt(s, 3.45, 3.1, 3.0, 0.9, "0\nSIOT CONNECT\n(Smart Campus System)", 13, WHITE, True, PP_ALIGN.CENTER)
arrow(s, 6.6, 3.42, 0.62, 0.36, NAVY2)
box(s, 7.35, 2.75, 2.3, 1.75, MSO_SHAPE.RECTANGLE, CARD, NAVY2)
txt(s, 7.35, 3.0, 2.3, 1.0, "D1  Campus Data\n(users · posts · attendance\n· complaints · certificates)", 11.5, INK, False, PP_ALIGN.CENTER)
txt(s, 0.65, 4.7, 6.4, 1.8, "Level 0: each actor both sends and reads data; the system is one process with one central store.",
    12.5, MUT)
# LEVEL 1 (right half)
txt(s, 8.55, 1.7, 4.2, 0.4, "LEVEL 1 — key flows", 15, NAVY, True)
l1 = [("1. Publish", "Staff/HOD → verify → store D1"),
      ("2. Read view", "All roles — filtered by dept & role"),
      ("3. Complaint", "Student → spam-score → D1; staff see 'Anonymous', HOD sees the name"),
      ("4. Attendance", "open session → verify each student → final upload")]
yy = 2.25
for t, d in l1:
    box(s, 8.6, yy, 4.15, 1.0, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
    txt(s, 8.78, yy + 0.08, 3.9, 0.35, t, 12.5, NAVY, True)
    txt(s, 8.78, yy + 0.45, 3.85, 0.5, d, 11, INK)
    yy += 1.12
arrow(s, 7.05, 1.86, 0.35, 0.3, NAVY2)

# =====================================================================
# 10. SYSTEM MODULES
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 10, "System Modules", "Function-by-function breakdown of the app")
mods2 = [
    ("Authentication & Accounts", "Login with FY/SY/TY year selector · Create student account (instant) · Staff self-registration → HOD approval · HOD accounts system-created only", GREEN),
    ("Publishing (Notices/Assignments/News)", "One-click publish with title, details and camera/gallery image · Edit & delete for authors and HOD · Instant search across every tab", ORANGE),
    ("Attendance", "Staff opens a session → verifies each student Present/Absent (with verifier name) → 'Upload final attendance' locks the record · Students see live status", NAVY2),
    ("Learning Hub & Certificate Locker", "Shared learning resources with links & images · Students mark completion · Private certificates with photo, issuer, date — visible to its owner only", RED),
    ("Complaint Box", "9 report categories · Anonymous to staff, real name for HOD · Automatic spam scoring (URLs, ALL-CAPS, repetition) hides flagged items from staff", YELLOW),
    ("Users, Profile & Offline", "HOD: pending staff approvals, add/remove staff & students, disable · Profile with logout · Offline mode: read everything; queued posts auto-upload", NAVY),
]
pos = [(0.6, 1.95), (6.75, 1.95), (0.6, 3.6), (6.75, 3.6), (0.6, 5.25), (6.75, 5.25)]
for (t, d, c), (x, y) in zip(mods2, pos):
    box(s, x, y, 5.95, 1.5, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, c)
    box(s, x + 0.02, y + 0.02, 0.1, 1.46, MSO_SHAPE.RECTANGLE, c)
    txt(s, x + 0.28, y + 0.08, 5.55, 0.35, t, 13.5, NAVY, True)
    txt(s, x + 0.28, y + 0.48, 5.5, 0.95, d, 11.3, INK)

# =====================================================================
# 11. APP WALKTHROUGH (SCREENSHOTS)
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 11, "App Walkthrough (Screenshots)", "Actual screens from SIOT Connect v1.2")
shots = [
    ("glass-01-login.png", "Login — FY/SY/TY selector,\ncollege header, animated logo"),
    ("glass-02-hod-home.png", "HOD dashboard — glass stats,\nlatest news, activity log"),
    ("glass-04-student-complaint.png", "Student complaint box —\nanonymous, categories, spam flag"),
]
sx = 0.62
for fn, cap in shots:
    img = s.shapes.add_picture(os.path.join(BASE, 'shots', fn), In(sx), In(1.9), height=In(4.55))
    img.left = In(sx)
    box(s, sx - 0.02, 1.88, 3.96, 4.6, MSO_SHAPE.RECTANGLE, None, SKY)
    box(s, sx, 6.62, 3.92, 0.55, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2)
    txt(s, sx + 0.08, 6.66, 3.8, 0.5, cap, 11, WHITE, False, PP_ALIGN.CENTER)
    sx += 4.1

# =====================================================================
# 12. ADVANTAGES & DISADVANTAGES
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 12, "Advantages & Disadvantages", "Honest assessment of the system")
box(s, 0.6, 1.72, 5.95, 5.2, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0xE7, 0xF6, 0xE9), GREEN)
txt(s, 0.85, 1.85, 5.5, 0.4, "✔  ADVANTAGES", 16, GREEN, True)
bullets(s, 0.85, 2.35, 5.55, 4.4, [
    "One app for the whole campus — no juggling of groups and portals",
    "Offline-first: complete reading + queued posting without internet",
    "Anti-proxy attendance: dual-step verification and final record",
    "Anonymous complaints — protects students, HOD keeps accountability",
    "Automatic spam detection keeps the report box clean",
    "Strict role + department data isolation (privacy by design)",
    "Very light (~4 MB APK) — installs on any Android 8+ device",
    "HOD approval gate prevents fake staff accounts",
], 12.5, INK, 5, "✔", GREEN)
box(s, 6.75, 1.72, 5.95, 5.2, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0xFD, 0xEC, 0xEC), RED)
txt(s, 7.0, 1.85, 5.5, 0.4, "✘  DISADVANTAGES / LIMITATIONS", 15.5, RED, True)
bullets(s, 7.0, 2.35, 5.55, 4.4, [
    "Data lives per device — a production rollout needs a central cloud sync backend",
    "Depends on the Android WebView runtime (very old devices may differ slightly)",
    "iOS build not included in this phase (Capacitor supports it as future work)",
    "Staff self-registration waits for HOD — approvals are manual",
    "Offline queue grows unbounded on very long disconnects",
    "Debug-signed APK — Play Store distribution needs a signed release build",
], 12.5, INK, 6, "✘", RED)

# =====================================================================
# 13. CONCLUSION
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 13, "Conclusion", "Summary and future scope")
txt(s, 0.75, 1.75, 11.9, 2.4, [
    ("SIOT Connect ", {'bold': True, 'color': NAVY}),
    ("turns a scattered campus into one connected, trustworthy and offline-ready mobile experience. "
     "It cleanly separates three roles and five departments, makes attendance verifiable, protects "
     "complainants while keeping the HOD accountable, filters spam automatically, and keeps the app "
     "fully usable without the internet — everything wrapped in a single native Android APK with a "
     "modern glassmorphism interface and an animated institute logo.", {}),
], 15)
box(s, 0.75, 4.15, 11.83, 2.75, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 1.0, 4.27, 11.2, 0.4, "Future scope", 15, NAVY, True)
bullets(s, 1.0, 4.72, 11.5, 2.1, [
    "Cloud backend (Firebase / Node server) for true multi-device sync and backups",
    "Push notifications for notices, assignment deadlines and approvals",
    "Timetable + internal marks module; biometric/QR attendance option",
    "Analytics dashboards for HOD (attendance, complaint trends)",
    "iOS and desktop builds from the same codebase",
], 13, INK, 5, "→", NAVY2)

# =====================================================================
# 14. REFERENCES
# =====================================================================
s = prs.slides.add_slide(BLANK)
header(s, 14, "References", "Sources consulted")
refs = [
    "MDN Web Docs — Progressive Web Apps (service workers, cache storage): developer.mozilla.org",
    "W3C — Service Workers Specification, W3C Recommendation",
    "Capacitor Documentation (Ionic) — Native runtime & Android build: capacitorjs.com/docs",
    "Android Developers — App fundamentals, packaging & publishing: developer.android.com",
    "Google Developers — Web Fundamentals: Offline-first patterns & storage",
    "OWASP Mobile Top 10 (2024) — Mobile security risks & mitigations: owasp.org",
    "Bass, L., Clements, P., Kazman, R., Software Architecture in Practice, Addison-Wesley",
    "Pressman, R. S., Maxim, B. R., Software Engineering: A Practitioner's Approach, McGraw-Hill",
    "Sedu, N., Ubaldi, V., 'Spam detection heuristics: scoring based on keywords & patterns'",
    "Saraswati Institute of Technology, Kharghar — Institute profile, logo and academic guidelines",
]
bullets(s, 0.85, 1.95, 11.7, 4.9, [(f"[{i+1}]  {r}", None) for i, r in enumerate(refs)],
        13, INK, 8, "»", NAVY2)
txt(s, 0.75, 6.95, 12.0, 0.4, "Project Guide:  Prof. Jyoti Shinde   |   Department of Information Technology, SIOT Kharghar",
    13, NAVY, True)

# =====================================================================
# 15. THANK YOU
# =====================================================================
s = prs.slides.add_slide(BLANK)
slide_bg(s, NAVY)
box(s, 0.4, 0.35, 12.53, 6.7, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2, SKY)
s.shapes.add_picture(os.path.join(BASE, 'icon-512.png'), In(5.72), In(1.5), height=In(1.9))
txt(s, 0.7, 3.75, 11.93, 0.9, "THANK  YOU", 44, WHITE, True, PP_ALIGN.CENTER)
txt(s, 0.7, 4.75, 11.93, 0.5, "SIOT CONNECT — Your College. Your Information. All in One Place.", 16, SKY, False, PP_ALIGN.CENTER)
txt(s, 0.7, 5.35, 11.93, 0.5, "Guide: Prof. Jyoti Shinde  ·  Kadu Pratham · Bhosale Mayur · Bhoir Anuj · Thakare Akash",
    13.5, RGBColor(0xBF, 0xD8, 0xF2), False, PP_ALIGN.CENTER)

out = os.path.join(BASE, "SIOT-Connect-Presentation.pptx")
prs.save(out)
print("saved:", out)
print("slides:", len(prs.slides._sldIdLst))
