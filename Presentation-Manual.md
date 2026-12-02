# SIOT CONNECT — PRESENTATION MANUAL
### Smart Campus Management System | Saraswati Institute of Technology, Kharghar
**Version 1.1 (Android APK + Web) | Project Presentation Guide**

> This manual is written for the person **giving** the presentation. It explains every function of
> the app, exactly how to demonstrate it, what to say, and how to answer questions.
> Demo credentials are **not displayed on the login screen** — they are listed only here (Section 2).

---

## 1. THE APP IN 30 SECONDS (OPENING LINE)

**SIOT Connect** is a mobile application that puts the entire campus on one phone — notices,
assignments, attendance, learning resources, certificates and a complaint box — with three
different logins for three roles:

| Role | Who | What they can do |
|---|---|---|
| **Admin (HOD)** | Head of Department | Everything + manage users, see complaint names, activity log |
| **Sub-admin (Staff)** | Faculty member | Publish content, conduct & verify attendance, view reports |
| **Student** | College student | Read updates, verify own attendance, submit complaints, store certificates |

**Key selling points to mention:**
1. **3 roles, 5 departments** — IT, Computer, Mechanical, Civil, Automobile — with **strict data isolation** (an IT HOD can never see Computer department data).
2. **Works offline** — everything is viewable with no internet; new posts queue up and auto-upload when the network returns.
3. **Anonymous complaints with spam detection** — students speak freely, staff sees no name, HOD sees the name for accountability.
4. **Staff-verified attendance** — students self-check, staff confirms, then the final upload goes to the department record.
5. **Native Android APK** — installs on any Android phone (not just a website).

---

## 2. HOW TO GET IN (PRESENTER-ONLY CREDENTIALS)

> The login screen intentionally shows **no** demo usernames/passwords.
> For a department, replace `<dept>` with one of: `it`, `ce`, `me`, `civil`, `ae`

| Role | Username | Password |
|---|---|---|
| HOD (Admin) | `it.hod` | `admin123` |
| Staff (Sub-admin) | `it.staff` | `staff123` |
| Student | `it.student` | `student123` |

- Other departments: `ce.hod`, `me.staff`, `civil.student`, `ae.hod`, etc.
- At login, pick the student's **year: FY / SY / TY** (students only — the default is TY).
  *A student account logs in only with its matching year (e.g. seeded student = TY).*
- First screen shows **"Create an account"** instead of demo hints — say this out loud:
  *"We removed demo credentials from the screen; accounts are created inside the system."*

---

## 3. SCREEN MAP (BOTTOM NAVIGATION)

Every role sees a navy header (logo, your name, role badge) and a bottom navigation bar.

| Tab | Icon | HOD | Staff | Student |
|---|---|---|---|---|
| Home | 🏠 | ✅ | ✅ | ✅ |
| Notices | 📢 | ✅ publish | ✅ publish | read only |
| Assign (Assignments) | 📝 | ✅ publish | ✅ publish | read only |
| News (Announcements) | 📣 | ✅ publish | ✅ publish | read only |
| Attend (Attendance) | ✅ | ✅ full | ✅ full | view own |
| Learn (Learning Hub) | 🎓 | ✅ | ✅ | ✅ + certificates |
| Reports/Report (Complaints) | 🚨 | ✅ sees names | ✅ anonymous | ✅ submit |
| Users | 👥 | ✅ **only** | ❌ | ❌ |
| Me (Profile) | 👤 | ✅ | ✅ | ✅ — **Logout lives here** |

**Talking point:** *"There is no logout button on the home screen — logout is inside the Profile tab,
which is standard for modern apps."*

---

## 4. FUNCTION-BY-FUNCTION GUIDE

### 4.1 Login & Account Creation
**What to show:**
1. Open the app → navy hero with SIOT logo, **Sign in to your account**.
2. Fields: Username, Password, **Year (FY / SY / TY)**.
3. Tap **Create an account** → the registration form appears.

**The registration form explains itself:**
- Register as: **Student** or **Staff (Sub-admin)**
- Full name, Username, Password, Department (5 options), Year (students only)
- Footer note: *"Student accounts are activated immediately. Staff accounts require HOD approval
  before first login. HOD (Admin) accounts are created by the system only."*

**Say:** *"There is deliberately no 'HOD' option here. HODs are created by the system, so no one
can promote themselves to Head of Department."*

**Demo:** Register a student (e.g. *Riya Deshmukh*, FY, Information Technology) → toast
*"Student account created — please login"* → log in with those credentials (pick FY).
Register a staff account → show the rejection message when you try to log in:
**"Your staff account is awaiting HOD approval"** → *now the HOD must approve it* (see 4.7).

### 4.2 Home Dashboard
- **Navy greeting card**: *"Welcome, <name>"* + role + department + year.
- **Four stat tiles**: Notices · Assignments · News · Reports (counts for *your department only*).
- **Latest announcements** feed with **Details** buttons.
- **Staff activity log** (HOD/staff only): who added what, and when.
- Top bar shows a green **"Online"** or red blinking **"Offline"** strip.

### 4.3 Publishing Notices / Assignments / Announcements (HOD & Staff)
**Same pattern in all three tabs — demo one, mention the others.**
1. Tap **Notices** → **Publish notice** card (Title, Details, 📷 *Attach image*).
2. Type a notice, attach an image if you want, tap **Publish**.
3. The card appears instantly with author name, role and timestamp.
4. Buttons on each card: **Details** (full-screen popup) — and for the author/HOD: **Edit**, **Delete**.
5. **Search box** at the top filters instantly.

**Say:** *"Students see exactly the same cards but have no Edit/Delete buttons — read-only,
except in their personal areas."*

**Image upload demo:** attach a photo while publishing → it appears as a thumbnail and full-size in Details.

### 4.4 Attendance — the staff-verified workflow
**Staff/HOD side (tab ✅ Attend):**
1. **Open new session** → enter Subject + date → **Open session**.
2. A student list appears under that session with two buttons per student:
   **Verified Present** / **Absent** — press one and the chip turns green/red with a ✓.
3. **Details** shows who is verified and by whom.
4. When done → **Upload final attendance** (turns the session *CLOSED • Final uploaded ✓*).
   This is the two-step flow: *staff verification first, final upload second.*
5. **Delete** removes a session.

**Student side (tab ✅ Attend):**
- Sessions waiting for staff verification appear with *"awaiting staff verification"*.
- After verification: green **present** chip / red **absent** chip, a **"Verified ✓"** badge,
  and final-upload status.

**Say:** *"Students don't mark themselves present — a student can see their record, staff verifies
it, and only then is the final attendance uploaded. That prevents proxy attendance."*

### 4.5 Learning Hub
- Everyone sees resources as cards (Title, category badge, description, **Details** with an open link).
- **HOD/Staff**: **Add resource** card — Title, Description, Link/URL, Category, optional 📷 image.
- **Student only**: **Mark completed / Mark incomplete** button per resource → green **Completed ✓** badge.
- **Student only — 🏅 My Certificates (private to you):**
  - Add certificate: name, issued by, date, note/link, **📷 upload certificate image**.
  - Shown with a gold left-border, **Details** and **Remove** buttons.

**Say:** *"Certificates live in the student's private locker — visible only to that student, not to
staff or other students."*

### 4.6 Complaint / Report Box (with spam detection)
**Student tab 🚨 Report:**
1. A privacy note: *"Your identity stays hidden from staff (Anonymous). The HOD can see your name for accountability."*
2. Choose a category: Facility/Infrastructure · Teaching/Faculty · Canteen/Food · Cleanliness/Hygiene ·
   Library · Labs/Equipment · Transport · Ragging/Discipline · Other.
3. Describe the issue, optionally attach 📷 evidence → **Submit complaint**.
4. The student's own list shows each report with **Received** (green) or **Flagged: spam** (red).

**Staff tab 🚨 Reports:** cards show **"Anonymous Student"** — no name.
**HOD tab 🚨 Reports:** the same card shows **"From: <student name>"** in navy, plus Delete rights.

**Spam demo — this always impresses the audience:**
- Submit a normal complaint → green **Received**.
- Submit: `CLICK HERE FREE MONEY WWW.SPAM.EXAMPLE BUY NOW NOW NOW NOW!` → red **Flagged as possible spam**.
- **Say:** *"Our detection scores URLs, repeated characters, ALL-CAPS shouting, repeated words and
  spam keywords. Flagged items are still visible to the HOD, but are hidden from staff so they
  can't flood the department feed."*

### 4.7 HOD-only: Users tab (👥)
1. **Pending staff approvals** — yellow-bordered card. The staff account you created in 4.1 is listed
   with **Approve** / **Reject**. Tap **Approve** → toast *"Staff account approved ✓"*.
   *Now log out, log in as that staff account → it works.*
2. **Add student account** — Name, Username, Password, **Year (FY/SY/TY)** → **Create student account**.
   (HOD can also create student accounts in bulk for the department.)
3. **Add sub-admin (staff)** — Name, Username, Password → **Create staff account**.
4. **Staff list** — Enable/Disable per staff member, and Remove.
5. **Students list** — all department students with year, Remove.
6. Closing note on screen: *"HOD (Admin) accounts are created by the system and cannot be created here."*

**Say:** *"So there are three ways a staff account comes to exist — the system seeds it, the HOD adds
it directly, or a person registers it themselves. In every self-registration case the HOD must approve
before the person can log in."*

### 4.8 Profile (👤 Me) — where logout lives
- App logo, full name, role label (**ADMIN (HOD)** / **SUB-ADMIN (STAFF)** / **STUDENT**),
  department, username, year, approval status.
- **About** card with the college name.
- **Logout** button → returns to the login screen.

### 4.9 Offline mode & sync (show near the end)
1. Turn on **airplane mode** (or disable Wi-Fi).
2. The top strip turns **red blinking: "🔴 Offline — view everything; new posts upload later"**.
3. Keep browsing — notices, assignments, attendance, learning all still open (data is stored on the device).
4. Publish a notice while offline → toast *"Saved offline — will upload when online"* and the card is badged
   **Pending upload** (orange).
5. Turn the network back on → strip turns green, toast *"1 item(s) uploaded ✓"*, badge disappears.

**Say:** *"Campus network drops are normal — the app never blocks a student or teacher. Everything
queues locally and syncs the moment connectivity returns."*

---

## 5. RECOMMENDED LIVE DEMO SCRIPT (~8–10 minutes)

| # | Time | Action | Line to say |
|---|---|---|---|
| 1 | 0:00 | Show APK install / app icon | "SIOT Connect, a native Android app for our campus." |
| 2 | 0:30 | Login screen: point at year dropdown | "FY, SY, TY — no demo passwords are flashed on screen." |
| 3 | 1:00 | **Create a student account**, log in as student | "Students register themselves; note the read-only tabs." |
| 4 | 2:00 | Student: submit a **normal complaint** | "Anonymous to staff, my name goes only to the HOD." |
| 5 | 3:00 | Student: submit a **spam complaint** | "Live spam detection — flagged, filtered from staff." |
| 6 | 3:45 | Logout → **create a staff account** | "Staff registration starts pending — watch the login refuse." |
| 7 | 4:30 | Login as **HOD** (`it.hod`) | "Head of Department dashboard with department stats." |
| 8 | 5:00 | Users tab → **Approve the staff** | "HOD approval gate works." |
| 9 | 5:45 | Publish a **notice with an image** | "Media upload, instant publish, searchable." |
| 10 | 6:30 | **Attendance**: open session → verify → **Upload final** | "Two-step: verify then final upload — no proxy attendance." |
| 11 | 7:15 | Switch to **Staff** account, publish an assignment | "Sub-admin publishes; HOD can still edit/delete it." |
| 12 | 8:00 | **Student** → Learn → **Add certificate** | "Private certificate locker, visible only to its owner." |
| 13 | 8:45 | Go **offline** → publish → come back online | "Offline-first; auto-sync when the network returns." |
| 14 | 9:30 | Profile → **Logout**, show departments in Register | "5 departments, strict data isolation, logout in Profile." |

**Close with:** *"All four of us built this — HOD approval flow, anonymous reporting with spam
filtering, verified attendance, an offline-first data layer, and a native APK."*

---

## 6. ANSWERS TO LIKELY QUESTIONS (Q&A)

**Q: Where is the data stored? Is it secure?**
A: Data is stored locally in the device's encrypted browser storage with per-user sessions — plus it is
wrapped as a native APK. In production this layer is swapped for a cloud database with role-based
access control; the isolation rules we demo (department + role) would stay identical.

**Q: How is the APK built?**
A: The UI is built with HTML/CSS/JavaScript as an offline-capable app, wrapped natively with Capacitor,
and compiled with the Android Gradle SDK into `SIOT Connect.apk` (v1.1, ~3.9 MB).

**Q: Can a student change their attendance?**
A: No. Students only *view* records. Only staff can verify, and only staff/HOD can do the final upload.

**Q: What if a student submits a false complaint?**
A: Complaints are anonymous to staff but carry the real name for the HOD, so there is accountability
without chilling free speech. Flagged spam is filtered from the staff feed.

**Q: Can anyone make themselves an HOD?**
A: No — the registration form offers only Student and Staff. HOD accounts exist only in the system seed.

**Q: What stops a Computer student seeing IT notices?**
A: Every read/write query filters on the user's department. Logging in as `ce.student` shows zero IT content.

**Q: Does it work without internet?**
A: Yes — full offline viewing with queued uploads (demonstrated in step 13).

**Q: Why only FY/SY/TY?**
A: The institute uses First/Second/Third Year classification, so the login year selector offers exactly those.

---

## 7. TROUBLESHOOTING DURING THE PRESENTATION

| Problem | Fix |
|---|---|
| Login says *Invalid username or password* | The seeded demo data was wiped — clear app/site storage and reload, or register a fresh account live (which is a feature anyway). |
| Year mismatch error on student login | Seeded student is **TY** — pick TY. New accounts: pick the year you registered with. |
| Page looks old / wrong colors | Hard refresh (Ctrl+Shift+R) or clear the site cache; in the APK, **uninstall and reinstall** the v1.1 build. |
| Stuck offline badge after re-enabling network | Tap any tab to refresh; the sync runs on the `online` event. |
| Staff account can't log in | Expected — awaiting HOD approval. Approve it in HOD → Users. |
| HOD can't find a feature | HOD has one extra tab (**👥 Users**); everything else is in the shared tabs. |
| Attendance list empty | No students exist in that department — create one in HOD → Users first. |

---

## 8. DELIVERABLES CHECKLIST (show if asked)

- ✅ `SIOT Connect.apk` — v1.1 (versionCode 2), ~3.9 MB, native Android build
- ✅ Web/PWA version (works offline, installable on desktop & phone browsers)
- ✅ Project report PDF (29 pages) — same format as the college template, with app screenshots (Fig. 11–13)
- ✅ 14-slide presentation deck
- ✅ README (setup, roles, demo logins)

**Team:** Kadu Pratham Narayan (26) · Bhosale Mayur Prakash (27) · Bhoir Anuj Dnyaneshwar (38) ·
Thakare Akash Laxman (39)

---

*End of manual. Practice the Section 5 script twice before presenting.*
