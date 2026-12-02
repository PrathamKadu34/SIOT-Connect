from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

DARK=RGBColor(0x1a,0x1a,0x2e); NAVY=RGBColor(0x1a,0x23,0x7e); PURPLE=RGBColor(0x4a,0x14,0x8c)
AMBER=RGBColor(0xff,0xc1,0x07); WHITE=RGBColor(0xff,0xff,0xff); GREY=RGBColor(0xd0,0xd0,0xd0)

prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
BLANK=prs.slide_layouts[6]

def bg(slide,c=DARK):
    r=slide.shapes.add_shape(1,0,0,prs.slide_width,prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb=c; r.line.fill.background(); return r

def box(slide,x,y,w,h,c=NAVY):
    r=slide.shapes.add_shape(1,Inches(x),Inches(y),Inches(w),Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb=c; r.line.color.rgb=WHITE; r.line.width=Pt(1); return r

def txt(slide,t,x,y,w,h,size=18,bold=False,color=WHITE,align=PP_ALIGN.LEFT):
    tb=slide.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True
    p=tf.paragraphs[0]; p.text=t; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=color; p.alignment=align
    return tb

def title_slide(t,sub):
    s=prs.slides.add_slide(BLANK); bg(s)
    fr=box(s,0.6,2.2,12.1,3.1,NAVY)
    txt(s,t,1,2.6,11.3,1,44,True,AMBER,PP_ALIGN.CENTER)
    txt(s,sub,1,3.7,11.3,1,20,False,WHITE,PP_ALIGN.CENTER)

def content(head,bullets,accent=AMBER):
    s=prs.slides.add_slide(BLANK); bg(s)
    bar=box(s,0,0,13.333,1.1,NAVY)
    txt(s,head,0.7,0.2,11.9,0.8,32,True,accent)
    y=1.5
    for b in bullets:
        box(s,0.8,y,0.18,0.18,accent)
        txt(s,b,1.2,y-0.12,11.2,0.9,18)
        y+=0.75

title_slide("SIOT Connect","Smart Campus Management System — Saraswati Institute of Technology, Kharghar")
content("Problem Statement",[
 "Campus communication scattered across WhatsApp/notice boards",
 "No central place for assignments, notices, news",
 "Attendance tracking is manual and unverifiable",
 "Student complaints lack anonymity and tracking",
 "No digital skills/certificate portfolio for students"])
content("Solution Overview",[
 "One official campus app for all departments",
 "Role-based access: Admin (HOD), Sub-admin (Staff), Student",
 "Offline-first: view anything without internet",
 "Attendance with staff verification workflow",
 "Anonymous, spam-filtered complaint box"])
content("Key Features",[
 "📢 Notices • 📝 Assignments • 📣 News • ✅ Attendance • 🎓 Learning • 🚨 Reports",
 "Image upload & image viewing everywhere",
 "Details view for every item",
 "Search across all listings",
 "Activity log for staff/admin"])
content("Roles & Permissions",[
 "Admin (HOD): full control of own department; edits staff posts; removes staff; views real complaint names",
 "Sub-admin (Staff): publish content, verify attendance, sees complaints anonymously",
 "Student: read-only + own certificates, learning progress, complaint submission",
 "HODs of one department cannot access another department's data"])
content("Attendance Workflow",[
 "Staff opens a session (subject + date)",
 "Staff verifies each student — Present ✓ / Absent",
 "Staff uploads final attendance (session locked)",
 "Student sees own record: status + 'Verified ✓' badge",
 "Offline fine — uploads sync when online"])
content("Complaint Box & Spam Detection",[
 "Student submits complaint with category + evidence image",
 "Spam heuristics: links, repetition, ALL-CAPS, !!!!!, repeated words, spam keywords",
 "Flagged items: hidden from staff feed, visible to HOD",
 "Staff see anonymous reporters; HOD sees real names"])
content("Learning Hub & Certificates",[
 "Staff publish curated skill resources (links + categories)",
 "Students mark resources completed — personal progress",
 "Private certificate locker: name, issuer, date, note, image",
 "Only visible to the owning student"])
content("Offline Capability",[
 "Service worker caches the whole app",
 "Banner shows 🟢 Online / 🔴 Offline status",
 "Student can view all content without data",
 "New posts/attendance/complaints are queue-saved with 'Pending upload' badge",
 "Auto-sync on reconnect"])
content("Technology Stack",[
 "Frontend: HTML5, CSS3, Vanilla JavaScript (mobile-first PWA)",
 "Storage: localStorage (per-device)",
 "Packaging: Capacitor → Native Android APK",
 "Build tools: JDK 17, Android SDK, Gradle"])
content("Admin Panel Capabilities",[
 "Create/remove/disable sub-admin accounts",
 "Create/remove student accounts (name, username, password, year)",
 "Edit or delete any staff-published content in own department",
 "View full complaint details with student identity",
 "HOD accounts are system-created and cannot be added later"])
content("APK Details & Installation",[
 "File: SIOT-Connect.apk (~4 MB), Android 5.0+",
 "Install: copy to phone → allow unknown sources → install",
 "Works on phones, tablets; portrait-optimized",
 "Web-based source can be rebuilt to a new APK in minutes"])
content("Future Enhancements",[
 "Cloud backend (Firebase) for multi-device sync & real-time updates",
 "Push notifications for notices, assignments, attendance",
 "QR-code based attendance verification",
 "Timetable, results, library module",
 "Play Store release signing"])
title_slide("Thank You","SIOT Connect — Smarter Campus Management • Questions?")

prs.save("C:/Users/kadup/OneDrive/Documents/Default Project/SIOT Connect/SIOT-Connect-Presentation.pptx")
print("saved", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
