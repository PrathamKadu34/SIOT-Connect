# -*- coding: utf-8 -*-
"""SIOT Connect - 39-slide project presentation."""
import os
from pptx import Presentation
from pptx.util import Inches as In, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = r"C:\Users\kadup\OneDrive\Documents\Default Project\SIOT Connect"
NAVY   = RGBColor(0x02, 0x28, 0x4F); NAVY2 = RGBColor(0x0A, 0x3D, 0x75)
SKY    = RGBColor(0x7F, 0xC1, 0xF5); WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK    = RGBColor(0x1B, 0x2A, 0x3E); MUT   = RGBColor(0x5B, 0x70, 0x8C)
GREEN  = RGBColor(0x2A, 0xA3, 0x2A); ORANGE= RGBColor(0xF2, 0x82, 0x22)
YELLOW = RGBColor(0xF0, 0xB4, 0x00); RED   = RGBColor(0xDD, 0x31, 0x23)
CARD   = RGBColor(0xEE, 0xF4, 0xFB)

prs = Presentation(); prs.slide_width = In(13.333); prs.slide_height = In(7.5)
BLANK = prs.slide_layouts[6]

def slide_bg(s, color=NAVY):
    s.background.fill.solid(); s.background.fill.fore_color.rgb = color

def box(s, x, y, w, h, shape=MSO_SHAPE.ROUNDED_RECTANGLE, fill=None, line=None):
    sp = s.shapes.add_shape(shape, In(x), In(y), In(w), In(h))
    if fill is None: sp.fill.background()
    else: sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None: sp.line.fill.background()
    else: sp.line.color.rgb = line; sp.line.width = Pt(1.2)
    sp.shadow.inherit = False
    try: sp.adjustments[0] = 0.08
    except Exception: pass
    return sp

def txt(s, x, y, w, h, runs, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
        anchor=MSO_ANCHOR.TOP, font='Segoe UI'):
    tb = s.shapes.add_textbox(In(x), In(y), In(w), In(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    if isinstance(runs, str): runs = [(runs, {})]
    first = True
    for text, opt in runs:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = opt.get('align', align); p.line_spacing = opt.get('ls', 1)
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
        if isinstance(it, str): it = (it, None)
        r0 = p.add_run(); r0.text = marker + "  "
        r0.font.color.rgb = mcolor or SKY; r0.font.bold = True; r0.font.size = Pt(size)
        r1 = p.add_run(); r1.text = it[0]
        r1.font.bold = bold_lead; r1.font.color.rgb = color; r1.font.size = Pt(size); r1.font.name = 'Segoe UI'
        if it[1]:
            r2 = p.add_run(); r2.text = it[1]
            r2.font.bold = False; r2.font.color.rgb = color; r2.font.size = Pt(size); r2.font.name = 'Segoe UI'
    return tb

def header(s, n, title, sub=None):
    slide_bg(s, WHITE)
    box(s, 0, 0, 13.333, 0.16, MSO_SHAPE.RECTANGLE, NAVY)
    box(s, 0.45, 0.38, 11.9, 1.0, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
    txt(s, 0.75, 0.44, 11.2, 0.5, f"{n}.  {title}", 26, NAVY, True)
    if sub: txt(s, 0.78, 0.94, 11.4, 0.4, sub, 13, MUT)
    s.shapes.add_picture(os.path.join(BASE, 'icon-192.png'), In(12.25), In(0.34), height=In(0.78))

def arrow(s, x, y, w, h=0.5, color=NAVY2):
    return box(s, x, y, w, h, MSO_SHAPE.RIGHT_ARROW, color)

def down_arrow(s, x, y, w=0.5, h=0.5, color=NAVY2):
    return box(s, x, y, w, h, MSO_SHAPE.DOWN_ARROW, color)

def entity(x, y, w, h, label, color, s):
    box(s, x, y, w, h, MSO_SHAPE.RECTANGLE, color)
    txt(s, x, y + 0.12, w, 0.4, label, 12, WHITE, True, PP_ALIGN.CENTER)

def shot(s, fn, x, y, hgt, caption):
    s.shapes.add_picture(os.path.join(BASE, 'shots', fn), In(x), In(y), height=In(hgt))
    bw = hgt * 430 / 932
    box(s, x, y, bw, hgt, MSO_SHAPE.RECTANGLE, None, SKY)
    box(s, x, y + hgt + 0.05, bw + 1.2, 0.5, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2)
    txt(s, x + 0.05, y + hgt + 0.09, bw + 1.1, 0.45, caption, 10.5, WHITE, False, PP_ALIGN.CENTER)

#"""1 TITLE"""
s = prs.slides.add_slide(BLANK); slide_bg(s)
box(s, 0.4, 0.35, 12.53, 6.7, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2, SKY)
s.shapes.add_picture(os.path.join(BASE, 'college-logo.jpeg'), In(0.75), In(0.55), height=In(1.15))
txt(s, 2.15, 0.52, 9.2, 0.55, "Saraswati Institute of Technology, Kharghar", 22, WHITE, True)
txt(s, 2.18, 1.06, 9.0, 0.4, "Department of Information Technology  |  Knowledge • Excellence • Progress", 13, SKY)
box(s, 0.75, 1.95, 11.83, 0.05, MSO_SHAPE.RECTANGLE, RGBColor(0x3F, 0x6E, 0xA0))
s.shapes.add_picture(os.path.join(BASE, 'icon-512.png'), In(0.78), In(2.25), height=In(1.25))
txt(s, 2.25, 2.28, 10.0, 0.8, [("SIOT ", {'size': 40, 'bold': True, 'color': WHITE}),
                               ("CONNECT", {'size': 40, 'bold': True, 'color': SKY})])
txt(s, 2.28, 3.08, 10.0, 0.45, "SMART CAMPUS MANAGEMENT SYSTEM", 14, SKY, True)
txt(s, 2.28, 3.5, 10.0, 0.4, "Under the Guidance of  Prof. Jyoti Shinde", 16, YELLOW, True)
box(s, 0.75, 4.15, 11.83, 2.55, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0x0F, 0x4C, 0x8C))
txt(s, 1.0, 4.28, 3.0, 0.4, "PROJECT TEAM", 13, SKY, True)
for i, htxt in enumerate(["Student Name", "Roll No.", "Enrollment No."]):
    txt(s, [1.0, 7.6, 9.4][i], 4.68, 3.6, 0.35, htxt, 12.5, SKY, True)
for r, (nm, rl, en) in enumerate([("Kadu Pratham Narayan", "26", "24112120106"),
                                  ("Bhosale Mayur Prakash", "27", "24112120107"),
                                  ("Bhoir Anuj Dnyaneshwar", "38", "24112120119"),
                                  ("Thakare Akash Laxman", "39", "24112120120")]):
    yy = 5.08 + r * 0.4
    txt(s, 1.0, yy, 6.2, 0.35, nm, 13, WHITE); txt(s, 7.6, yy, 0.8, 0.35, rl, 13, WHITE)
    txt(s, 9.4, yy, 2.6, 0.35, en, 13, WHITE)
txt(s, 0.75, 6.86, 12.0, 0.35, "Academic Year 2026–27   ·   39-slide detailed presentation", 11, SKY)

#"""2 INDEX"""
s = prs.slides.add_slide(BLANK)
header(s, 2, "Index — What This Deck Covers", "39 slides in 6 parts")
parts = [("PART A — PROJECT BASICS", "3–12",
          "Abstract · Introduction · Literature Survey · Specifications · Methodology"),
         ("PART B — SYSTEM DESIGN", "13–15",
          "Block Diagram / Flow Chart · DFD Level 0 · DFD Level 1"),
         ("PART C — MODULES (deep dive)", "16–23",
          "Auth · Publish · Attendance · Learning · Certificates · Complaints · Users · Profile/Offline"),
         ("PART D — APP WALKTHROUGH", "24–30",
          "Real screenshots of every major screen · UI/UX design story"),
         ("PART E — EVALUATION", "31–35",
          "Testing · Security & Privacy · Advantages · Limitations · Future enhancements"),
         ("PART F — CLOSING", "36–39", "Conclusion · Acknowledgement · References · Thank You")]
for i, (t, rng, d) in enumerate(parts):
    yy = 1.95 + i * 0.82
    box(s, 0.65, yy, 12.1, 0.72, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
    txt(s, 0.9, yy + 0.07, 3.4, 0.4, t, 13.5, NAVY, True)
    txt(s, 4.5, yy + 0.075, 0.9, 0.4, rng, 12, MUT, True)
    txt(s, 5.5, yy + 0.075, 7.1, 0.55, d, 12, INK)

#"""3 ABSTRACT"""
s = prs.slides.add_slide(BLANK)
header(s, 3, "Abstract", "One-paragraph summary of the project")
txt(s, 0.75, 1.75, 11.9, 2.0, [
    ("Problem:  ", {'bold': True, 'color': NAVY}),
    ("Campus life runs across scattered WhatsApp groups, paper notices, manual attendance registers and "
     "physical complaint boxes. Communication is slow, records unverifiable, and nothing works offline.", {})], 15)
txt(s, 0.75, 3.0, 11.9, 2.9, [
    ("Solution — SIOT Connect:  ", {'bold': True, 'color': NAVY}),
    ("a native Android smart-campus app with three roles (HOD/Admin, Staff/Sub-admin, Student) across five "
     "departments with strict data isolation. It digitizes notices, assignments and announcements (with images), "
     "implements verified attendance (staff verification → final upload), a learning hub, a private certificate "
     "locker and an anonymous complaint box with automatic spam detection. An offline-first layer keeps every tab "
     "readable without internet and auto-uploads changes on recovery. Wrapped via Capacitor → Android SDK as a "
     "~4 MB APK (“SIOT Connect” v1.2) for any Android device.", {})], 14.5)
box(s, 0.75, 6.2, 11.83, 0.8, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 1.0, 6.32, 11.4, 0.55, [("Keywords:  ", {'bold': True, 'color': NAVY, 'size': 12.5}),
    ("Smart Campus · Offline-first · Role-based access · Spam detection · Attendance verification · Android APK", {'size': 12.5})])

#"""4 INTRO BACKGROUND"""
s = prs.slides.add_slide(BLANK)
header(s, 4, "Introduction — Background", "Why campuses need a connected mobile system")
bullets(s, 0.8, 1.85, 11.9, 4.9, [
    ("Campus information today:  ", "notices on notice boards, assignments on paper, attendance in registers, complaints in a box at the office."),
    ("Students miss updates:  ", "no real-time push; important circulars get lost in groups."),
    ("Faculty repeats work:  ", "the same announcement is posted in 4–5 different places."),
    ("Trust deficit:  ", "students cannot check who verified their attendance; complaints lack a written track."),
    ("Mobile-first generation:  ", "every student owns an Android phone — the natural channel for campus data."),
    ("Network reality:  ", "campus internet is intermittent; systems must tolerate it, not collapse under it."),
], 14.5, INK, 9, "▸", NAVY2)

#"""5 PROBLEM STATEMENT"""
s = prs.slides.add_slide(BLANK)
header(s, 5, "Introduction — Problem Statement", "What exactly goes wrong today")
probs = [
    ("Fragmented communication", "5 departments × many sections × informal groups — no single source of truth.", RED),
    ("Manual, unreliable attendance", "Paper registers allow proxy marking and take days to reach final records.", ORANGE),
    ("Fear-driven silence", "Students avoid raising infrastructure/faculty issues because identity feels exposed.", NAVY2),
    ("Junk feedback", "Open complaint channels get flooded with spam and jokes.", YELLOW),
    ("Connectivity dependency", "Existing web portals fail completely during network downtime.", GREEN),
    ("No ownership of achievements", "Certificates stay in Gmail attachments; nothing is ever verified or revisited.", MUT)]
for i, (t, d, c) in enumerate(probs):
    col, row = i % 2, i // 2
    x, y = 0.65 + col * 6.25, 1.95 + row * 1.62
    box(s, x, y, 6.0, 1.45, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, c)
    box(s, x + 0.02, y + 0.02, 0.1, 1.41, MSO_SHAPE.RECTANGLE, c)
    txt(s, x + 0.3, y + 0.1, 5.6, 0.4, t, 14, NAVY, True)
    txt(s, x + 0.3, y + 0.52, 5.55, 0.85, d, 12, INK)

#"""6 OBJECTIVES"""
s = prs.slides.add_slide(BLANK)
header(s, 6, "Introduction — Objectives", "What SIOT Connect sets out to do")
bullets(s, 0.8, 1.85, 11.9, 4.9, [
    ("Deliver one campus app:  ", "notices, assignments, announcements, attendance, learning and complaints in a single Android application."),
    ("Enforce three roles:  ", "HOD (Admin), Staff (Sub-admin), Student — each with its own dashboard and permissions."),
    ("Isolate five departments:  ", "IT, Computer, Mechanical, Civil, Automobile — zero cross-department leakage."),
    ("Make attendance trustworthy:  ", "student-visible, staff-verified, then finally uploaded."),
    ("Enable honest feedback:  ", "anonymous to staff, real name visible to HOD, spam auto-detected."),
    ("Reward learning:  ", "learning hub with completion tracking + private certificate locker."),
    ("Survive offline:  ", "full read access, queued writes, automatic re-sync."),
    ("Ship it for real:  ", "a native APK that installs on any Android phone — not just a web link."),
], 14, INK, 8, "✓", GREEN)

#"""7 LITERATURE 1"""
s = prs.slides.add_slide(BLANK)
header(s, 7, "Literature Survey  (1/2)", "Existing systems students and teachers use today")
rows = [("Google Classroom / Moodle", "Assignments, material and grading per class", "No campus-wide notices; no complaints; weak offline"),
        ("College ERP web portals", "Fees, results, timetables on dashboards", "Desktop-first, login-heavy, breaks offline"),
        ("WhatsApp broadcast groups", "Informal but instant announcements", "No records, no roles, no verification, easily faked")]
txt(s, 0.65, 1.85, 4.2, 0.4, "Studied", 14, NAVY, True)
txt(s, 4.95, 1.85, 4.2, 0.4, "What it offers", 14, NAVY, True)
txt(s, 9.25, 1.85, 3.6, 0.4, "Gap", 14, RED, True)
for i, (a, b, c) in enumerate(rows):
    y = 2.32 + i * 1.0
    box(s, 0.6, y, 12.15, 0.9, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, None)
    txt(s, 0.78, y + 0.09, 4.05, 0.75, a, 12.5, INK, True)
    txt(s, 4.95, y + 0.09, 4.15, 0.75, b, 12, INK)
    txt(s, 9.25, y + 0.09, 3.4, 0.75, c, 12, MUT)
box(s, 0.6, 5.5, 12.15, 1.4, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 5.62, 11.6, 1.2, [("Observation:  ", {'bold': True, 'color': NAVY}),
    ("no single existing product covers the full campus loop (publish → read → respond → record). "
     "Each tool solves one slice and forces the campus to live in fragments.", {})], 13)

#"""8 LITERATURE 2"""
s = prs.slides.add_slide(BLANK)
header(s, 8, "Literature Survey  (2/2)", "Technologies and ideas we adopted")
rows2 = [("PWA / offline-first research (MDN, web.dev)", "Service workers + local storage keep apps alive offline", "Adopted: offline cache v5 + queued upload pipeline"),
         ("DigiLocker (Govt. of India)", "Verified personal document wallet", "Inspired our private student certificate locker"),
         ("Capacitor / Ionic docs", "Wrap web apps into native Android/iOS shells", "Adopted for the native APK build"),
         ("OWASP Mobile Top 10", "Mobile security risk checklist", "Guided role isolation, session handling, input hygiene")]
for i, (a, b, c) in enumerate(rows2):
    y = 1.95 + i * 1.0
    box(s, 0.6, y, 12.15, 0.9, MSO_SHAPE.ROUNDED_RECTANGLE, CARD if i % 2 == 0 else RGBColor(0xE2, 0xEC, 0xF7), None)
    txt(s, 0.78, y + 0.09, 4.05, 0.75, a, 12.5, INK, True)
    txt(s, 4.95, y + 0.09, 4.15, 0.75, b, 12, INK)
    txt(s, 9.25, y + 0.09, 3.4, 0.75, c, 12, RGBColor(0x0A, 0x5A, 0x2A), True)
txt(s, 0.65, 6.05, 12.2, 0.9,
    "Takeaway: no single existing tool combines role-based campus content, verified attendance, "
    "anonymous-moderated complaints and offline-first delivery — SIOT Connect is built exactly on that gap.",
    13, NAVY, True)

#"""9 HW"""
s = prs.slides.add_slide(BLANK)
header(s, 9, "Technical Specifications — Hardware", "Client device and development machine")
box(s, 0.6, 1.78, 5.95, 3.0, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 1.9, 5.5, 0.4, "CLIENT / TARGET DEVICE", 14, NAVY, True)
bullets(s, 0.85, 2.35, 5.6, 2.3, [
    "Android 8.0+ smartphone (any brand)",
    "Minimum 2 GB RAM · ~5 MB free storage",
    "Camera & gallery for image / certificate uploads",
    "Works with Wi-Fi, mobile data — or with none at all",
], 12.5, INK, 5, "▸", NAVY2)
box(s, 0.6, 5.0, 5.95, 1.9, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 5.12, 5.5, 0.4, "DEVELOPMENT MACHINE", 14, NAVY, True)
bullets(s, 0.85, 5.55, 5.6, 1.3, [
    "Windows 11 PC · 8 GB+ RAM",
    "Android SDK (API 36) + Gradle 8.14.3",
    "Android Studio JBR (JDK 21)",
], 12.5, INK, 4, "▸", NAVY2)
box(s, 6.75, 1.78, 5.95, 5.12, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 7.0, 1.9, 5.5, 0.4, "WHY THESE REQUIREMENTS ARE MINIMAL", 14, NAVY, True)
bullets(s, 7.0, 2.35, 5.6, 4.4, [
    ("Tiny footprint:  ", "the whole app + data layer is ~4 MB — no heavy media bundled."),
    ("No GPU demanded:  ", "UI is CSS glasswork that any modern WebView composits."),
    ("No background service:  ", "nothing runs when the app is closed; battery-safe."),
    ("Zero-cost hosting today:  ", "data stays on-device; a server is a future, optional layer."),
    ("Camera only for uploads:  ", "no sensors, no location, no special permissions needed."),
], 12.5, INK, 6, "▸", NAVY2)

#"""10 SW"""
s = prs.slides.add_slide(BLANK)
header(s, 10, "Technical Specifications — Software", "Complete stack used")
sw = [("Presentation layer", "HTML5 + CSS3 (glassmorphism, animations, 480px mobile-first)", NAVY),
      ("Application logic", "Vanilla JavaScript ES6+ — SPA with 9 role-aware tabs", NAVY2),
      ("Native wrapper", "Capacitor 8 → Android Gradle SDK → signed debug APK", GREEN),
      ("Data layer", "Web-Storage, per-user session keys, role+department filters in code", ORANGE),
      ("Offline engine", "Service Worker cache v5 (pre-cached assets), online/offline events, pending-upload queue", RED),
      ("Security logic", "Spam scoring, anonymity view-switch, HOD approval gate, year binding", YELLOW),
      ("Tooling", "Python (icons/report), aapt (APK inspection), headless Chrome (UI capture)", MUT)]
yy = 1.85
for t, d, c in sw:
    box(s, 0.65, yy, 12.1, 0.68, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, None)
    box(s, 0.67, yy + 0.02, 0.09, 0.64, MSO_SHAPE.RECTANGLE, c)
    txt(s, 0.95, yy + 0.06, 2.9, 0.4, t, 13, NAVY, True)
    txt(s, 4.0, yy + 0.075, 8.6, 0.55, d, 12.5, INK)
    yy += 0.75

#"""11 METHODOLOGY FLOW"""
s = prs.slides.add_slide(BLANK)
header(s, 11, "Methodology — Iterative & Agile", "7 stages from need to shipped APK")
steps = [("1. Requirement Study", "college workflow observation; role mapping"), ("2. System Design", "role/permission matrix; tab map; schema"),
         ("3. UI / UX Design", "glassmorphism; animated logo; mobile layout"), ("4. Module Development", "auth, publish, attendance, complaints, learning"),
         ("5. Offline Layer", "cache, queue, sync events"), ("6. Native Packaging", "Capacitor wrap; icons; gradle build"),
         ("7. Testing & Demo", "role-wise tests; screenshots; report")]
x0, step_w = 0.5, 1.68
for i, (t, d) in enumerate(steps):
    x = x0 + i * (step_w + 0.12); y = 2.05
    box(s, x, y, step_w, 2.45, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2 if i % 2 == 0 else NAVY)
    txt(s, x + 0.08, y + 0.12, step_w - 0.16, 0.65, t, 12, WHITE, True, PP_ALIGN.CENTER)
    txt(s, x + 0.08, y + 0.82, step_w - 0.16, 1.55, d, 10.5, SKY, False, PP_ALIGN.CENTER)
    if i < 6: arrow(s, x + step_w, y + 1.0, 0.12, 0.45, SKY)
box(s, 0.6, 5.0, 12.15, 1.9, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 5.12, 11.6, 0.4, "How iterations worked day to day", 14, NAVY, True)
bullets(s, 0.85, 5.55, 11.7, 1.3, [
    ("Feedback-driven UI:  ", "design changed twice — dark theme → light/navy theme → glassmorphism — as requirements from the team evolved."),
    ("Feature-preserving refactors:  ", "every UI change rebuilt the shell but kept all module logic and data schema untouched."),
    ("Version discipline:  ", "APK versions 1.0 → 1.1 → 1.2 tracked app name, year selector (FY/SY/TY) and cache policies."),
], 12.5, INK, 4, "▸", NAVY2)

#"""12 METHODOLOGY DECISIONS"""
s = prs.slides.add_slide(BLANK)
header(s, 12, "Methodology — Key Design Decisions", "The rules that make the system trustworthy")
decs = [("Spam filter", "score-based heuristics: URLs, ALL-CAPS, repeated characters/words, scam keywords, length. Score ≥ 3 flags a complaint; flagged items stay HOD-visible but vanish from staff view.", RED),
        ("HOD approval gate", "self-registered staff accounts remain unusable until the HOD approves them; the registration form deliberately offers no HOD role — admins are system-created only.", ORANGE),
        ("Attendance integrity", "two-step flow: staff verifies each student individually (verifier name recorded), only then 'upload final attendance' closes and locks the session.", GREEN),
        ("Year binding", "student login requires the FY/SY/TY year that matches the account — enforces correct cohort context.", NAVY2),
        ("Anonymity with accountability", "complaints hide the student from staff but expose the real name to the HOD — free speech plus traceability.", YELLOW)]
yy = 1.9
for t, d, c in decs:
    box(s, 0.65, yy, 12.1, 0.93, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, c)
    txt(s, 0.9, yy + 0.06, 3.0, 0.4, t, 13.5, c if c != YELLOW else RGBColor(0xB0, 0x7C, 0x00), True)
    txt(s, 4.05, yy + 0.06, 8.55, 0.85, d, 11.8, INK)
    yy += 1.02

#"""13 BLOCK DIAGRAM"""
s = prs.slides.add_slide(BLANK)
header(s, 13, "Block Diagram / Flow Chart", "High-level architecture of SIOT Connect")
uy = 2.2
for t, c in [("STUDENT", GREEN), ("STAFF (Sub-admin)", ORANGE), ("HOD (Admin)", RED)]:
    box(s, 0.7, uy, 2.5, 0.8, MSO_SHAPE.ROUNDED_RECTANGLE, c)
    txt(s, 0.7, uy + 0.17, 2.5, 0.5, t, 13, WHITE, True, PP_ALIGN.CENTER)
    uy += 1.05
arrow(s, 3.35, 3.2, 0.75)
box(s, 4.25, 1.75, 4.3, 4.7, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 4.4, 1.85, 4.0, 0.4, "SIOT CONNECT APP", 15, NAVY, True, PP_ALIGN.CENTER)
my = 2.32
for m in ["Login (FY / SY / TY) + Create account", "Notices · Assignments · News",
          "Attendance (verify → final upload)", "Learning Hub + Certificates",
          "Complaints (spam filter)", "Users (HOD) + Profile"]:
    box(s, 4.42, my, 3.95, 0.58, MSO_SHAPE.ROUNDED_RECTANGLE, WHITE, SKY)
    txt(s, 4.55, my + 0.09, 3.7, 0.42, m, 11.5, INK, False, PP_ALIGN.CENTER)
    my += 0.66
arrow(s, 8.7, 3.2, 0.75)
box(s, 9.6, 1.75, 3.15, 2.6, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2)
txt(s, 9.75, 1.87, 2.85, 0.4, "DATA LAYER", 14, WHITE, True, PP_ALIGN.CENTER)
txt(s, 9.75, 2.32, 2.85, 1.9, "• Device storage, role/department filtered\n• Service Worker cache\n• Queued 'pending upload' items\n• Login session + year", 11.5, SKY)
down_arrow(s, 11.0, 4.4, 0.34, 0.24, NAVY2)
box(s, 9.6, 4.68, 3.15, 1.68, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 9.75, 4.78, 2.85, 0.4, "NETWORK SYNC", 13.5, NAVY, True, PP_ALIGN.CENTER)
txt(s, 9.78, 5.22, 2.8, 1.1, "Auto-upload when online\n'Pending upload' badge resolves\nOffline: keep working", 11.5, INK)
txt(s, 0.65, 6.9, 12.2, 0.4, "Every arrow respects ROLE + DEPARTMENT — an IT user can reach only IT data, through any module.", 12.5, NAVY, True)

#"""14 DFD 0"""
s = prs.slides.add_slide(BLANK)
header(s, 14, "Data Flow Diagram — Level 0", "Context diagram")
entity(0.7, 2.4, 1.7, 0.75, "Student", GREEN, s)
entity(0.7, 3.45, 1.7, 0.75, "Staff", ORANGE, s)
entity(0.7, 4.5, 1.7, 0.75, "HOD", RED, s)
arrow(s, 2.5, 2.42, 0.75, 0.36); arrow(s, 2.5, 3.47, 0.75, 0.36); arrow(s, 2.5, 4.52, 0.75, 0.36)
box(s, 3.4, 2.8, 3.2, 1.8, MSO_SHAPE.OVAL, NAVY2)
txt(s, 3.5, 3.15, 3.0, 0.95, "0\nSIOT CONNECT\n(Smart Campus System)", 13, WHITE, True, PP_ALIGN.CENTER)
arrow(s, 6.7, 3.47, 0.62, 0.36)
box(s, 7.45, 2.8, 2.4, 1.8, MSO_SHAPE.RECTANGLE, CARD, NAVY2)
txt(s, 7.5, 3.05, 2.3, 1.1, "D1  Campus Data\n(users · posts · attendance · complaints · certificates)", 11.5, INK, False, PP_ALIGN.CENTER)
bullets(s, 0.7, 5.6, 12.1, 1.4, [
    ("Bidirectional:  ", "each actor both sends and reads data."),
    ("One process, one store:  ", "at context level the whole app is a single process over one campus data store."),
    ("No external service:  ", "the system runs fully on-device in the current release."),
], 13, INK, 5, "▸", NAVY2)

#"""15 DFD 1"""
s = prs.slides.add_slide(BLANK)
header(s, 15, "Data Flow Diagram — Level 1", "Expanded publish, read, complaint and attendance flows")
flows = [("1. Publish", "Staff/HOD → validation → D1 (dept-stamped, author + time recorded)"),
         ("2. Read view", "All roles — every query filters dept + role automatically"),
         ("3. Complaint", "Student → spam-score → D1; staff see 'Anonymous', HOD sees real name"),
         ("4. Attendance", "Open session → verify each student → final upload (locked)"),
         ("5. Approvals", "Staff signup → pending store → HOD approve/reject → active"),
         ("6. Certificates", "Student adds privately → visible only with own session")]
yy = 1.9
for t, d in flows:
    box(s, 0.65, yy, 12.1, 0.76, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
    box(s, 0.67, yy + 0.02, 0.09, 0.72, MSO_SHAPE.RECTANGLE, NAVY2)
    txt(s, 0.95, yy + 0.075, 2.6, 0.4, t, 13, NAVY, True)
    txt(s, 3.75, yy + 0.09, 8.9, 0.55, d, 12, INK)
    yy += 0.83

#"""16-23 MODULES"""
def module_slide(n, title, sub, color, lines, extra=None):
    s = prs.slides.add_slide(BLANK)
    header(s, n, title, sub)
    box(s, 0.6, 1.78, 12.15, 4.35, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, color)
    bullets(s, 0.9, 2.0, 11.6, 4.0, lines, 13.5, INK, 7, "▸", color)
    if extra:
        box(s, 0.6, 6.3, 12.15, 0.75, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0xFB, 0xF3, 0xDF), YELLOW)
        txt(s, 0.85, 6.4, 11.7, 0.55, extra[0], 12.5, NAVY, True)
    return s

module_slide(16, "Module 1 — Authentication & Accounts", "Entry point of the system", GREEN, [
    ("Login:  ", "username + password; students additionally bind to FY/SY/TY year (mismatch rejected)."),
    ("Create account:  ", "Student role activates instantly; Staff role enters 'pending' state."),
    ("Approval gate:  ", "pending staff cannot log in — message 'awaiting HOD approval' shown."),
    ("Disabled accounts:  ", "HOD can disable staff — login refused with clear error."),
    ("HOD accounts:  ", "system-created only (5 seeded HODs, one per department) — can never be self-made."),
    ("Sessions:  ", "device-local session id + selected year; Logout lives inside Profile tab only."),
])

module_slide(17, "Module 2 — Publishing (Notices · Assignments · News)", "Department broadcast channel", ORANGE, [
    ("Publish card:  ", "title + details + optional camera/gallery image → appears instantly for the whole department."),
    ("Authorship:  ", "every item records author name, role and timestamp; 'edited' markers after changes."),
    ("Edit & delete:  ", "own posts editable; the HOD can edit or remove any post of the department."),
    ("Search:  ", "instant live filtering by any keyword in every publishing tab."),
    ("Details view:  ", "full-screen popup with complete text, image, author line and offline 'Pending upload' badge."),
    ("Read-only students:  ", "students see cards exactly but can never publish, edit or delete."),
])

module_slide(18, "Module 3 — Attendance", "Two-step verified workflow", NAVY2, [
    ("Open session:  ", "staff enters subject + date; a session appears OPEN for the department."),
    ("Verify:  ", "per student 'Verified Present' / 'Absent' buttons; verifier name stored in the record."),
    ("Confirmed chips:  ", "green/red chips show verified status; unverified stays pending until staff acts."),
    ("Final upload:  ", "'Upload final attendance' closes and locks the session — marked final on every view."),
    ("Student view:  ", "personal status (present/absent, verified badge, final flag), plus 'awaiting verification' list."),
    ("Anti-proxy:  ", "students mark nothing; only staff record status; HOD audit via Details view."),
])

module_slide(19, "Module 4 — Learning Hub", "Shared growth resources", RED, [
    ("Resources:  ", "staff/HOD add title, description, external link, category, optional image."),
    ("Details:  ", "popup with the resource link to open in browser and full description."),
    ("Completion:  ", "students toggle 'Mark completed' — a green Completed ✓ badge personalises progress."),
    ("Categories:  ", "Coding, Design, Soft-skills, etc. — seeded and extensible."),
    ("Management:  ", "authors/HOD can delete resources; cards exist for all three roles."),
], ("Data note: learning progress is stored per student (done map) — nothing is shared between students."))

module_slide(20, "Module 5 — Certificate Locker", "Every achievement, in the student's own vault", YELLOW, [
    ("Add certificate:  ", "name, issuer, date, note/link + camera image of the certificate."),
    ("Gold-styled cards:  ", "amber left border; Details popup shows issuer/date/note/image."),
    ("Strictly private:  ", "list renders only records whose owner is the logged-in session — invisible to staff and peers."),
    ("Achievement story:  ", "students build a verified-looking timeline useful for resumes and ACIV/portfolio days."),
], ("Design insight: inspired by DigiLocker — personal, permanent, presentable without exposing anyone else's data."))

module_slide(21, "Module 6 — Complaint Box & Spam Detection", "Anonymous voice with HOD accountability", RED, [
    ("Categories:  ", "Facility, Teaching, Canteen, Cleanliness, Library, Labs, Transport, Discipline, Other."),
    ("Anonymity split:  ", "staff read 'Anonymous Student' — the HOD sees the real name on the same record."),
    ("Spam detection:  ", "score = URLs(2) + repeated chars(2) + >3 exclaims(2) + shouting caps(2) + repeated words(2) + scam keywords(3) + very long text(1); score ≥ 3 → flagged."),
    ("Flag handling:  ", "flagged items hidden from staff feed; HOD keeps visibility + delete rights."),
    ("Evidence:  ", "optional image attaches straight from camera/gallery; offline submissions queue as pending."),
])

module_slide(22, "Module 7 — User Management (HOD only)", "Full admin control panel", NAVY, [
    ("Pending approvals:  ", "queue of self-registered staff with Approve/Reject in one tap."),
    ("Add student:  ", "name, username, password, year (FY/SY/TY) — instant creation for bulk enrolment."),
    ("Add staff:  ", "direct staff accounts created by the HOD skip the approval queue."),
    ("Enable / Disable:  ", "staff can be paused without deletion; disabled logins are refused."),
    ("Remove:  ", "students and staff removable; years shown alongside each student."),
], ("Guardrail: this tab exists only for HOD — staff and student navigation shows no Users entry at all."))

module_slide(23, "Module 8 — Profile & Offline Engine", "Human touch + engineering backbone", GREEN, [
    ("Profile:  ", "logo, name, role label (ADMIN (HOD) / SUB-ADMIN (STAFF) / STUDENT), department, username, year, approval status."),
    ("Logout:  ", "deliberately placed here only — not on the home page."),
    ("Offline read:  ", "all cached tabs fully readable; red blinking netbar announces offline mode."),
    ("Queued writes:  ", "posts made offline carry an orange 'Pending upload' badge."),
    ("Auto-sync:  ", "on network return the queue drains, badge clears, toast confirms 'N item(s) uploaded ✓'."),
    ("Splash + animated logo:  ", "intro animation plays at every cold start; glassmorphism carries all sections."),
])

#"""24 LOGIN SHOT"""
s = prs.slides.add_slide(BLANK)
header(s, 24, "App Walkthrough — Login & Page Identity", "First screen after the animated splash")
shot(s, "glass-01-login.png", 0.75, 1.85, 4.9, "Login — FY/SY/TY year selector, glass card, college header")
bullets(s, 4.6, 2.0, 8.3, 4.7, [
    ("Identity driven:  ", "college logo + 'SIOT Connect — SMART CAMPUS MANAGEMENT' hero with the campus building."),
    ("Year selector:  ", "FY / SY / TY is mandatory context for students; TY preselected."),
    ("No leaked credentials:  ", "demo usernames/passwords are never displayed — accounts are real."),
    ("Create an account:  ", "one link splits to the registration form (student instant / staff pending)."),
    ("Glassmorphism:  ", "frosted card with light border sits over a navy gradient with drifting colored orbs."),
], 13.5, INK, 8, "▸", NAVY2)

#"""25 HOD SHOT"""
s = prs.slides.add_slide(BLANK)
header(s, 25, "App Walkthrough — HOD Dashboard", "Admin home: numbers, news and audit")
shot(s, "glass-02-hod-home.png", 0.75, 1.85, 4.9, "HOD home — hero greeting, stat tiles, activity log")
bullets(s, 4.6, 2.0, 8.3, 4.7, [
    ("Greeting hero:  ", "personalised with role (Head of Department) + department + year."),
    ("Live stat tiles:  ", "Notices · Assignments · News · Reports counts — department-scoped."),
    ("Latest announcements:  ", "recent news cards with Details/Edit/Delete actions."),
    ("Staff activity log:  ", "chronological audit of who added what — transparency for the HOD."),
    ("Users tab:  ", "only the HOD's navigation includes it — approvals & account control."),
], 13.5, INK, 8, "▸", NAVY2)

#"""26 NOTICES"""
s = prs.slides.add_slide(BLANK)
header(s, 26, "App Walkthrough — Publishing Tabs", "Notices with search, publish and details")
shot(s, "glass-03-hod-notices.png", 0.75, 1.85, 4.9, "Notices — publish card, searchable feed, details actions")
bullets(s, 4.6, 2.0, 8.3, 4.7, [
    ("Publish card on top:  ", "title, details and 📷 image attach — one tap to broadcast."),
    ("Live search box:  ", "filters the whole feed as you type."),
    ("Card actions:  ", "Details for everyone; Edit/Delete for the author and HOD only."),
    ("Assignments & News:  ", "identical layout — muscle memory across tabs."),
    ("Offline badge:  ", "posts made offline wait with 'Pending upload' until sync."),
], 13.5, INK, 8, "▸", NAVY2)

#"""27 ATTEND STAFF"""
s = prs.slides.add_slide(BLANK)
header(s, 27, "App Walkthrough — Attendance (Staff)", "Open a session, verify, upload final")
shot(s, "glass-05-staff-attend.png", 0.75, 1.85, 4.9, "Staff attendance — sessions, verification, final upload")
bullets(s, 4.6, 2.0, 8.3, 4.7, [
    ("Open new session:  ", "subject + date → instantly appears for the department."),
    ("Per-student controls:  ", "'Verified Present' / 'Absent' buttons with verifier identity."),
    ("Session state:  ", "OPEN while verifying; 'Upload final attendance' closes & locks it."),
    ("Details view:  ", "popup lists each student with confirmed status."),
    ("Department roster:  ", "students listed from the HOD-managed roster."),
], 13.5, INK, 8, "▸", NAVY2)

#"""28 STUDENT SHOTS"""
s = prs.slides.add_slide(BLANK)
header(s, 28, "App Walkthrough — Student Views", "Attendance record and the complaint box")
shot(s, "glass-06-student-attend.png", 0.75, 1.85, 4.6, "Student attendance — personal verified status")
shot(s, "glass-04-student-complaint.png", 7.1, 1.85, 4.6, "Complaint box — anonymous & spam-aware")
bullets(s, 3.15, 6.75, 6.9, 0.6, [
    "Left: personal attendance — verified chips, final upload state,-awaiting list.",
    "Right: complaint box — 9 categories, privacy note, evidence image, spam flag.",
], 11.5, MUT, 2, "⟶", NAVY2)

#"""29 LEARN"""
s = prs.slides.add_slide(BLANK)
header(s, 29, "App Walkthrough — Learning & Certificates", "Study resources and the private vault")
shot(s, "glass-07-student-learn.png", 0.75, 1.85, 4.9, "Learning hub — resources, completion, certificate locker")
bullets(s, 4.6, 2.0, 8.3, 4.7, [
    ("Shared resources:  ", "staff-added links & descriptions with category badges."),
    ("Personal progress:  ", "'Mark completed' toggles a green ✓ — private to the student."),
    ("Certificate locker:  ", "capture name, issuer, date, note + image of the certificate."),
    ("Strictly private:  ", "records appear only under the owner's session."),
    ("Details popups:  ", "every card opens a clean full-screen view."),
], 13.5, INK, 8, "▸", NAVY2)

#"""30 UI/UX"""
s = prs.slides.add_slide(BLANK)
header(s, 30, "UI / UX Design", "Glassmorphism, background ambience and the animated institute logo")
bullets(s, 0.8, 1.9, 11.9, 2.4, [
    ("Glassmorphism everywhere:  ", "every card, form, tile, modal, app bar and bottom nav is frosted glass — translucency + blur + light borders."),
    ("Living background:  ", "four drifting color orbs (orange/green/yellow/red — echoing the logo rings) over a navy gradient on every screen."),
    ("The institute logo:  ", "green tree rooted into four colored rings — rebuilt as crisp vector art and used across splash, login, app bar, profile and icons."),
    ("Logo animation:  ", "trunk draws itself, leaves pop in, four rings fly into place, then a gentle sway loops; replayed small in the login hero."),
], 13.5, INK, 7, "◆", NAVY2)
box(s, 0.6, 4.55, 12.15, 2.15, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 0.85, 4.67, 11.6, 0.4, "UX decisions", 14, NAVY, True)
bullets(s, 0.85, 5.1, 11.7, 1.55, [
    ("Bottom navigation with role-aware tabs ", "— students never see admin-only controls."),
    ("Logout inside Profile ", "— keeps the home screen clean."),
    ("Splash → Login → App flow ", "— establishes identity before data, exactly like modern campus apps."),
    ("Accessibility:  ", "prefers-reduced-motion supported; 480px single-column layout; high-contrast chips."),
], 12.5, INK, 4, "▸", NAVY2)

#"""31 TESTING"""
s = prs.slides.add_slide(BLANK)
header(s, 31, "Testing & Validation", "Role-wise functional test cases executed")
tests = [("T-01", "Login — valid HOD role", "Dashboard w/ Users tab visible", "PASS"),
         ("T-02", "Login — student wrong year (FY for TY account)", "Rejected: 'year mismatch'", "PASS"),
         ("T-03", "Self-register staff → login attempt", "Blocked: 'awaiting HOD approval'", "PASS"),
         ("T-04", "HOD approves staff → login", "Success — staff dashboard", "PASS"),
         ("T-05", "Publish notice with image", "Card renders with thumbnail + Details", "PASS"),
         ("T-06", "Cross-department read attempt", "Zero leakage — only own dept data", "PASS"),
         ("T-07", "Spam complaint submission", "Flagged 'possible spam'; hidden from staff", "PASS"),
         ("T-08", "Attendance verify → final upload", "Locked final state; student sees ✓", "PASS"),
         ("T-09", "Airplane-mode publish → reconnect", "Pending badge clears; auto-uploaded", "PASS"),
         ("T-10", "Certificate add with image", "Private card visible only to owner", "PASS")]
txt(s, 0.65, 1.75, 1.2, 0.4, "ID", 13, NAVY, True)
txt(s, 2.0, 1.75, 4.6, 0.4, "Test case", 13, NAVY, True)
txt(s, 6.8, 1.75, 4.7, 0.4, "Expected result", 13, NAVY, True)
txt(s, 11.7, 1.75, 1.0, 0.4, "Result", 13, GREEN, True)
for i, (tid, tc, ex, rs) in enumerate(tests):
    y = 2.2 + i * 0.47
    box(s, 0.6, y, 12.15, 0.42, MSO_SHAPE.ROUNDED_RECTANGLE, CARD if i % 2 == 0 else RGBColor(0xE2, 0xEC, 0xF7), None)
    txt(s, 0.78, y + 0.045, 1.1, 0.35, tid, 11.5, NAVY, True)
    txt(s, 2.0, y + 0.045, 4.6, 0.35, tc, 11.5, INK)
    txt(s, 6.8, y + 0.045, 4.7, 0.35, ex, 11.5, INK)
    txt(s, 11.7, y + 0.045, 0.9, 0.35, rs, 11.5, GREEN, True)

#"""32 SECURITY"""
s = prs.slides.add_slide(BLANK)
header(s, 32, "Security & Privacy", "How the system protects its users")
secs = [("Department isolation", "every read/write is filtered by the session user's department — cross-department data is unreachable.", GREEN),
        ("Role-based access", "students are read-only outside personal areas; publishing and verification need staff role; user management needs admin role.", ORANGE),
        ("Complaint anonymity", "no staff view ever receives the student identity; only the HOD accountability view shows the name.", RED),
        ("Spam moderation", "scoring keeps the feedback channel clean without blocking honest complaints.", YELLOW),
        ("Approval & lifecycle", "no rogue staff: self-registration requires HOD approval; disable/remove controls handle exits.", NAVY2),
        ("Data stays on device", "current release uses device-local encrypted-profile storage; network exchange is queued & user-triggered.", NAVY)]
yy = 1.85
for t, d, c in secs:
    box(s, 0.65, yy, 12.1, 0.78, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, c)
    txt(s, 0.92, yy + 0.07, 3.15, 0.45, t, 13.5, NAVY, True)
    txt(s, 4.25, yy + 0.08, 8.4, 0.62, d, 12, INK)
    yy += 0.86

#"""33 ADVANTAGES"""
s = prs.slides.add_slide(BLANK)
header(s, 33, "Advantages", "What the campus gains")
box(s, 0.6, 1.78, 12.15, 5.1, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0xE7, 0xF6, 0xE9), GREEN)
bullets(s, 0.9, 2.0, 11.55, 4.7, [
    "One app for the whole campus — no juggling between groups and portals",
    "Offline-first: complete reading + queued posting without internet",
    "Anti-proxy attendance: dual-step verification and locked final record",
    "Anonymous complaints — protects students; HOD keeps accountability",
    "Automatic spam detection keeps the report box useful",
    "Strict role + department data isolation (privacy by design)",
    "Personal certificate locker rewards and preserves achievement",
    "HOD approval gate prevents fake staff accounts; system-only admins",
    "Very light (~4 MB APK) — installs on any Android 8+ device",
    "Modern glass UI with animated institute identity — designed for students",
], 13.5, INK, 7, "✔", GREEN)

#"""34 LIMITATIONS"""
s = prs.slides.add_slide(BLANK)
header(s, 34, "Disadvantages / Limitations", "Honest engineering trade-offs")
box(s, 0.6, 1.78, 12.15, 5.1, MSO_SHAPE.ROUNDED_RECTANGLE, RGBColor(0xFD, 0xEC, 0xEC), RED)
bullets(s, 0.9, 2.0, 11.55, 4.7, [
    "Data lives per device — production rollout needs a central cloud sync backend for multi-device consistency",
    "Depends on the Android WebView runtime — behaviour can vary slightly on very old devices",
    "iOS build not included in this phase (Capacitor supports it as future work)",
    "Staff self-registration waits for HOD — approvals are manual and asynchronous",
    "The offline queue is unbounded — extremely long disconnects may accumulate many pending items",
    "Debug-signed APK — Play Store distribution would require a release build with upgraded signing",
    "No push notifications yet — users must open the app to learn what changed",
], 13.5, INK, 8, "✘", RED)

#"""35 FUTURE"""
s = prs.slides.add_slide(BLANK)
header(s, 35, "Future Enhancements", "The roadmap ahead")
futs = [("Cloud sync backend", "Firebase / Node service for real multi-device and multi-year data", NAVY),
        ("Push notifications", "instant alerts for notices, deadlines and approvals", NAVY2),
        ("Timetable & internal marks", "class-wise schedule and assessment records", GREEN),
        ("Biometric / QR attendance", "bypass proximity fraud entirely", ORANGE),
        ("HOD analytics dashboard", "attendance trends, complaint heat-maps, engagement stats", RED),
        ("AI assists", "better spam/NLP classification; assignment summarising", YELLOW),
        ("iOS + desktop builds", "same codebase through Capacitor", MUT)]
pos2 = [(0.6, 1.9), (6.75, 1.9), (0.6, 3.35), (6.75, 3.35), (0.6, 4.8), (6.75, 4.8), (3.7, 6.25)]
for (t, d, c), (x, y) in zip(futs, pos2):
    box(s, x, y, 5.95, 1.3, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, c)
    txt(s, x + 0.25, y + 0.08, 5.5, 0.4, t, 13.5, NAVY, True)
    txt(s, x + 0.25, y + 0.5, 5.5, 0.7, d, 12, INK)

#"""36 CONCLUSION"""
s = prs.slides.add_slide(BLANK)
header(s, 36, "Conclusion", "Summary of the work")
txt(s, 0.75, 1.8, 11.9, 2.6, [
    ("SIOT Connect ", {'bold': True, 'color': NAVY}),
    ("turns a scattered campus into one connected, trustworthy and offline-ready mobile experience. "
     "It cleanly separates three roles and five departments, makes attendance verifiable, protects complainants "
     "while keeping the HOD accountable, filters spam automatically, and keeps the app fully usable without the "
     "internet — everything wrapped in a single native Android APK with a glassmorphism interface and an "
     "animated institute logo.", {})], 15)
box(s, 0.75, 4.55, 11.83, 2.35, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 1.0, 4.67, 11.2, 0.4, "What we learnt", 15, NAVY, True)
bullets(s, 1.0, 5.12, 11.5, 1.7, [
    "Designing permission models before features pays off across the whole product",
    "Offline-first thinking changes data design, not just caching",
    "UI iterations (dark → navy → glass) preserved features by separating logic from presentation",
    "Packaging a real APK made the project tangible — install, verify, demo anywhere",
], 13, INK, 4, "→", NAVY2)

#"""37 ACKNOWLEDGEMENT"""
s = prs.slides.add_slide(BLANK)
header(s, 37, "Acknowledgement", "With gratitude")
box(s, 0.7, 1.95, 11.95, 3.4, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 1.0, 2.2, 11.3, 3.1, [
    ("We sincerely thank ", {}),
    ("Prof. Jyoti Shinde, ", {'bold': True, 'color': NAVY}),
    ("our project guide, for her continuous guidance, patient reviews and practical suggestions at every "
     "stage of this project. We thank the Department of Information Technology and ", {}),
    ("Saraswati Institute of Technology, Kharghar, ", {'bold': True, 'color': NAVY}),
    ("for the infrastructure, encouragement and the academic framework that shaped SIOT Connect. "
     "Finally, we thank our families and classmates for testing the app and giving honest feedback.", {})], 14.5)
box(s, 0.7, 5.75, 11.95, 1.0, MSO_SHAPE.ROUNDED_RECTANGLE, CARD, SKY)
txt(s, 1.0, 5.87, 11.3, 0.8, [("— Project Team:   ", {'bold': True, 'color': NAVY}),
    ("Kadu Pratham Narayan (26) · Bhosale Mayur Prakash (27) · Bhoir Anuj Dnyaneshwar (38) · Thakare Akash Laxman (39)", {})], 13)

#"""38 REFERENCES"""
s = prs.slides.add_slide(BLANK)
header(s, 38, "References", "Sources consulted")
refs = [
    "MDN Web Docs — Progressive Web Apps (service workers, cache storage): developer.mozilla.org",
    "W3C — Service Workers Specification, W3C Recommendation",
    "Capacitor Documentation (Ionic) — Native runtime & Android build: capacitorjs.com/docs",
    "Android Developers — App fundamentals, packaging & publishing: developer.android.com",
    "Google Developers — Web Fundamentals: offline-first patterns & storage",
    "OWASP Mobile Top 10 (2024) — Mobile security risks & mitigations: owasp.org",
    "Bass, L., Clements, P., Kazman, R., Software Architecture in Practice, Addison-Wesley",
    "Pressman, R. S., Maxim, B. R., Software Engineering: A Practitioner's Approach, McGraw-Hill",
    "Sedu, N., Ubaldi, V., 'Spam detection heuristics: keyword and pattern scoring'",
    "Saraswati Institute of Technology, Kharghar — Institute profile, logo and academic guidelines",
]
bullets(s, 0.85, 1.95, 11.7, 4.9, [("[%d]  %s" % (i + 1, r), None) for i, r in enumerate(refs)],
        13.5, INK, 8, "»", NAVY2)

#"""39 THANK YOU"""
s = prs.slides.add_slide(BLANK); slide_bg(s)
box(s, 0.4, 0.35, 12.53, 6.7, MSO_SHAPE.ROUNDED_RECTANGLE, NAVY2, SKY)
s.shapes.add_picture(os.path.join(BASE, 'icon-512.png'), In(5.72), In(1.4), height=In(1.9))
txt(s, 0.7, 3.7, 11.93, 0.9, "THANK  YOU", 44, WHITE, True, PP_ALIGN.CENTER)
txt(s, 0.7, 4.72, 11.93, 0.5, "SIOT CONNECT — Your College. Your Information. All in One Place.", 16, SKY, False, PP_ALIGN.CENTER)
txt(s, 0.7, 5.3, 11.93, 0.5, "Guide: Prof. Jyoti Shinde  ·  Kadu Pratham · Bhosale Mayur · Bhoir Anuj · Thakare Akash",
    13.5, RGBColor(0xBF, 0xD8, 0xF2), False, PP_ALIGN.CENTER)

out = os.path.join(BASE, "39page ppt.pptx")
prs.save(out)
print("saved:", out, "| slides:", len(prs.slides._sldIdLst))
