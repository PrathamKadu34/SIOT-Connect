/* ================================================================
   SIOT Connect — Smart Campus Management (API driven)
   Saraswati Institute of Technology, Kharghar
   ================================================================ */
'use strict';

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
const esc = (value) =>
  String(value ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const hashParam = (name) => new URLSearchParams(location.search).get(name);

const state = {
  me: null,
  permissions: {},
  config: null,
  route: 'home',
  renderSeq: 0,
  page: null,
  deptFilter: '',
  feedTab: 'notices',
  feedSearch: '',
  authMode: 'login',
  authError: '',
  authNotice: '',
  notifUnread: 0,
  pendingScan: hashParam('t') || '',
  lastScanToken: '',
  scanState: null,
  scanningStream: null,
  scannerTimer: null,
};

/* ---------------------------------------------------------------- */
/* API + utilities                                                   */
/* ---------------------------------------------------------------- */
async function api(path, { method = 'GET', body, form } = {}) {
  const options = { method, credentials: 'include', headers: {} };
  if (form) options.body = form;
  else if (body !== undefined) {
    options.headers['Content-Type'] = 'application/json';
    options.body = JSON.stringify(body);
  }
  const res = await fetch(`/api${path}`, options);
  const text = await res.text();
  let data = {};
  try {
    data = text ? JSON.parse(text) : {};
  } catch {
    data = {};
  }
  if (!res.ok) {
    const error = new Error(data?.error?.message || `Request failed (${res.status})`);
    error.status = res.status;
    error.code = data?.error?.code || 'ERROR';
    error.details = data?.error?.details;
    error.payload = data;
    throw error;
  }
  return data;
}

const roleLabel = (role) =>
  ({ super_admin: 'Super Admin', hod: 'HOD', staff: 'Staff', student: 'Student' }[role] || role);
const roleShort = (role) =>
  ({ super_admin: 'SUPER ADMIN', hod: 'HOD', staff: 'STAFF', student: 'STUDENT' }[role] || role);

const tz = () => state.config?.timezone || 'Asia/Kolkata';

function todayLocal() {
  return new Intl.DateTimeFormat('en-CA', {
    timeZone: tz(),
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).format(new Date());
}

function fmtDate(value) {
  if (!value) return '—';
  if (/^\d{4}-\d{2}-\d{2}$/.test(String(value))) {
    const [y, m, d] = String(value).split('-').map(Number);
    return new Date(y, m - 1, d).toLocaleDateString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
    });
  }
  return new Date(value).toLocaleDateString('en-IN', {
    timeZone: tz(),
    day: '2-digit',
    month: 'short',
    year: 'numeric',
  });
}

function fmtDateTime(value) {
  if (!value) return '—';
  return new Date(value).toLocaleString('en-IN', {
    timeZone: tz(),
    day: '2-digit',
    month: 'short',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

function fmtTime(value) {
  if (!value) return '—';
  return new Date(value).toLocaleTimeString('en-IN', {
    timeZone: tz(),
    hour: '2-digit',
    minute: '2-digit',
  });
}

function timeAgo(value) {
  if (!value) return '';
  const seconds = Math.max(1, Math.round((Date.now() - new Date(value).getTime()) / 1000));
  if (seconds < 60) return 'just now';
  const minutes = Math.round(seconds / 60);
  if (minutes < 60) return `${minutes}m ago`;
  const hours = Math.round(minutes / 60);
  if (hours < 24) return `${hours}h ago`;
  const days = Math.round(hours / 24);
  if (days < 30) return `${days}d ago`;
  return fmtDate(value);
}

function initials(name) {
  return String(name || '?')
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((part) => part[0].toUpperCase())
    .join('');
}

function badge(text, cls = '') {
  return `<span class="badge ${cls}">${esc(text)}</span>`;
}

function roleBadge(role) {
  return `<span class="role-tag ${role}">${esc(roleLabel(role))}</span>`;
}

function statusBadge(status) {
  const map = {
    approved: ['Active', 'ok'],
    pending: ['Pending', 'off'],
    rejected: ['Declined', 'spam'],
    suspended: ['Suspended', 'spam'],
    open: ['Open', 'ok'],
    closed: ['Closed', 'off'],
    resolved: ['Resolved', 'ok'],
  };
  const [label, cls] = map[status] || [status, ''];
  return badge(label, cls);
}

function sectionHead(title, action = '') {
  return `<div class="section-head"><h2>${esc(title)}</h2>${action}</div>`;
}

function emptyState(message, icon = '📭') {
  return `<div class="empty"><span>${icon}</span><p>${esc(message)}</p></div>`;
}

function skeleton() {
  return `<div class="skeleton-wrap"><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton short"></div></div>`;
}

function toast(message, kind = 'info') {
  const el = document.createElement('div');
  el.className = `toast ${kind}`;
  el.textContent = message;
  document.body.appendChild(el);
  setTimeout(() => el.remove(), 3000);
}

function modalIsOpen() {
  return !$('#modal').classList.contains('hidden');
}

function openModal(html, onMount) {
  const box = $('#modal-box');
  box.innerHTML = html;
  $('#modal').classList.remove('hidden');
  document.body.classList.add('modal-open');
  if (onMount) onMount(box);
}

function closeModal() {
  $('#modal').classList.add('hidden');
  $('#modal-box').innerHTML = '';
  document.body.classList.remove('modal-open');
  stopScanner();
}

function stopScanner() {
  if (state.scannerTimer) {
    clearInterval(state.scannerTimer);
    state.scannerTimer = null;
  }
  if (state.scanningStream) {
    state.scanningStream.getTracks().forEach((track) => track.stop());
    state.scanningStream = null;
  }
}

function setNotifBadge(count) {
  state.notifUnread = count || 0;
  const el = $('#bellBadge');
  if (!el) return;
  el.textContent = state.notifUnread > 9 ? '9+' : String(state.notifUnread);
  el.classList.toggle('hidden', !state.notifUnread);
}

function deptOptions(selected, { all = false, global = false } = {}) {
  const list = state.config?.departments || [];
  return [
    all ? '<option value="">All departments</option>' : '',
    global ? '<option value="global">All departments (shared)</option>' : '',
    ...list.map(
      (d) =>
        `<option value="${esc(d.code)}"${selected === d.code ? ' selected' : ''}>${esc(d.name)}</option>`,
    ),
  ].join('');
}

function deptFilterBar() {
  if (state.me?.role !== 'super_admin') return '';
  return `<div class="filter-row">
    <label for="deptFilter">Department</label>
    <select id="deptFilter">${deptOptions(state.deptFilter, { all: true })}</select>
  </div>`;
}

function bindDeptFilter(onChange) {
  const el = $('#deptFilter');
  if (!el) return;
  el.onchange = () => {
    state.deptFilter = el.value;
    (onChange || render)();
  };
}

async function uploadImage(input) {
  const file = input?.files?.[0];
  if (!file) return null;
  if (file.size > (state.config?.maxUploadMb || 5) * 1024 * 1024) {
    throw new Error(`Image must be under ${state.config?.maxUploadMb || 5} MB.`);
  }
  const fd = new FormData();
  fd.append('image', file);
  const data = await api('/uploads', { method: 'POST', form: fd });
  return data.url;
}

function canEditItem(item) {
  const me = state.me;
  if (!me) return false;
  if (me.role === 'super_admin') return true;
  if (me.role === 'hod') return item.departmentId === me.departmentId || item.departmentCode === me.departmentCode;
  return item.authorId === me.id;
}

/* ---------------------------------------------------------------- */
/* Authentication                                                    */
/* ---------------------------------------------------------------- */
async function boot() {
  netbar();
  try {
    state.config = await api('/auth/config');
  } catch (error) {
    $('#auth-view').classList.remove('hidden');
    $('#auth-view').innerHTML = `<div class="auth-body"><div class="auth-card"><h2>Cannot reach the server</h2><p class="muted">${esc(
      error.message,
    )}</p><button class="primary" onclick="location.reload()">Retry</button></div></div>`;
    return;
  }

  try {
    const me = await api('/auth/me');
    state.me = me.user;
    state.permissions = me.permissions;
  } catch (error) {
    if (error.status !== 401) console.warn(error);
    state.me = null;
  }

  if (state.me) await afterLogin();
  else renderAuth();
}

async function afterLogin() {
  if (state.pendingScan) {
    if (state.me.role === 'student') {
      await runPendingScan();
      state.route = 'scan';
      history.replaceState(null, '', '#scan');
    } else {
      state.scanState = {
        ok: false,
        message: 'Only student accounts can scan attendance QR codes.',
      };
      state.pendingScan = '';
      state.route = 'scan';
      history.replaceState(null, '', '#scan');
    }
  }
  await render();
}

function renderAuth() {
  if (!$('#app')) return;
  $('#main-view').classList.add('hidden');
  $('#auth-view').classList.remove('hidden');
  const mode = state.authMode;
  const departments = state.config?.departments || [];

  const hero = `
    <div class="auth-hero">
      <img class="hero-photo" src="college-banner.jpeg" alt="">
      <div class="hero-inner">
        <img class="auth-logo" src="logo-anim.svg" alt="SIOT">
        <h2>SIOT <em>Connect</em></h2>
        <p class="hero-sub">SMART CAMPUS MANAGEMENT</p>
        <p class="hero-tag">Saraswati Institute of Technology, Kharghar</p>
        <div class="hero-chips"><span>📚 Academics</span><span>🛡️ Verified accounts</span><span>📲 QR attendance</span></div>
      </div>
    </div>`;

  const loginForm = `
    <div class="auth-card">
      <div class="auth-title">Sign in</div>
      ${state.authNotice ? `<div class="notice ok">${esc(state.authNotice)}</div>` : ''}
      <label for="loginId">Username or email</label>
      <input id="loginId" autocomplete="username" placeholder="e.g. it.hod" value="${esc(
        state.lastIdentifier || '',
      )}">
      <label for="loginPass">Password</label>
      <input id="loginPass" type="password" autocomplete="current-password" placeholder="Your password">
      <p id="authErr" class="err">${esc(state.authError || '')}</p>
      <button class="primary" id="loginBtn">Sign in</button>
      <div class="auth-switch">New here? <button class="link" id="toRegister">Request an account</button></div>
      <div class="note"><b>Approval flow:</b> HOD accounts are approved by a super admin. Staff are approved by their department HOD. Students are approved by department staff or the HOD (a super admin can also approve).</div>
    </div>`;

  const roleOptions = [
    ['hod', 'HOD', 'Department head — super admin approval'],
    ['staff', 'Staff', 'Faculty / sub-admin — HOD approval'],
    ['student', 'Student', 'Student — staff or HOD approval'],
  ];

  const registerForm = `
    <div class="auth-card">
      <div class="auth-title">Request an account</div>
      <label for="regRole">Register as</label>
      <select id="regRole">
        ${roleOptions
          .map(
            ([v, label, hint]) =>
              `<option value="${v}"${state.regRole === v ? ' selected' : ''}>${label} — ${hint}</option>`,
          )
          .join('')}
      </select>
      <div class="form-grid">
        <div><label>Full name</label><input id="regName" placeholder="Your full name"></div>
        <div><label>Username</label><input id="regUser" placeholder="e.g. riya.sharma" autocomplete="username"></div>
        <div><label>Email</label><input id="regEmail" type="email" placeholder="you@example.com" autocomplete="email"></div>
        <div><label>Phone (optional)</label><input id="regPhone" placeholder="+91…"></div>
        <div><label>Department</label><select id="regDept">${departments
          .map((d) => `<option value="${esc(d.code)}">${esc(d.name)}</option>`)
          .join('')}</select></div>
        <div id="yearWrap"><label>Year</label><select id="regYear"><option value="FY">FY</option><option value="SY">SY</option><option value="TY">TY</option></select></div>
        <div id="rollWrap"><label>Roll number (optional)</label><input id="regRoll" placeholder="IT-101"></div>
        <div><label>Password</label><input id="regPass" type="password" autocomplete="new-password" placeholder="Min 8 chars, letter + number"></div>
        <div><label>Confirm password</label><input id="regPass2" type="password" autocomplete="new-password" placeholder="Repeat password"></div>
      </div>
      <p id="authErr" class="err">${esc(state.authError || '')}</p>
      <button class="primary" id="registerBtn">Submit request</button>
      <div class="auth-switch">Already have an account? <button class="link" id="toLogin">Sign in</button></div>
      <div class="note" id="roleNote"></div>
    </div>`;

  $('#auth-view').innerHTML = `
    ${hero}
    <div class="auth-body">${mode === 'register' ? registerForm : loginForm}</div>
    <div class="auth-foot">
      <img src="college-logo.jpeg" alt="SIOT">
      <div><b>Saraswati Institute of Technology</b><span>Knowledge • Excellence • Progress</span></div>
      <span class="auth-version">v2.0</span>
    </div>`;

  if (mode === 'login') {
    state.authError = '';
    $('#toRegister').onclick = () => {
      state.authMode = 'register';
      state.authError = '';
      state.authNotice = '';
      renderAuth();
    };
    const submit = async () => {
      const identifier = $('#loginId').value.trim();
      const password = $('#loginPass').value;
      if (!identifier || !password) {
        $('#authErr').textContent = 'Enter your username/email and password.';
        return;
      }
      state.lastIdentifier = identifier;
      const btn = $('#loginBtn');
      btn.disabled = true;
      btn.textContent = 'Signing in…';
      try {
        const data = await api('/auth/login', { method: 'POST', body: { identifier, password } });
        state.me = data.user;
        state.permissions = data.permissions;
        state.authError = '';
        state.authNotice = '';
        toast(`Welcome, ${data.user.fullName.split(' ')[0]}`, 'success');
        await afterLogin();
      } catch (error) {
        state.authError = error.message;
        $('#authErr').textContent = error.message;
        btn.disabled = false;
        btn.textContent = 'Sign in';
      }
    };
    $('#loginBtn').onclick = submit;
    $('#loginPass').addEventListener('keydown', (e) => {
      if (e.key === 'Enter') submit();
    });
  } else {
    state.authError = '';
    const roleSelect = $('#regRole');
    const syncRole = () => {
      const role = roleSelect.value;
      state.regRole = role;
      $('#yearWrap').classList.toggle('hidden', role !== 'student');
      $('#rollWrap').classList.toggle('hidden', role !== 'student');
      $('#roleNote').innerHTML =
        role === 'hod'
          ? '<b>HOD request:</b> a super admin reviews and approves department HOD accounts.'
          : role === 'staff'
            ? '<b>Staff request:</b> your department HOD must approve your account before first sign-in.'
            : '<b>Student request:</b> department staff or the HOD approves your account. A super admin can also approve it.';
    };
    roleSelect.onchange = syncRole;
    syncRole();

    $('#toLogin').onclick = () => {
      state.authMode = 'login';
      state.authError = '';
      renderAuth();
    };
    $('#registerBtn').onclick = async () => {
      const role = roleSelect.value;
      const body = {
        role,
        fullName: $('#regName').value.trim(),
        username: $('#regUser').value.trim(),
        email: $('#regEmail').value.trim(),
        phone: $('#regPhone').value.trim(),
        departmentCode: $('#regDept').value,
        password: $('#regPass').value,
      };
      if (role === 'student') {
        body.academicYear = $('#regYear').value;
        body.rollNumber = $('#regRoll').value.trim();
      }
      if (body.password !== $('#regPass2').value) {
        $('#authErr').textContent = 'Passwords do not match.';
        return;
      }
      const btn = $('#registerBtn');
      btn.disabled = true;
      btn.textContent = 'Submitting…';
      try {
        const data = await api('/auth/register', { method: 'POST', body });
        state.authMode = 'login';
        state.authError = '';
        state.authNotice = data.message;
        state.lastIdentifier = body.username;
        renderAuth();
      } catch (error) {
        const detail = error.details?.[0]?.message;
        $('#authErr').textContent = detail ? `${detail}` : error.message;
        btn.disabled = false;
        btn.textContent = 'Submit request';
      }
    };
  }
}

async function logout() {
  try {
    await api('/auth/logout', { method: 'POST' });
  } catch {
    /* ignore */
  }
  state.me = null;
  state.permissions = {};
  state.authMode = 'login';
  state.authNotice = 'Signed out successfully.';
  state.pendingScan = '';
  state.scanState = null;
  renderAuth();
}

/* ---------------------------------------------------------------- */
/* Navigation + shell                                                */
/* ---------------------------------------------------------------- */
const NAV = {
  super_admin: [
    ['home', '🏠', 'Home'],
    ['feed', '📰', 'Feed'],
    ['attendance', '✅', 'Attend'],
    ['approvals', '🗳️', 'Approve'],
    ['users', '👥', 'Users'],
    ['learn', '🎓', 'Learn'],
    ['profile', '👤', 'Me'],
  ],
  hod: [
    ['home', '🏠', 'Home'],
    ['feed', '📰', 'Feed'],
    ['attendance', '✅', 'Attend'],
    ['approvals', '🗳️', 'Approve'],
    ['users', '👥', 'Users'],
    ['learn', '🎓', 'Learn'],
    ['profile', '👤', 'Me'],
  ],
  staff: [
    ['home', '🏠', 'Home'],
    ['feed', '📰', 'Feed'],
    ['attendance', '✅', 'Attend'],
    ['approvals', '🗳️', 'Approve'],
    ['learn', '🎓', 'Learn'],
    ['profile', '👤', 'Me'],
  ],
  student: [
    ['home', '🏠', 'Home'],
    ['feed', '📰', 'Feed'],
    ['attendance', '✅', 'Attend'],
    ['learn', '🎓', 'Learn'],
    ['complaints', '🚨', 'Report'],
    ['profile', '👤', 'Me'],
  ],
};

function currentRoute() {
  const raw = (location.hash || '#home').replace(/^#/, '') || 'home';
  const allowed = new Set(NAV[state.me.role].map((item) => item[0]));
  if (['notifications', 'audit', 'settings', 'scan', 'complaints'].includes(raw)) return raw;
  return allowed.has(raw) ? raw : 'home';
}

function go(route) {
  const target = `#${route}`;
  if (location.hash === target) {
    state.route = route;
    render();
  } else {
    location.hash = target;
  }
}

function renderNav() {
  const route = state.route;
  const navActive = ['notifications', 'audit', 'settings', 'scan'].includes(route) ? 'home' : route;
  $('#bottomnav').innerHTML = NAV[state.me.role]
    .map(
      ([key, icon, label]) =>
        `<button type="button" class="${navActive === key ? 'active' : ''}" data-nav="${key}">
          <span class="ic" aria-hidden="true">${icon}</span>${esc(label)}
        </button>`,
    )
    .join('');
  $$('#bottomnav button').forEach((btn) => {
    btn.onclick = () => go(btn.dataset.nav);
  });
}

function renderShell() {
  $('#auth-view').classList.add('hidden');
  $('#main-view').classList.remove('hidden');
  const me = state.me;
  $('#userline').textContent = [
    me.role === 'super_admin' ? 'All departments' : me.departmentName,
    me.academicYear,
  ]
    .filter(Boolean)
    .join(' • ');
  $('#rolepill').textContent = roleShort(me.role);
  renderNav();
  setNotifBadge(state.notifUnread);
  $('#bell').onclick = () => go('notifications');
}

async function render() {
  if (!state.me) {
    renderAuth();
    return;
  }
  const seq = ++state.renderSeq;
  state.route = currentRoute();
  renderShell();
  $('#page').innerHTML = skeleton();
  try {
    const html = await PAGES[state.route]();
    if (seq !== state.renderSeq) return;
    $('#page').innerHTML = html;
    bindPage();
  } catch (error) {
    if (seq !== state.renderSeq) return;
    if (error.status === 401) {
      state.me = null;
      state.authNotice = 'Your session expired. Please sign in again.';
      renderAuth();
      return;
    }
    $('#page').innerHTML = `<div class="card error-card"><h3>Could not load this page</h3><p>${esc(
      error.message,
    )}</p><button class="ghost" onclick="location.reload()">Retry</button></div>`;
  }
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

/* ---------------------------------------------------------------- */
/* Pages                                                             */
/* ---------------------------------------------------------------- */
const PAGES = {};

PAGES.home = async function homePage() {
  const data = await api('/dashboard');
  state.page = data;
  setNotifBadge(data.unreadNotifications);
  const me = state.me;
  const stats = data.stats;
  const hour = Number(
    new Intl.DateTimeFormat('en-GB', { timeZone: tz(), hour: '2-digit', hour12: false }).format(new Date()),
  );
  const greeting = hour < 12 ? 'Good morning' : hour < 17 ? 'Good afternoon' : 'Good evening';

  const studentAttendance = data.attendance
    ? `<section class="card attendance-hero">
        <div class="split">
          <div>
            <p class="eyebrow">Overall attendance</p>
            <h3 class="big-number">${data.attendance.percentage ?? '—'}<span>%</span></h3>
            <p class="muted">${data.attendance.present} present • ${data.attendance.absent} absent</p>
          </div>
          <div class="ring" style="--pct:${data.attendance.percentage ?? 0}">
            <span>${data.attendance.percentage ?? 0}%</span>
          </div>
        </div>
        <div class="progress"><i style="width:${data.attendance.percentage ?? 0}%"></i></div>
        <button class="primary" id="scanNow">📷 Scan attendance QR</button>
      </section>`
    : '';

  const managerAttendance = ['super_admin', 'hod', 'staff'].includes(me.role)
    ? `<section class="card">
        <div class="split">
          <div>
            <p class="eyebrow">Attendance today</p>
            <h3 class="big-number">${stats.activeSessions ?? 0}<span> active</span></h3>
            <p class="muted">${stats.sessionsToday ?? 0} session(s) created • ${esc(
              data.collegeHours.start,
            )}–${esc(data.collegeHours.end)}</p>
          </div>
          <div class="mini-qr">▦</div>
        </div>
        <div class="action-row">
          ${
            state.permissions.canGenerateQr
              ? `<button class="primary" id="quickGenerate">Generate QR</button>`
              : ''
          }
          <button class="ghost" id="openAttendance">Open attendance</button>
        </div>
      </section>`
    : '';

  const approvalsCard =
    data.approvals?.length && state.permissions.canApprove.length
      ? `<section class="card">
          ${sectionHead(
            'Approval queue',
            `<button class="link" id="allApprovals">View all (${stats.pendingApprovals})</button>`,
          )}
          <div class="stack">
            ${data.approvals
              .map(
                (a) => `<div class="list-row">
                  <div class="avatar">${initials(a.fullName)}</div>
                  <div class="grow">
                    <b>${esc(a.fullName)}</b>
                    <div class="muted">${roleBadge(a.role)} ${esc(a.departmentCode?.toUpperCase() || '')} • ${timeAgo(
                      a.requestedAt,
                    )}</div>
                  </div>
                  <button class="ghost small" data-approve="${a.id}">Approve</button>
                </div>`,
              )
              .join('')}
          </div>
        </section>`
      : '';

  const announcements = data.recent?.announcements?.length
    ? data.recent.announcements
        .map(
          (a) => `<div class="list-row">
            <div class="dot-icon">📣</div>
            <div class="grow"><b>${esc(a.title)}</b><div class="muted clamp">${esc(a.body)}</div>
            <div class="meta">${esc(a.departmentCode?.toUpperCase() || '')} • ${timeAgo(a.createdAt)}</div></div>
          </div>`,
        )
        .join('')
    : emptyState('No announcements yet.', '📣');

  const quick = [
    ['feed', '📰', 'Campus feed'],
    ['attendance', '✅', 'Attendance & QR'],
    ['complaints', '🚨', 'Complaints'],
    ['learn', '🎓', 'Learning hub'],
    ['notifications', '🔔', 'Notifications'],
    ['audit', '🧾', 'Audit trail'],
    ['settings', '⚙️', 'Settings'],
  ].filter(([key]) => {
    if (key === 'audit') return state.permissions.canViewAudit;
    if (key === 'settings') return state.me.role === 'super_admin';
    return true;
  });

  return `
    <section class="hero home-hero">
      <div>
        <p class="eyebrow light">${greeting}</p>
        <b>${esc(me.fullName)}</b>
        <p>${roleLabel(me.role)}${me.departmentName ? ` • ${esc(me.departmentName)}` : ''}${
          me.academicYear ? ` • ${esc(me.academicYear)}` : ''
        }</p>
      </div>
      <div class="date-chip">${fmtDate(data.today)}</div>
    </section>

    <div class="stat-grid">
      <div class="stat"><b>${stats.notices}</b><span>Notices</span></div>
      <div class="stat"><b>${stats.assignments}</b><span>Assignments</span></div>
      <div class="stat"><b>${stats.announcements}</b><span>News</span></div>
      <div class="stat"><b>${stats.pendingApprovals}</b><span>Approvals</span></div>
    </div>

    ${studentAttendance}
    ${managerAttendance}
    ${approvalsCard}

    <section class="card">
      ${sectionHead('Quick actions')}
      <div class="tile-grid">
        ${quick
          .map(
            ([route, icon, label]) =>
              `<button class="tile" data-go="${route}"><span>${icon}</span>${esc(label)}</button>`,
          )
          .join('')}
      </div>
    </section>

    <section class="card">
      ${sectionHead('Latest announcements', '<button class="link" id="goFeed">View feed</button>')}
      <div class="stack">${announcements}</div>
    </section>
  `;
};

PAGES.feed = async function feedPage() {
  const map = { notices: 'notices', assignments: 'assignments', announcements: 'announcements' };
  const kind = map[state.feedTab] ? state.feedTab : 'notices';
  state.feedTab = kind;
  const query = new URLSearchParams();
  if (state.deptFilter) query.set('department', state.deptFilter);
  if (state.feedSearch) query.set('q', state.feedSearch);
  const data = await api(`/${kind}?${query}`);
  state.page = data.items;

  const cards = data.items.length
    ? data.items
        .map((item) => {
          const editable = canEditItem(item);
          return `<article class="card feed-card" data-search="${esc(
            `${item.title} ${item.body} ${item.authorName || ''}`.toLowerCase(),
          )}">
            <div class="feed-head">
              <div>
                ${badge(
                  item.departmentCode ? item.departmentCode.toUpperCase() : 'SHARED',
                  'dept',
                )}
                <h3>${esc(item.title)}</h3>
              </div>
              ${roleBadge(item.authorRole || 'staff')}
            </div>
            <p class="clamp-4">${esc(item.body)}</p>
            ${item.imageUrl ? `<img class="thumb wide" src="${esc(item.imageUrl)}" alt="">` : ''}
            ${item.deadline ? `<div class="deadline">⏰ Due ${fmtDate(item.deadline)}</div>` : ''}
            <div class="meta">${esc(item.authorName || 'System')} • ${fmtDateTime(item.createdAt)}</div>
            <div class="action-row">
              <button class="ghost" data-view="${item.id}">Read</button>
              ${
                editable
                  ? `<button class="ghost" data-edit="${item.id}">Edit</button>
                     <button class="danger" data-delete="${item.id}">Delete</button>`
                  : ''
              }
            </div>
          </article>`;
        })
        .join('')
    : emptyState(`Nothing published in ${kind} yet.`, '📭');

  return `
    <div class="tab">📰 Campus feed</div>
    ${deptFilterBar()}
    <div class="segmented" id="feedTabs">
      <button data-tab="notices" class="${kind === 'notices' ? 'active' : ''}">Notices</button>
      <button data-tab="assignments" class="${kind === 'assignments' ? 'active' : ''}">Assignments</button>
      <button data-tab="announcements" class="${kind === 'announcements' ? 'active' : ''}">News</button>
    </div>
    <div class="toolbar">
      <input id="feedSearch" placeholder="🔍 Search ${kind}" value="${esc(state.feedSearch)}">
      ${
        state.permissions.canPublish
          ? `<button class="primary compact" id="publishBtn">+ Publish</button>`
          : ''
      }
    </div>
    <div id="feedList">${cards}</div>
  `;
};

PAGES.attendance = async function attendancePage() {
  const query = new URLSearchParams();
  if (state.me.role === 'super_admin' && state.deptFilter) query.set('department', state.deptFilter);
  const [sessionData, mine] = await Promise.all([
    api(`/attendance/sessions?${query}`),
    state.me.role === 'student' ? api('/attendance/me') : Promise.resolve(null),
  ]);
  state.page = { sessions: sessionData.sessions, mine };
  const sessions = sessionData.sessions;

  const studentTop = `
    <section class="card scan-card">
      <div class="split">
        <div>
          <p class="eyebrow">Mark attendance</p>
          <h3>Scan the class QR</h3>
          <p class="muted">Valid during college hours ${esc(state.config.collegeStart)}–${esc(
            state.config.collegeEnd,
          )}. One scan per session.</p>
        </div>
        <div class="scan-glyph">⌁</div>
      </div>
      <button class="primary" id="scanNow">📷 Open scanner</button>
      <button class="ghost wide" id="manualScanBtn">Enter code manually</button>
      ${
        mine
          ? `<div class="mini-stats">
              <div><b>${mine.summary.percentage ?? '—'}%</b><span>Overall</span></div>
              <div><b>${mine.summary.present}</b><span>Present</span></div>
              <div><b>${mine.summary.absent}</b><span>Absent</span></div>
            </div>`
          : ''
      }
    </section>`;

  const managerTop = state.permissions.canGenerateQr
    ? `<section class="card">
        <div class="split">
          <div>
            <p class="eyebrow">QR attendance</p>
            <h3>Generate today's QR</h3>
            <p class="muted">${
              state.me.role === 'super_admin'
                ? 'Generate for any department. Previous days can be marked too.'
                : `Valid today between ${esc(state.config.collegeStart)} and ${esc(state.config.collegeEnd)}.`
            }</p>
          </div>
          <div class="mini-qr">▦</div>
        </div>
        <button class="primary" id="generateQr">+ Generate attendance QR</button>
        ${
          state.me.role === 'super_admin'
            ? `<p class="note small">Super admin only: choose a past date to mark previous-day attendance. HODs can generate for today only.</p>`
            : ''
        }
      </section>`
    : `<section class="card"><p class="muted">Attendance QR codes are generated by your HOD and shared with staff. You can view and manually mark students below.</p></section>`;

  const history =
    mine && mine.records.length
      ? `<section class="card">
          ${sectionHead('My attendance history')}
          <div class="history-list">
            ${mine.records
              .map(
                (r) => `<div class="list-row">
                  <div class="dot-icon ${r.status === 'present' ? 'ok' : 'bad'}">${
                    r.status === 'present' ? '✓' : '✕'
                  }</div>
                  <div class="grow"><b>${esc(r.subject)}</b>
                    <div class="meta">${fmtDate(r.sessionDate)}${r.isBackdated ? ' • backdated' : ''} • ${
                      r.markedBy === 'self_scan' ? 'self scan' : 'staff'
                    }</div>
                  </div>
                  ${badge(r.status.toUpperCase(), r.status === 'present' ? 'ok' : 'spam')}
                </div>`,
              )
              .join('')}
          </div>
        </section>`
      : '';

  const sessionCards = sessions.length
    ? sessions
        .map((s) => {
          const actions = [];
          if (s.role !== 'student' && state.me.role !== 'student') {
            actions.push(`<button class="ghost" data-qr="${s.id}">View QR</button>`);
          }
          actions.push(`<button class="ghost" data-details="${s.id}">Details</button>`);
          if (state.permissions.canFinalizeAttendance && !s.finalized) {
            actions.push(`<button class="ghost" data-finalize="${s.id}">Finalize</button>`);
          }
          if (state.permissions.canGenerateQr && !s.finalized && s.status === 'open') {
            actions.push(`<button class="ghost" data-close="${s.id}">Close QR</button>`);
          }
          if (
            state.me.role === 'super_admin' ||
            (state.me.role === 'hod' && s.departmentId === state.me.departmentId)
          ) {
            if (!s.finalized) actions.push(`<button class="danger" data-delete-session="${s.id}">Delete</button>`);
          }
          return `<article class="card session-card ${s.active ? 'is-active' : ''}">
            <div class="feed-head">
              <div>
                <div class="session-badges">
                  ${badge(s.departmentCode?.toUpperCase() || 'DEPT', 'dept')}
                  ${s.isBackdated ? badge('BACKDATED', 'off') : ''}
                  ${s.finalized ? badge('FINALIZED', 'ok') : s.active ? badge('ACTIVE', 'live') : badge('CLOSED', 'off')}
                </div>
                <h3>${esc(s.subject)}</h3>
              </div>
              <div class="session-date">${fmtDate(s.sessionDate)}</div>
            </div>
            <div class="kv-grid">
              <div><span>Window</span><b>${fmtTime(s.validFrom)} – ${fmtTime(s.validUntil)}</b></div>
              <div><span>Present</span><b>${s.presentCount}/${s.studentCount}</b></div>
              <div><span>Absent</span><b>${s.absentCount}</b></div>
              <div><span>Generated by</span><b>${esc(s.createdByName || 'System')}</b></div>
            </div>
            <div class="action-row">${actions.join('')}</div>
          </article>`;
        })
        .join('')
    : emptyState('No attendance sessions in the last 30 days.', '🗓️');

  return `
    <div class="tab">✅ Attendance</div>
    ${deptFilterBar()}
    ${state.me.role === 'student' ? studentTop : managerTop}
    ${history}
    ${sectionHead('Sessions')}
    ${sessionCards}
  `;
};

PAGES.approvals = async function approvalsPage() {
  const data = await api('/approvals');
  state.page = data.approvals;
  const items = data.approvals;

  const cards = items.length
    ? items
        .map(
          (u) => `<article class="card approval-card">
            <div class="list-row">
              <div class="avatar">${initials(u.fullName)}</div>
              <div class="grow">
                <b>${esc(u.fullName)}</b>
                <div class="muted">@${esc(u.username)} • ${esc(u.email)}</div>
                <div class="meta">${roleBadge(u.role)} ${esc(
                  u.departmentName || 'All departments',
                )} ${u.academicYear ? `• ${esc(u.academicYear)}` : ''} • requested ${timeAgo(
                  u.requestedAt,
                )}</div>
              </div>
            </div>
            <div class="action-row">
              <button class="primary compact" data-approve-user="${u.id}">Approve</button>
              <button class="danger" data-reject-user="${u.id}">Decline</button>
            </div>
          </article>`,
        )
        .join('')
    : emptyState('No accounts waiting for your approval.', '✅');

  return `
    <div class="tab">🗳️ Approvals</div>
    <section class="card">
      <h3>How approvals work</h3>
      <div class="flow">
        <div><span class="flow-num">1</span><b>HOD</b><p>Approved by a super admin.</p></div>
        <div><span class="flow-num">2</span><b>Staff</b><p>Approved by their department HOD.</p></div>
        <div><span class="flow-num">3</span><b>Student</b><p>Approved by department staff/HOD, or a super admin.</p></div>
      </div>
    </section>
    ${sectionHead(`Pending requests (${items.length})`)}
    ${cards}
  `;
};

PAGES.users = async function usersPage() {
  const params = new URLSearchParams();
  if (state.deptFilter && state.me.role === 'super_admin') params.set('department', state.deptFilter);
  if (state.userRoleFilter) params.set('role', state.userRoleFilter);
  if (state.userStatusFilter) params.set('status', state.userStatusFilter);
  if (state.userSearch) params.set('q', state.userSearch);
  const data = await api(`/users?${params}`);
  state.page = data.users;

  const roleFilter =
    state.me.role === 'super_admin'
      ? `<select id="userRoleFilter">
          <option value="">All roles</option>
          ${['super_admin', 'hod', 'staff', 'student']
            .map(
              (r) =>
                `<option value="${r}"${state.userRoleFilter === r ? ' selected' : ''}>${roleLabel(r)}</option>`,
            )
            .join('')}
        </select>`
      : '';

  const cards = data.users.length
    ? data.users
        .map((u) => {
          const isSelf = u.id === state.me.id;
          const canApprove =
            u.status === 'pending' && state.permissions.canApprove.includes(u.role);
          const canManage =
            !isSelf &&
            ['super_admin', 'hod'].includes(state.me.role) &&
            u.role !== 'super_admin' &&
            !(state.me.role === 'hod' && u.role === 'hod') &&
            (state.me.role === 'super_admin' || u.departmentId === state.me.departmentId);
          return `<article class="card user-card">
            <div class="list-row">
              <div class="avatar ${u.role}">${initials(u.fullName)}</div>
              <div class="grow">
                <b>${esc(u.fullName)} ${isSelf ? '<span class="muted">(you)</span>' : ''}</b>
                <div class="muted">@${esc(u.username)}</div>
                <div class="meta">${roleBadge(u.role)} ${esc(u.departmentCode?.toUpperCase() || 'ALL')} ${
                  u.academicYear ? `• ${esc(u.academicYear)}` : ''
                } ${u.rollNumber ? `• ${esc(u.rollNumber)}` : ''}</div>
              </div>
              ${statusBadge(u.status)}
            </div>
            ${
              canApprove || (canManage && u.status !== 'pending')
                ? `<div class="action-row">
                    ${canApprove ? `<button class="primary compact" data-approve-user="${u.id}">Approve</button>` : ''}
                    ${
                      canManage && u.status === 'approved'
                        ? `<button class="ghost" data-suspend="${u.id}">Suspend</button>`
                        : ''
                    }
                    ${
                      canManage && u.status === 'suspended'
                        ? `<button class="ghost" data-reactivate="${u.id}">Reactivate</button>`
                        : ''
                    }
                    ${
                      canManage && ['pending', 'rejected'].includes(u.status)
                        ? `<button class="danger" data-delete-user="${u.id}">Remove</button>`
                        : ''
                    }
                  </div>`
                : ''
            }
          </article>`;
        })
        .join('')
    : emptyState('No accounts match these filters.', '👥');

  return `
    <div class="tab">👥 Users</div>
    ${deptFilterBar()}
    <div class="toolbar wrap">
      <input id="userSearch" placeholder="🔍 Search name, username or email" value="${esc(
        state.userSearch || '',
      )}">
      ${roleFilter}
      <select id="userStatusFilter">
        <option value="">Any status</option>
        ${['pending', 'approved', 'suspended', 'rejected']
          .map(
            (s) =>
              `<option value="${s}"${state.userStatusFilter === s ? ' selected' : ''}>${
                s[0].toUpperCase() + s.slice(1)
              }</option>`,
          )
          .join('')}
      </select>
    </div>
    <div class="meta-line">${data.users.length} account(s)</div>
    ${cards}
  `;
};

PAGES.complaints = async function complaintsPage() {
  if (state.me.role === 'student') {
    const data = await api('/complaints');
    state.page = data.items;
    const list = data.items.length
      ? data.items
          .map(
            (c) => `<article class="card complaint-card">
              <div class="feed-head"><h3>${esc(c.category)}</h3>${statusBadge(c.status)}</div>
              <p>${esc(c.body)}</p>
              ${c.imageUrl ? `<img class="thumb wide" src="${esc(c.imageUrl)}" alt="">` : ''}
              <div class="meta">${fmtDateTime(c.createdAt)} ${c.isSpam ? badge('FLAGGED FOR REVIEW', 'spam') : ''}</div>
              ${
                c.resolutionNote
                  ? `<div class="notice ok small"><b>Resolution:</b> ${esc(c.resolutionNote)}</div>`
                  : ''
              }
            </article>`,
          )
          .join('')
      : emptyState('You have not submitted any complaints yet.', '🚨');

    return `
      <div class="tab">🚨 Complaint box</div>
      <section class="card">
        <h3>Submit anonymously</h3>
        <p class="muted small">Staff see your report without your name. Your HOD can see your identity for accountability.</p>
        <label>Category</label>
        <select id="complaintCategory">
          ${[
            'Facility / Infrastructure',
            'Teaching / Faculty',
            'Canteen / Food',
            'Cleanliness / Hygiene',
            'Library',
            'Labs / Equipment',
            'Transport',
            'Ragging / Discipline',
            'Other',
          ]
            .map((c) => `<option>${c}</option>`)
            .join('')}
        </select>
        <label>What happened?</label>
        <textarea id="complaintBody" rows="4" placeholder="Describe the issue honestly…"></textarea>
        <label>Evidence image (optional)</label>
        <input type="file" id="complaintImage" accept="image/*">
        <button class="primary" id="submitComplaint">Submit complaint</button>
      </section>
      ${sectionHead('My reports')}
      ${list}
    `;
  }

  const params = new URLSearchParams();
  if (state.deptFilter && state.me.role === 'super_admin') params.set('department', state.deptFilter);
  if (state.complaintStatus) params.set('status', state.complaintStatus);
  const data = await api(`/complaints?${params}`);
  state.page = data.items;

  const cards = data.items.length
    ? data.items
        .map(
          (c) => `<article class="card complaint-card">
            <div class="feed-head">
              <div>
                <div class="session-badges">
                  ${badge(c.category, 'dept')}
                  ${c.isSpam ? badge('SPAM FLAG', 'spam') : ''}
                  ${statusBadge(c.status)}
                </div>
                ${
                  state.permissions.canViewComplaintIdentity
                    ? `<div class="meta">From <b>${esc(c.student?.fullName || 'Unknown')}</b> (@${esc(
                        c.student?.username || '—',
                      )})</div>`
                    : `<div class="meta">Anonymous student</div>`
                }
              </div>
              <span class="muted small">${timeAgo(c.createdAt)}</span>
            </div>
            <p>${esc(c.body)}</p>
            ${c.imageUrl ? `<img class="thumb wide" src="${esc(c.imageUrl)}" alt="">` : ''}
            ${
              c.resolutionNote
                ? `<div class="notice ok small"><b>Resolution:</b> ${esc(c.resolutionNote)}</div>`
                : ''
            }
            <div class="action-row">
              ${
                state.permissions.canResolveComplaints
                  ? `<button class="ghost" data-resolve="${c.id}" data-status="${
                      c.status === 'resolved' ? 'open' : 'resolved'
                    }">${c.status === 'resolved' ? 'Reopen' : 'Resolve'}</button>`
                  : ''
              }
              ${
                ['super_admin', 'hod'].includes(state.me.role)
                  ? `<button class="danger" data-delete-complaint="${c.id}">Delete</button>`
                  : ''
              }
            </div>
          </article>`,
        )
        .join('')
    : emptyState('No complaints match these filters.', '🚨');

  return `
    <div class="tab">🚨 Complaints</div>
    ${deptFilterBar()}
    <div class="segmented">
      <button data-complaint-status="" class="${!state.complaintStatus ? 'active' : ''}">All</button>
      <button data-complaint-status="open" class="${state.complaintStatus === 'open' ? 'active' : ''}">Open</button>
      <button data-complaint-status="resolved" class="${state.complaintStatus === 'resolved' ? 'active' : ''}">Resolved</button>
    </div>
    <p class="note small">${
      state.me.role === 'staff'
        ? 'Staff view hides student identity and spam-flagged reports.'
        : 'HOD and super admin view includes student identity and spam-flagged reports.'
    }</p>
    ${cards}
  `;
};

PAGES.learn = async function learnPage() {
  const data = await api('/resources');
  state.page = data.items;
  const isStudent = state.me.role === 'student';
  const certData = isStudent ? await api('/certificates') : null;
  if (certData) state.certificates = certData.items;

  const resources = data.items.length
    ? data.items
        .map(
          (r) => `<article class="card resource-card">
            <div class="feed-head">
              <div>
                <div class="session-badges">${badge(r.category || 'General', 'dept')}${
                  r.scope === 'all' ? badge('ALL DEPTS', 'anon') : ''
                }</div>
                <h3>${esc(r.title)}</h3>
              </div>
              ${r.completed ? badge('COMPLETED ✓', 'ok') : ''}
            </div>
            <p class="clamp-4">${esc(r.description || '')}</p>
            ${r.imageUrl ? `<img class="thumb wide" src="${esc(r.imageUrl)}" alt="">` : ''}
            <div class="meta">${esc(r.authorName || 'SIOT')} • ${fmtDate(r.createdAt)}</div>
            <div class="action-row">
              ${r.link ? `<a class="ghost" href="${esc(r.link)}" target="_blank" rel="noopener">Open resource ↗</a>` : ''}
              ${
                isStudent
                  ? `<button class="ghost" data-complete="${r.id}">${
                      r.completed ? 'Mark incomplete' : 'Mark completed'
                    }</button>`
                  : ''
              }
              ${!isStudent && canEditItem(r) ? `<button class="danger" data-delete-resource="${r.id}">Delete</button>` : ''}
            </div>
          </article>`,
        )
        .join('')
    : emptyState('No learning resources yet.', '🎓');

  const certs =
    isStudent && state.certificates?.length
      ? state.certificates
          .map(
            (c) => `<article class="card cert-card">
              <div class="feed-head"><h3>🏅 ${esc(c.name)}</h3><span class="muted small">${fmtDate(
                c.issuedOn || c.createdAt,
              )}</span></div>
              <p>${esc(c.issuer || '')}${c.note ? ` — ${esc(c.note)}` : ''}</p>
              ${c.imageUrl ? `<img class="thumb wide" src="${esc(c.imageUrl)}" alt="">` : ''}
              <button class="danger" data-delete-cert="${c.id}">Remove</button>
            </article>`,
          )
          .join('')
      : isStudent
        ? emptyState('No certificates saved yet.', '🏅')
        : '';

  return `
    <div class="tab">🎓 Learning hub</div>
    ${
      state.permissions.canPublish
        ? `<div class="toolbar"><button class="primary compact" id="addResource">+ Add resource</button></div>`
        : ''
    }
    ${resources}
    ${
      isStudent
        ? `<section class="card">
            ${sectionHead('My certificate locker')}
            <p class="muted small">Private to your account.</p>
            <button class="ghost" id="addCertificate">+ Add certificate</button>
          </section>
          ${certs}`
        : ''
    }
  `;
};

PAGES.profile = async function profilePage() {
  const me = state.me;
  return `
    <div class="tab">👤 My profile</div>
    <section class="card profile-card">
      <div class="profile-avatar">${initials(me.fullName)}</div>
      <h3>${esc(me.fullName)}</h3>
      <div>${roleBadge(me.role)}</div>
      <p class="muted">@${esc(me.username)} • ${esc(me.email)}</p>
      <div class="kv-grid">
        <div><span>Department</span><b>${esc(me.departmentName || 'All departments')}</b></div>
        <div><span>Year</span><b>${esc(me.academicYear || '—')}</b></div>
        <div><span>Roll number</span><b>${esc(me.rollNumber || '—')}</b></div>
        <div><span>Phone</span><b>${esc(me.phone || '—')}</b></div>
        <div><span>Approved</span><b>${me.approvedAt ? fmtDate(me.approvedAt) : '—'}</b></div>
        <div><span>Last sign-in</span><b>${me.lastLoginAt ? fmtDateTime(me.lastLoginAt) : '—'}</b></div>
      </div>
      <div class="action-row">
        <button class="ghost" id="editProfile">Edit profile</button>
        <button class="ghost" id="changePassword">Change password</button>
        <button class="ghost" id="notificationsBtn">Notifications</button>
      </div>
    </section>

    <section class="card">
      <h3>System</h3>
      <div class="stack">
        <button class="list-row as-button" data-go="notifications"><span class="dot-icon">🔔</span><div class="grow"><b>Notifications</b><div class="muted">Approvals, attendance and updates</div></div><span>›</span></button>
        ${
          state.permissions.canViewAudit
            ? `<button class="list-row as-button" data-go="audit"><span class="dot-icon">🧾</span><div class="grow"><b>Audit trail</b><div class="muted">Recent administrative actions</div></div><span>›</span></button>`
            : ''
        }
        ${
          me.role === 'super_admin'
            ? `<button class="list-row as-button" data-go="settings"><span class="dot-icon">⚙️</span><div class="grow"><b>Campus settings</b><div class="muted">College hours and backdating rules</div></div><span>›</span></button>`
            : ''
        }
      </div>
    </section>

    <section class="card">
      <h3>About</h3>
      <p class="muted">SIOT Connect v2 — smart campus management for Saraswati Institute of Technology, Kharghar.</p>
      <p class="meta">Sessions are secured with httpOnly cookies. Attendance and approvals are audit logged.</p>
    </section>

    <button class="primary danger-primary" id="logoutBtn">Sign out</button>
  `;
};

PAGES.notifications = async function notificationsPage() {
  const data = await api('/notifications');
  state.page = data.items;
  setNotifBadge(data.unread);
  const items = data.items.length
    ? data.items
        .map(
          (n) => `<button class="list-row as-button ${n.isRead ? '' : 'unread'}" data-notif="${n.id}" data-link="${esc(
            n.link || '',
          )}">
            <span class="dot-icon">${n.kind === 'success' ? '✅' : n.kind === 'danger' ? '⛔' : n.kind === 'approval' ? '🗳️' : n.kind === 'attendance' ? '✅' : '🔔'}</span>
            <span class="grow" style="text-align:left">
              <b>${esc(n.title)}</b>
              <span class="muted block">${esc(n.body)}</span>
              <span class="meta">${timeAgo(n.createdAt)}</span>
            </span>
            ${n.isRead ? '' : '<span class="unread-dot"></span>'}
          </button>`,
        )
        .join('')
    : emptyState('You are all caught up.', '🔔');

  return `
    <div class="tab">🔔 Notifications</div>
    <div class="toolbar">
      <button class="ghost" id="markAllRead">Mark all as read</button>
      <button class="ghost" id="backHome">Back home</button>
    </div>
    <div class="stack">${items}</div>
  `;
};

PAGES.audit = async function auditPage() {
  const data = await api('/audit?limit=150');
  state.page = data.items;
  const items = data.items.length
    ? data.items
        .map(
          (entry) => `<article class="card audit-card">
            <div class="feed-head">
              <div class="session-badges">${badge(entry.action, 'dept')}${
                entry.actorRole ? roleBadge(entry.actorRole) : ''
              }</div>
              <span class="muted small">${timeAgo(entry.createdAt)}</span>
            </div>
            <b>${esc(entry.actorName || 'System')}</b>
            <p class="muted small">${esc(entry.entityType || '')}${
              entry.actorDepartment ? ` • ${esc(entry.actorDepartment.toUpperCase())}` : ''
            } ${entry.ip ? `• ${esc(entry.ip)}` : ''}</p>
            ${entry.meta && Object.keys(entry.meta).length ? `<pre class="meta-json">${esc(JSON.stringify(entry.meta, null, 2))}</pre>` : ''}
          </article>`,
        )
        .join('')
    : emptyState('No audit entries yet.', '🧾');

  return `<div class="tab">🧾 Audit trail</div><p class="note small">Immutable record of approvals, content changes, QR generation and attendance actions.</p>${items}`;
};

PAGES.settings = async function settingsPage() {
  const data = await api('/settings');
  state.page = data.settings;
  const s = data.settings;
  return `
    <div class="tab">⚙️ Campus settings</div>
    <section class="card">
      <h3>Institution</h3>
      <label>Institution name</label>
      <input id="setName" value="${esc(s.institutionName)}">
      <div class="form-grid">
        <div><label>College start</label><input id="setStart" type="time" value="${esc(s.collegeStart)}"></div>
        <div><label>College end</label><input id="setEnd" type="time" value="${esc(s.collegeEnd)}"></div>
      </div>
      <p class="muted small">QR codes generated by HODs are valid only inside these hours on the session day.</p>
    </section>
    <section class="card">
      <h3>Backdated attendance</h3>
      <div class="form-grid">
        <div><label>Max days in past</label><input id="setBackdateDays" type="number" min="0" max="365" value="${esc(
          s.backdateMaxDays,
        )}"></div>
        <div><label>QR validity (hours)</label><input id="setBackdateHours" type="number" min="1" max="168" value="${esc(
          s.backdateValidHours,
        )}"></div>
      </div>
      <p class="note small">Only super admins can generate previous-day QR codes. HODs are limited to today.</p>
    </section>
    <button class="primary" id="saveSettings">Save settings</button>
  `;
};

PAGES.scan = async function scanPage() {
  if (!state.scanState) {
    state.scanState = {
      ok: false,
      idle: true,
      message: 'Open this page from an attendance QR, or enter a code below.',
    };
  }
  const r = state.scanState;
  return `
    <div class="tab">📷 Attendance scan</div>
    <section class="card scan-result ${r.ok ? 'ok' : r.pending ? 'pending' : r.idle ? '' : 'bad'}">
      <div class="scan-result-icon">${r.pending ? '⏳' : r.ok ? '✓' : r.idle ? '⌁' : '✕'}</div>
      <h3>${r.pending ? 'Marking attendance…' : r.ok ? 'Attendance marked' : r.idle ? 'Scan a QR code' : 'Could not mark attendance'}</h3>
      <p>${esc(r.message || '')}</p>
      ${
        r.session
          ? `<div class="kv-grid">
              <div><span>Subject</span><b>${esc(r.session.subject)}</b></div>
              <div><span>Date</span><b>${fmtDate(r.session.sessionDate)}</b></div>
              <div><span>Marked at</span><b>${r.session.markedAt ? fmtTime(r.session.markedAt) : '—'}</b></div>
              <div><span>Type</span><b>${r.session.isBackdated ? 'Backdated' : 'Live'}</b></div>
            </div>`
          : ''
      }
      <div class="action-row">
        <button class="primary compact" id="scanAgain">Scan another</button>
        <button class="ghost" id="goAttendance">My attendance</button>
      </div>
    </section>
    <section class="card">
      <h3>Manual entry</h3>
      <p class="muted small">Paste the QR link or the attendance code shared by your staff.</p>
      <input id="manualToken" placeholder="Paste code or link">
      <button class="primary" id="submitManual">Mark attendance</button>
    </section>
  `;
};

/* ---------------------------------------------------------------- */
/* Pending scan handling                                             */
/* ---------------------------------------------------------------- */
async function runPendingScan() {
  const token = state.pendingScan;
  if (!token) return;
  state.lastScanToken = token;
  state.pendingScan = '';
  state.scanState = { ok: false, message: 'Marking your attendance…', pending: true };
  try {
    const data = await api('/attendance/scan', { method: 'POST', body: { token } });
    state.scanState = {
      ok: true,
      message: data.message,
      session: data.session,
    };
    state.notifUnread = Math.max(0, state.notifUnread - 0);
  } catch (error) {
    state.scanState = {
      ok: false,
      message: error.message,
      code: error.code,
      session: error.payload?.session,
      alreadyMarked: error.code === 'ALREADY_MARKED',
    };
  }
}

function extractToken(text) {
  const raw = String(text || '').trim();
  if (!raw) return '';
  try {
    const url = new URL(raw, location.origin);
    return url.searchParams.get('t') || url.searchParams.get('token') || raw;
  } catch {
    return raw;
  }
}

async function submitToken(token) {
  const clean = extractToken(token);
  if (!clean) {
    toast('Enter a valid attendance code.', 'error');
    return;
  }
  closeModal();
  state.lastScanToken = clean;
  state.scanState = { ok: false, message: 'Marking your attendance…', pending: true };
  go('scan');
  try {
    const data = await api('/attendance/scan', { method: 'POST', body: { token: clean } });
    state.scanState = { ok: true, message: data.message, session: data.session };
    toast('Attendance marked', 'success');
  } catch (error) {
    state.scanState = {
      ok: false,
      message: error.message,
      code: error.code,
      session: error.payload?.session,
      alreadyMarked: error.code === 'ALREADY_MARKED',
    };
    toast(error.message, 'error');
  }
  if (state.route === 'scan') render();
}

/* ---------------------------------------------------------------- */
/* QR / scanner / session modals                                     */
/* ---------------------------------------------------------------- */
function openQrModal(sessionId) {
  const session = state.page?.sessions?.find((s) => s.id === sessionId);
  if (!session) return;
  openModal(
    `<div class="modal-head"><h3>Attendance QR</h3><button class="icon-btn" data-close>✕</button></div>
     <p class="muted">${esc(session.subject)} • ${fmtDate(session.sessionDate)} • ${esc(
       session.departmentName || '',
     )}</p>
     <div class="qr-frame"><img class="qr-img" alt="Attendance QR" src="${esc(
       session.qrImage,
     )}?v=${Date.now()}"></div>
     <div class="qr-validity">
       ${session.active ? badge('ACTIVE NOW', 'live') : badge('NOT ACTIVE', 'off')}
       <span>${fmtTime(session.validFrom)} – ${fmtTime(session.validUntil)}</span>
       ${session.isBackdated ? badge('BACKDATED', 'off') : ''}
     </div>
     <p class="muted small">Students scan this code with their phone camera or the in-app scanner. It can be scanned once per student.</p>
     <label>Share link</label>
     <input id="qrLink" readonly value="${esc(session.qrLink)}">
     <div class="action-row">
       <button class="primary compact" id="shareQr">Share</button>
       <button class="ghost" id="copyQr">Copy link</button>
       <button class="ghost" id="printQr">Print / save</button>
     </div>`,
    (box) => {
      box.querySelector('[data-close]').onclick = closeModal;
      box.querySelector('#copyQr').onclick = async () => {
        try {
          await navigator.clipboard.writeText(session.qrLink);
          toast('Link copied', 'success');
        } catch {
          box.querySelector('#qrLink').select();
          toast('Press Ctrl+C to copy');
        }
      };
      box.querySelector('#shareQr').onclick = async () => {
        if (navigator.share) {
          try {
            await navigator.share({
              title: `Attendance — ${session.subject}`,
              text: `${session.subject} attendance (${fmtDate(session.sessionDate)})`,
              url: session.qrLink,
            });
          } catch {
            /* dismissed */
          }
        } else {
          await navigator.clipboard.writeText(session.qrLink).catch(() => {});
          toast('Link copied', 'success');
        }
      };
      box.querySelector('#printQr').onclick = () => {
        const win = window.open('', '_blank', 'width=520,height=680');
        if (!win) return toast('Allow pop-ups to print.', 'error');
        win.document.write(`<title>Attendance QR</title><body style="font-family:sans-serif;text-align:center;padding:40px">
          <h2>${esc(session.subject)}</h2><p>${fmtDate(session.sessionDate)}</p>
          <img src="${session.qrImage}?v=${Date.now()}" style="width:320px;height:320px">
          <p>Scan to mark attendance • ${fmtTime(session.validFrom)}–${fmtTime(session.validUntil)}</p></body>`);
        win.document.close();
        setTimeout(() => win.print(), 500);
      };
    },
  );
}

function openSessionDetails(sessionId) {
  api(`/attendance/sessions/${sessionId}`)
    .then((data) => {
      state.detailSession = data;
      const s = data.session;
      const canMark = state.permissions.canMarkAttendance && !s.finalized && state.me.role !== 'student';
      const students = (data.students || [])
        .map(
          (st) => `<div class="list-row">
            <div class="avatar small">${initials(st.fullName)}</div>
            <div class="grow"><b>${esc(st.fullName)}</b>
              <div class="muted small">${esc(st.rollNumber || st.username)} ${
                st.markedAt ? `• ${fmtTime(st.markedAt)}` : ''
              }</div>
            </div>
            ${
              canMark
                ? `<div class="mark-buttons">
                    <button class="chip p" data-mark="${sessionId}|${st.id}|present">P</button>
                    <button class="chip a" data-mark="${sessionId}|${st.id}|absent">A</button>
                  </div>`
                : st.status
                  ? badge(st.status.toUpperCase(), st.status === 'present' ? 'ok' : 'spam')
                  : badge('NOT MARKED', 'off')
            }
          </div>`,
        )
        .join('');

      openModal(
        `<div class="modal-head"><h3>${esc(s.subject)}</h3><button class="icon-btn" data-close>✕</button></div>
         <div class="meta">${fmtDate(s.sessionDate)} • ${esc(s.departmentName || '')} • ${
           s.finalized ? 'Finalized' : s.active ? 'Active' : 'Closed'
         }</div>
         <div class="mini-stats">
           <div><b>${s.presentCount}</b><span>Present</span></div>
           <div><b>${s.absentCount}</b><span>Absent</span></div>
           <div><b>${s.studentCount}</b><span>Students</span></div>
         </div>
         ${
           state.me.role === 'student'
             ? `<div class="notice ${s.myStatus === 'present' ? 'ok' : ''}">Your status: <b>${
                 s.myStatus || 'not marked'
               }</b></div>`
             : `<div class="stack student-list">${students || emptyState('No approved students yet.')}</div>`
         }
         <div class="action-row">
           ${s.qrToken && state.me.role !== 'student' ? `<button class="primary compact" id="detailQr">View QR</button>` : ''}
           <button class="ghost" data-close>Close</button>
         </div>`,
        (box) => {
          $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
          const qrBtn = $('#detailQr', box);
          if (qrBtn) qrBtn.onclick = () => openQrModal(sessionId);
          $$('[data-mark]', box).forEach((btn) => {
            btn.onclick = async () => {
              const [sid, studentId, status] = btn.dataset.mark.split('|');
              btn.disabled = true;
              try {
                await api(`/attendance/sessions/${sid}/mark`, {
                  method: 'POST',
                  body: { studentId, status },
                });
                toast('Marked ' + status, 'success');
                openSessionDetails(sid);
                render();
              } catch (error) {
                toast(error.message, 'error');
                btn.disabled = false;
              }
            };
          });
        },
      );
    })
    .catch((error) => toast(error.message, 'error'));
}

function openGenerateQr() {
  const isSuper = state.me.role === 'super_admin';
  const today = todayLocal();
  const maxDays = state.config.backdateMaxDays || 30;
  openModal(
    `<div class="modal-head"><h3>Generate attendance QR</h3><button class="icon-btn" data-close>✕</button></div>
     <form id="genForm">
       ${
         isSuper
           ? `<label>Department</label><select id="genDept">${deptOptions(state.deptFilter)}</select>`
           : `<p class="note small">Your department: <b>${esc(state.me.departmentName)}</b></p>`
       }
       <label>Subject / class</label>
       <input id="genSubject" placeholder="e.g. Data Structures" maxlength="120">
       <label>Session date</label>
       <input id="genDate" type="date" value="${today}" max="${today}">
       <p class="muted small">${
         isSuper
           ? `Choose today for a live QR, or a previous date (up to ${maxDays} days ago) to mark backdated attendance.`
           : `HOD QR codes are valid today between ${esc(state.config.collegeStart)} and ${esc(
               state.config.collegeEnd,
             )}.`
       }</p>
       ${
         isSuper
           ? `<label class="check"><input type="checkbox" id="genBackdate"> This is a previous-day (backdated) attendance</label>`
           : ''
       }
       <p class="err" id="genErr"></p>
       <button class="primary" type="submit">Generate QR</button>
     </form>`,
    (box) => {
      $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
      const dateInput = $('#genDate', box);
      const backdate = $('#genBackdate', box);
      if (backdate) {
        backdate.onchange = () => {
          if (backdate.checked) {
            const d = new Date();
            d.setDate(d.getDate() - 1);
            dateInput.value = d.toISOString().slice(0, 10);
          } else {
            dateInput.value = today;
          }
        };
      }
      $('#genForm', box).onsubmit = async (event) => {
        event.preventDefault();
        const body = {
          subject: $('#genSubject', box).value.trim(),
          sessionDate: dateInput.value || today,
        };
        if (isSuper) body.departmentCode = $('#genDept', box).value;
        if (!body.subject) {
          $('#genErr', box).textContent = 'Enter a subject.';
          return;
        }
        if (isSuper && body.sessionDate === today && backdate?.checked) {
          $('#genErr', box).textContent = 'Choose a previous date for backdated attendance.';
          return;
        }
        const btn = event.target.querySelector('button[type=submit]');
        btn.disabled = true;
        btn.textContent = 'Generating…';
        try {
          const data = await api('/attendance/sessions', { method: 'POST', body });
          closeModal();
          toast('QR generated', 'success');
          await render();
          openQrModal(data.session.id);
        } catch (error) {
          $('#genErr', box).textContent = error.message;
          btn.disabled = false;
          btn.textContent = 'Generate QR';
        }
      };
    },
  );
}

function openScanner() {
  if (location.protocol !== 'https:' && !['localhost', '127.0.0.1'].includes(location.hostname)) {
    toast('Camera scanning needs HTTPS. Use manual entry.', 'error');
  }
  openModal(
    `<div class="modal-head"><h3>Scan attendance QR</h3><button class="icon-btn" data-close>✕</button></div>
     <div class="scanner-shell">
       <video id="scanVideo" playsinline muted></video>
       <div class="scan-frame"></div>
     </div>
     <p class="muted small" id="scanHint">Point the camera at the QR code shown by your staff.</p>
     <div class="divider"><span>or</span></div>
     <input id="scanInput" placeholder="Paste attendance link or code">
     <button class="primary" id="scanManual">Mark attendance</button>`,
    async (box) => {
      $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
      const video = $('#scanVideo', box);
      const hint = $('#scanHint', box);
      const manual = () => submitToken($('#scanInput', box).value);
      $('#scanManual', box).onclick = manual;
      $('#scanInput', box).addEventListener('keydown', (e) => {
        if (e.key === 'Enter') manual();
      });

      if (!navigator.mediaDevices?.getUserMedia) {
        hint.textContent = 'Camera is not available in this browser. Paste the code below.';
        return;
      }
      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          video: { facingMode: { ideal: 'environment' } },
          audio: false,
        });
        state.scanningStream = stream;
        video.srcObject = stream;
        await video.play();

        if ('BarcodeDetector' in window) {
          const detector = new window.BarcodeDetector({ formats: ['qr_code'] });
          state.scannerTimer = setInterval(async () => {
            try {
              const codes = await detector.detect(video);
              if (codes.length) {
                const value = codes[0].rawValue;
                stopScanner();
                await submitToken(value);
              }
            } catch {
              /* keep scanning */
            }
          }, 550);
        } else {
          hint.textContent =
            'Live camera detection is not supported here. Use the phone camera app or paste the link.';
        }
      } catch {
        hint.textContent = 'Camera permission denied. Paste the attendance link below.';
      }
    },
  );
}

/* ---------------------------------------------------------------- */
/* Content forms                                                     */
/* ---------------------------------------------------------------- */
const CONTENT_LABEL = {
  notices: 'Notice',
  assignments: 'Assignment',
  announcements: 'Announcement',
};

function openContentForm(kind, item = null) {
  const isEdit = !!item;
  const isSuper = state.me.role === 'super_admin';
  openModal(
    `<div class="modal-head"><h3>${isEdit ? 'Edit' : 'Publish'} ${CONTENT_LABEL[kind]}</h3><button class="icon-btn" data-close>✕</button></div>
     <form id="contentForm">
       ${
         isSuper
           ? `<label>Department</label><select id="contentDept">${deptOptions(
               item?.departmentCode || state.deptFilter,
             )}</select>`
           : `<p class="note small">Publishing to <b>${esc(state.me.departmentName)}</b></p>`
       }
       <label>Title</label>
       <input id="contentTitle" maxlength="200" value="${esc(item?.title || '')}">
       <label>Details</label>
       <textarea id="contentBody" rows="5" maxlength="20000">${esc(item?.body || '')}</textarea>
       ${
         kind === 'assignments'
           ? `<label>Deadline (optional)</label><input id="contentDeadline" type="date" value="${esc(
               item?.deadline || '',
             )}">`
           : ''
       }
       <label>Image ${isEdit ? '(leave empty to keep current)' : '(optional)'}</label>
       <input type="file" id="contentImage" accept="image/*">
       ${item?.imageUrl || item?.attachmentUrl ? `<img class="thumb wide" src="${esc(item.imageUrl || item.attachmentUrl)}" alt="">` : ''}
       <p class="err" id="contentErr"></p>
       <button class="primary" type="submit">${isEdit ? 'Save changes' : 'Publish'}</button>
     </form>`,
    (box) => {
      $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
      $('#contentForm', box).onsubmit = async (event) => {
        event.preventDefault();
        const btn = event.target.querySelector('button[type=submit]');
        const body = {
          title: $('#contentTitle', box).value.trim(),
          body: $('#contentBody', box).value.trim(),
        };
        if (isSuper) body.departmentCode = $('#contentDept', box).value;
        if (kind === 'assignments') body.deadline = $('#contentDeadline', box).value || null;
        if (!body.title || !body.body) {
          $('#contentErr', box).textContent = 'Title and details are required.';
          return;
        }
        btn.disabled = true;
        btn.textContent = 'Saving…';
        try {
          const imageUrl = await uploadImage($('#contentImage', box));
          if (isEdit) {
            const existing = kind === 'assignments' ? item.attachmentUrl : item.imageUrl;
            const finalUrl = imageUrl || existing || undefined;
            if (kind === 'assignments') body.attachmentUrl = finalUrl;
            else body.imageUrl = finalUrl;
          } else if (imageUrl) {
            if (kind === 'assignments') body.attachmentUrl = imageUrl;
            else body.imageUrl = imageUrl;
          }
          if (isEdit) {
            await api(`/${kind}/${item.id}`, { method: 'PATCH', body });
          } else {
            await api(`/${kind}`, { method: 'POST', body });
          }
          closeModal();
          toast(isEdit ? 'Updated' : 'Published', 'success');
          render();
        } catch (error) {
          $('#contentErr', box).textContent = error.message;
          btn.disabled = false;
          btn.textContent = isEdit ? 'Save changes' : 'Publish';
        }
      };
    },
  );
}

function openContentDetails(kind, item) {
  openModal(
    `<div class="modal-head"><div>${badge(
      item.departmentCode?.toUpperCase() || 'SIOT',
      'dept',
    )}<h3>${esc(item.title)}</h3></div><button class="icon-btn" data-close>✕</button></div>
     <p class="detail-body">${esc(item.body)}</p>
     ${item.imageUrl ? `<img src="${esc(item.imageUrl)}" alt="">` : ''}
     ${item.deadline ? `<div class="notice">Deadline: <b>${fmtDate(item.deadline)}</b></div>` : ''}
     <div class="meta">Published by ${esc(item.authorName || 'System')} (${roleLabel(
       item.authorRole || 'staff',
     )}) • ${fmtDateTime(item.createdAt)}</div>
     <div class="action-row">
       ${
         canEditItem(item)
           ? `<button class="ghost" id="detailEdit">Edit</button>
              <button class="danger" id="detailDelete">Delete</button>`
           : ''
       }
       <button class="ghost" data-close>Close</button>
     </div>`,
    (box) => {
      $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
      const edit = $('#detailEdit', box);
      if (edit) edit.onclick = () => openContentForm(kind, item);
      const del = $('#detailDelete', box);
      if (del)
        del.onclick = async () => {
          if (!confirm('Delete this item permanently?')) return;
          try {
            await api(`/${kind}/${item.id}`, { method: 'DELETE' });
            closeModal();
            toast('Deleted', 'success');
            render();
          } catch (error) {
            toast(error.message, 'error');
          }
        };
    },
  );
}

/* ---------------------------------------------------------------- */
/* Page binders                                                      */
/* ---------------------------------------------------------------- */
function bindPage() {
  bindDeptFilter();
  bindCommon();
  const route = state.route;
  if (route === 'home') bindHome();
  if (route === 'feed') bindFeed();
  if (route === 'attendance') bindAttendance();
  if (route === 'approvals') bindApprovals();
  if (route === 'users') bindUsers();
  if (route === 'complaints') bindComplaints();
  if (route === 'learn') bindLearn();
  if (route === 'profile') bindProfile();
  if (route === 'notifications') bindNotifications();
  if (route === 'scan') bindScan();
  if (route === 'settings') bindSettings();
}

function bindCommon() {
  $$('[data-go]').forEach((btn) => (btn.onclick = () => go(btn.dataset.go)));
  $$('[data-approve]').forEach((btn) => (btn.onclick = () => approveUser(btn.dataset.approve)));
}

function bindHome() {
  const scan = $('#scanNow');
  if (scan) scan.onclick = openScanner;
  const quick = $('#quickGenerate');
  if (quick) quick.onclick = openGenerateQr;
  const openAttendance = $('#openAttendance');
  if (openAttendance) openAttendance.onclick = () => go('attendance');
  const allApprovals = $('#allApprovals');
  if (allApprovals) allApprovals.onclick = () => go('approvals');
  const goFeed = $('#goFeed');
  if (goFeed) goFeed.onclick = () => go('feed');
}

function bindFeed() {
  $$('#feedTabs button').forEach((btn) => {
    btn.onclick = () => {
      state.feedTab = btn.dataset.tab;
      state.feedSearch = '';
      render();
    };
  });
  const search = $('#feedSearch');
  if (search)
    search.oninput = () => {
      state.feedSearch = search.value;
      const term = search.value.trim().toLowerCase();
      $$('.feed-card').forEach((card) => {
        card.style.display = !term || card.dataset.search.includes(term) ? '' : 'none';
      });
    };
  const publish = $('#publishBtn');
  if (publish) publish.onclick = () => openContentForm(state.feedTab);

  $$('[data-view]').forEach((btn) => {
    btn.onclick = () => {
      const item = state.page.find((i) => i.id === btn.dataset.view);
      if (item) openContentDetails(state.feedTab, item);
    };
  });
  $$('[data-edit]').forEach((btn) => {
    btn.onclick = () => {
      const item = state.page.find((i) => i.id === btn.dataset.edit);
      if (item) openContentForm(state.feedTab, item);
    };
  });
  $$('[data-delete]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Delete this item permanently?')) return;
      try {
        await api(`/${state.feedTab}/${btn.dataset.delete}`, { method: 'DELETE' });
        toast('Deleted', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
}

function bindAttendance() {
  const scan = $('#scanNow');
  if (scan) scan.onclick = openScanner;
  const manual = $('#manualScanBtn');
  if (manual)
    manual.onclick = () =>
      openModal(
        `<div class="modal-head"><h3>Enter attendance code</h3><button class="icon-btn" data-close>✕</button></div>
         <p class="muted small">Paste the full QR link or the code shared by your staff.</p>
         <input id="manualToken" placeholder="Attendance code or link">
         <button class="primary" id="manualSubmit">Mark attendance</button>`,
        (box) => {
          $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
          const submit = () => submitToken($('#manualToken', box).value);
          $('#manualSubmit', box).onclick = submit;
          $('#manualToken', box).addEventListener('keydown', (e) => {
            if (e.key === 'Enter') submit();
          });
        },
      );

  const generate = $('#generateQr');
  if (generate) generate.onclick = openGenerateQr;

  $$('[data-qr]').forEach((btn) => (btn.onclick = () => openQrModal(btn.dataset.qr)));
  $$('[data-details]').forEach((btn) => (btn.onclick = () => openSessionDetails(btn.dataset.details)));
  $$('[data-finalize]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Finalize attendance? Unmarked students will be marked absent.')) return;
      try {
        await api(`/attendance/sessions/${btn.dataset.finalize}/finalize`, { method: 'POST' });
        toast('Attendance finalized', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
  $$('[data-close]').forEach((btn) => {
    if (!btn.dataset.close) return;
    btn.onclick = async () => {
      if (!confirm('Close the QR now? Students will no longer be able to scan.')) return;
      try {
        await api(`/attendance/sessions/${btn.dataset.close}/close`, { method: 'POST' });
        toast('QR closed', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
  $$('[data-delete-session]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Delete this attendance session and its records?')) return;
      try {
        await api(`/attendance/sessions/${btn.dataset.deleteSession}`, { method: 'DELETE' });
        toast('Session deleted', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
}

async function approveUser(userId) {
  try {
    await api(`/approvals/${userId}/approve`, { method: 'POST', body: {} });
    toast('Account approved', 'success');
    render();
  } catch (error) {
    toast(error.message, 'error');
  }
}

function bindApprovals() {
  $$('[data-approve-user]').forEach((btn) => (btn.onclick = () => approveUser(btn.dataset.approveUser)));
  $$('[data-reject-user]').forEach((btn) => {
    btn.onclick = () => {
      openModal(
        `<div class="modal-head"><h3>Decline request</h3><button class="icon-btn" data-close>✕</button></div>
         <label>Reason (optional, shared with the applicant)</label>
         <textarea id="rejectReason" rows="3" maxlength="500"></textarea>
         <div class="action-row">
           <button class="danger" id="confirmReject">Decline request</button>
           <button class="ghost" data-close>Cancel</button>
         </div>`,
        (box) => {
          $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
          $('#confirmReject', box).onclick = async () => {
            try {
              await api(`/approvals/${btn.dataset.rejectUser}/reject`, {
                method: 'POST',
                body: { reason: $('#rejectReason', box).value.trim() },
              });
              closeModal();
              toast('Request declined', 'success');
              render();
            } catch (error) {
              toast(error.message, 'error');
            }
          };
        },
      );
    };
  });
}

function bindUsers() {
  const search = $('#userSearch');
  if (search) {
    search.addEventListener('change', () => {
      state.userSearch = search.value.trim();
      render();
    });
    search.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        state.userSearch = search.value.trim();
        render();
      }
    });
  }
  const role = $('#userRoleFilter');
  if (role)
    role.onchange = () => {
      state.userRoleFilter = role.value;
      render();
    };
  const status = $('#userStatusFilter');
  if (status)
    status.onchange = () => {
      state.userStatusFilter = status.value;
      render();
    };
  $$('[data-approve-user]').forEach((btn) => (btn.onclick = () => approveUser(btn.dataset.approveUser)));
  $$('[data-suspend]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Suspend this account? They will be signed out immediately.')) return;
      try {
        await api(`/users/${btn.dataset.suspend}/status`, {
          method: 'PATCH',
          body: { status: 'suspended' },
        });
        toast('Account suspended', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
  $$('[data-reactivate]').forEach((btn) => {
    btn.onclick = async () => {
      try {
        await api(`/users/${btn.dataset.reactivate}/status`, {
          method: 'PATCH',
          body: { status: 'approved' },
        });
        toast('Account reactivated', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
  $$('[data-delete-user]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Remove this account permanently?')) return;
      try {
        await api(`/users/${btn.dataset.deleteUser}`, { method: 'DELETE' });
        toast('Account removed', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
}

function bindComplaints() {
  const submit = $('#submitComplaint');
  if (submit)
    submit.onclick = async () => {
      const body = $('#complaintBody').value.trim();
      if (body.length < 5) return toast('Describe the issue first.', 'error');
      submit.disabled = true;
      submit.textContent = 'Submitting…';
      try {
        const imageUrl = await uploadImage($('#complaintImage'));
        const data = await api('/complaints', {
          method: 'POST',
          body: { category: $('#complaintCategory').value, body, imageUrl: imageUrl || undefined },
        });
        toast(data.message, 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
        submit.disabled = false;
        submit.textContent = 'Submit complaint';
      }
    };

  $$('[data-complaint-status]').forEach((btn) => {
    btn.onclick = () => {
      state.complaintStatus = btn.dataset.complaintStatus;
      render();
    };
  });
  $$('[data-resolve]').forEach((btn) => {
    btn.onclick = () => {
      const status = btn.dataset.status;
      openModal(
        `<div class="modal-head"><h3>${status === 'resolved' ? 'Resolve' : 'Reopen'} complaint</h3><button class="icon-btn" data-close>✕</button></div>
         ${
           status === 'resolved'
             ? `<label>Resolution note (shared with the student)</label><textarea id="resolutionNote" rows="3" maxlength="2000"></textarea>`
             : '<p class="muted">This will move the complaint back to open.</p>'
         }
         <button class="primary" id="confirmResolve">Confirm</button>`,
        (box) => {
          $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
          $('#confirmResolve', box).onclick = async () => {
            try {
              await api(`/complaints/${btn.dataset.resolve}`, {
                method: 'PATCH',
                body: {
                  status,
                  resolutionNote: $('#resolutionNote', box)?.value.trim() || '',
                },
              });
              closeModal();
              toast('Complaint updated', 'success');
              render();
            } catch (error) {
              toast(error.message, 'error');
            }
          };
        },
      );
    };
  });
  $$('[data-delete-complaint]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Delete this complaint?')) return;
      try {
        await api(`/complaints/${btn.dataset.deleteComplaint}`, { method: 'DELETE' });
        toast('Deleted', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
}

function bindLearn() {
  const add = $('#addResource');
  if (add)
    add.onclick = () => {
      openModal(
        `<div class="modal-head"><h3>Add learning resource</h3><button class="icon-btn" data-close>✕</button></div>
         <form id="resourceForm">
           ${
             state.me.role === 'super_admin'
               ? `<label>Visibility</label><select id="resDept">${deptOptions(state.deptFilter, {
                   global: true,
                 })}</select>`
               : `<p class="note small">For <b>${esc(state.me.departmentName)}</b></p>`
           }
           <label>Title</label><input id="resTitle" maxlength="200">
           <label>Description</label><textarea id="resDesc" rows="3"></textarea>
           <label>Link (optional)</label><input id="resLink" placeholder="https://…">
           <label>Category</label><input id="resCat" placeholder="e.g. Coding, Design">
           <label>Image (optional)</label><input type="file" id="resImage" accept="image/*">
           <p class="err" id="resErr"></p>
           <button class="primary" type="submit">Add resource</button>
         </form>`,
        (box) => {
          $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
          $('#resourceForm', box).onsubmit = async (event) => {
            event.preventDefault();
            const btn = event.target.querySelector('button[type=submit]');
            btn.disabled = true;
            try {
              const imageUrl = await uploadImage($('#resImage', box));
              const body = {
                title: $('#resTitle', box).value.trim(),
                description: $('#resDesc', box).value.trim(),
                link: $('#resLink', box).value.trim(),
                category: $('#resCat', box).value.trim() || 'General',
                imageUrl: imageUrl || undefined,
              };
              if (state.me.role === 'super_admin') body.departmentCode = $('#resDept', box).value;
              await api('/resources', { method: 'POST', body });
              closeModal();
              toast('Resource added', 'success');
              render();
            } catch (error) {
              $('#resErr', box).textContent = error.message;
              btn.disabled = false;
            }
          };
        },
      );
    };

  $$('[data-complete]').forEach((btn) => {
    btn.onclick = async () => {
      try {
        const data = await api(`/resources/${btn.dataset.complete}/complete`, { method: 'POST' });
        toast(data.completed ? 'Marked complete' : 'Marked incomplete', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
  $$('[data-delete-resource]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Delete this resource?')) return;
      try {
        await api(`/resources/${btn.dataset.deleteResource}`, { method: 'DELETE' });
        toast('Deleted', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });

  const addCert = $('#addCertificate');
  if (addCert)
    addCert.onclick = () =>
      openModal(
        `<div class="modal-head"><h3>Add certificate</h3><button class="icon-btn" data-close>✕</button></div>
         <form id="certForm">
           <label>Certificate name</label><input id="certName" maxlength="160">
           <label>Issued by</label><input id="certIssuer" maxlength="160">
           <label>Issue date</label><input id="certDate" type="date">
           <label>Note / link</label><textarea id="certNote" rows="2"></textarea>
           <label>Certificate image</label><input type="file" id="certImage" accept="image/*">
           <p class="err" id="certErr"></p>
           <button class="primary" type="submit">Save certificate</button>
         </form>`,
        (box) => {
          $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
          $('#certForm', box).onsubmit = async (event) => {
            event.preventDefault();
            const btn = event.target.querySelector('button[type=submit]');
            btn.disabled = true;
            try {
              const imageUrl = await uploadImage($('#certImage', box));
              await api('/certificates', {
                method: 'POST',
                body: {
                  name: $('#certName', box).value.trim(),
                  issuer: $('#certIssuer', box).value.trim(),
                  issuedOn: $('#certDate', box).value || null,
                  note: $('#certNote', box).value.trim(),
                  imageUrl: imageUrl || undefined,
                },
              });
              closeModal();
              toast('Certificate saved', 'success');
              render();
            } catch (error) {
              $('#certErr', box).textContent = error.message;
              btn.disabled = false;
            }
          };
        },
      );
  $$('[data-delete-cert]').forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm('Remove this certificate?')) return;
      try {
        await api(`/certificates/${btn.dataset.deleteCert}`, { method: 'DELETE' });
        toast('Removed', 'success');
        render();
      } catch (error) {
        toast(error.message, 'error');
      }
    };
  });
}

function bindProfile() {
  $('#logoutBtn').onclick = logout;
  $('#editProfile').onclick = () => {
    const me = state.me;
    openModal(
      `<div class="modal-head"><h3>Edit profile</h3><button class="icon-btn" data-close>✕</button></div>
       <form id="profileForm">
         <label>Full name</label><input id="profName" value="${esc(me.fullName)}">
         <label>Phone</label><input id="profPhone" value="${esc(me.phone || '')}">
         ${
           me.role === 'student'
             ? `<label>Roll number</label><input id="profRoll" value="${esc(me.rollNumber || '')}">
                <label>Year</label><select id="profYear">${['FY', 'SY', 'TY']
                  .map((y) => `<option${me.academicYear === y ? ' selected' : ''}>${y}</option>`)
                  .join('')}</select>`
             : ''
         }
         <label>Profile photo (optional)</label><input type="file" id="profPhoto" accept="image/*">
         <p class="err" id="profErr"></p>
         <button class="primary" type="submit">Save profile</button>
       </form>`,
      (box) => {
        $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
        $('#profileForm', box).onsubmit = async (event) => {
          event.preventDefault();
          const btn = event.target.querySelector('button[type=submit]');
          btn.disabled = true;
          try {
            const avatarUrl = await uploadImage($('#profPhoto', box));
            const body = {
              fullName: $('#profName', box).value.trim(),
              phone: $('#profPhone', box).value.trim(),
            };
            if (me.role === 'student') {
              body.rollNumber = $('#profRoll', box).value.trim();
              body.academicYear = $('#profYear', box).value;
            }
            if (avatarUrl) body.avatarUrl = avatarUrl;
            const data = await api('/auth/profile', { method: 'PATCH', body });
            state.me = data.user;
            closeModal();
            toast('Profile updated', 'success');
            render();
          } catch (error) {
            $('#profErr', box).textContent = error.message;
            btn.disabled = false;
          }
        };
      },
    );
  };
  $('#changePassword').onclick = () =>
    openModal(
      `<div class="modal-head"><h3>Change password</h3><button class="icon-btn" data-close>✕</button></div>
       <form id="passForm">
         <label>Current password</label><input id="curPass" type="password" autocomplete="current-password">
         <label>New password</label><input id="newPass" type="password" autocomplete="new-password" placeholder="Min 8 chars, letter + number">
         <label>Confirm new password</label><input id="newPass2" type="password" autocomplete="new-password">
         <p class="err" id="passErr"></p>
         <button class="primary" type="submit">Update password</button>
       </form>`,
      (box) => {
        $$('[data-close]', box).forEach((b) => (b.onclick = closeModal));
        $('#passForm', box).onsubmit = async (event) => {
          event.preventDefault();
          if ($('#newPass', box).value !== $('#newPass2', box).value) {
            $('#passErr', box).textContent = 'New passwords do not match.';
            return;
          }
          const btn = event.target.querySelector('button[type=submit]');
          btn.disabled = true;
          try {
            await api('/auth/change-password', {
              method: 'POST',
              body: {
                currentPassword: $('#curPass', box).value,
                newPassword: $('#newPass', box).value,
              },
            });
            closeModal();
            toast('Password updated', 'success');
          } catch (error) {
            $('#passErr', box).textContent = error.message;
            btn.disabled = false;
          }
        };
      },
    );
  $('#notificationsBtn').onclick = () => go('notifications');
}

function bindNotifications() {
  $('#markAllRead').onclick = async () => {
    try {
      await api('/notifications/read-all', { method: 'POST' });
      setNotifBadge(0);
      render();
    } catch (error) {
      toast(error.message, 'error');
    }
  };
  $('#backHome').onclick = () => go('home');
  $$('[data-notif]').forEach((btn) => {
    btn.onclick = async () => {
      try {
        await api(`/notifications/${btn.dataset.notif}/read`, { method: 'POST' });
      } catch {
        /* ignore */
      }
      const link = btn.dataset.link || '';
      if (link) {
        const route = link.replace(/^#/, '');
        if (route) go(route);
        else render();
      } else {
        render();
      }
    };
  });
}

function bindScan() {
  $$('[data-close]').forEach((b) => (b.onclick = closeModal));
  const again = $('#scanAgain');
  if (again)
    again.onclick = () => {
      state.scanState = null;
      openScanner();
    };
  const goAtt = $('#goAttendance');
  if (goAtt) goAtt.onclick = () => go('attendance');
  const manual = $('#submitManual');
  if (manual) manual.onclick = () => submitToken($('#manualToken').value);
}

function bindSettings() {
  $('#saveSettings').onclick = async () => {
    const btn = $('#saveSettings');
    btn.disabled = true;
    try {
      await api('/settings', {
        method: 'PATCH',
        body: {
          institutionName: $('#setName').value.trim(),
          collegeStart: $('#setStart').value,
          collegeEnd: $('#setEnd').value,
          backdateMaxDays: Number($('#setBackdateDays').value),
          backdateValidHours: Number($('#setBackdateHours').value),
        },
      });
      toast('Settings saved', 'success');
      state.config = await api('/auth/config');
      render();
    } catch (error) {
      toast(error.message, 'error');
      btn.disabled = false;
    }
  };
}

/* ---------------------------------------------------------------- */
/* Connectivity + global events                                      */
/* ---------------------------------------------------------------- */
function netbar() {
  const el = $('#netbar');
  if (!el) return;
  if (navigator.onLine) {
    el.textContent = '🟢 Online — synced with the campus server';
    el.className = 'net-on';
  } else {
    el.textContent = '🔴 Offline — sign-in and live data need a connection';
    el.className = 'net-off';
  }
}

window.addEventListener('online', netbar);
window.addEventListener('offline', netbar);
window.addEventListener('hashchange', () => render());

document.addEventListener('click', (event) => {
  if (event.target.id === 'modal') closeModal();
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && modalIsOpen()) closeModal();
});

/* ---------------------------------------------------------------- */
/* Start                                                             */
/* ---------------------------------------------------------------- */
setTimeout(() => {
  const splash = $('#splash');
  if (splash) {
    splash.classList.add('gone');
    setTimeout(() => splash.remove(), 550);
  }
}, 1300);

boot();
