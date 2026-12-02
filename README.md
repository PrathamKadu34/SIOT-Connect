# SIOT Connect — Smart Campus Management System

**Saraswati Institute of Technology, Kharghar**

A mobile campus-management application with three roles (Admin/HOD, Sub-admin/Staff, Student), offline support, spam detection, attendance verification, learning resources, and an anonymous complaint box. Packaged as an installable Android APK.

## Features

### Roles & Departments
- HOD (Admin) per department: Information Technology, Computer Engineering, Mechanical Engineering, Civil Engineering, Automobile Engineering
- Staff (Sub-admin) per department; Students per department
- Department-level data isolation — one HOD cannot access another department's data
- Admin creates/removes/disables staff and **creates student accounts**; HOD accounts are system-seeded only

### Admin & Staff capabilities
- Publish, edit, delete, search: Assignments, Notices, Announcements, Learning resources
- Admin can edit/remove staff activity; staff cannot edit admin activity
- Open attendance sessions; verify students present/absent; upload final attendance
- View complaints: HOD sees real student names; staff see anonymous reporters
- Staff activity log on the dashboard

### Student (read-only except personal areas)
- View notices, assignments, news, attendance, learning hub
- Submit complaints (with category + evidence image) — identity hidden from staff
- Learning progress tracking; private certificate locker with image upload

### Complaint Box & Spam Detection
- Category options: Academic, Facilities, Harassment, Fees/Finance, Transport, General, Other
- Spam scoring heuristic: links, repetition, excessive caps/exclamations, repeated words, spam keywords, length limits
- Flagged items auto-hidden from staff feed, visible to HOD

### Offline mode
- Full viewing without internet (service worker + localStorage)
- New content queued on-device and auto-synced when online ("Pending upload" badge)

### Media
- Image attachments on notices, assignments, announcements, complaints, learning resources, certificates

## Demo Accounts (default passwords)
| Role | Username | Password |
|------|----------|----------|
| Admin (HOD) | `it.hod` | `admin123` |
| Sub-admin (Staff) | `it.staff` | `staff123` |
| Student | `it.student` | `student123` |

Department prefixes: `it`, `ce`, `me`, `civil`, `ae`

## Installing the APK
1. Copy `SIOT-Connect.apk` to an Android phone
2. Settings → Apps → Special access → Install unknown apps → allow
3. Tap the APK → Install → Launch **SIOT Connect**

## Web version (development)
```powershell
cd "SIOT Connect"
python -m http.server 8765
```
Open http://localhost:8765

## Project Structure
```
SIOT Connect/            Web app source (index.html, styles.css, app.js, sw.js, logo.svg, manifest.json)
SIOT Connect/SIOT-Connect.apk   Built Android APK
siot-android/            Capacitor Android project
```

## Rebuild the APK
```powershell
cd siot-android
copy "..\SIOT Connect\app.js" www\
copy "..\SIOT Connect\index.html" www\
copy "..\SIOT Connect\styles.css" www\
npx cap sync android
cd android
gradle assembleDebug
```

## Tech Stack
- Frontend: HTML5, CSS3, Vanilla JavaScript (mobile-first PWA design)
- Offline: Service Worker, localStorage
- Packaging: Capacitor + Android SDK + Gradle

## Notes & Limitations
- Data is stored per-device (localStorage). For multi-device sync, integrate a cloud backend (e.g., Firebase).
- Debug-signed APK for campus/demo distribution; create a release keystore for Play Store release.
