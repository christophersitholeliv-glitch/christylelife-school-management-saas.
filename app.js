const students = [
  { name: 'Tariro Moyo', id: 'CHS-2026-001', grade: 'Form 1', gender: 'Female', initials: 'TM', color: 'rose' },
  { name: 'Tawanda Ncube', id: 'CHS-2026-002', grade: 'Form 2', gender: 'Male', initials: 'TN', color: 'blue' },
  { name: 'Nyasha Chikore', id: 'CHS-2026-003', grade: 'Form 3', gender: 'Female', initials: 'NC', color: 'gold' },
  { name: 'Kudzai Dube', id: 'CHS-2026-004', grade: 'Form 4', gender: 'Male', initials: 'KD', color: 'green' },
  { name: 'Rudo Mlambo', id: 'CHS-2026-005', grade: 'Form 1', gender: 'Female', initials: 'RM', color: 'purple' },
  { name: 'Tinashe Chirwa', id: 'CHS-2026-006', grade: 'Form 5', gender: 'Male', initials: 'TC', color: 'teal' },
  { name: 'Chipo Nyathi', id: 'CHS-2026-007', grade: 'Form 2', gender: 'Female', initials: 'CN', color: 'blue' },
  { name: 'Farai Mupfumi', id: 'CHS-2026-008', grade: 'Form 6', gender: 'Male', initials: 'FM', color: 'rose' }
];

const $ = (selector) => document.querySelector(selector);
const loginScreen = $('#loginScreen');
const workspace = $('#workspace');
const loginForm = $('#loginForm');
const loginError = $('#loginError');
const studentRows = $('#studentRows');

function showWorkspace(email) {
  const nameFromEmail = email.split('@')[0].replace(/[._-]+/g, ' ').replace(/\b\w/g, (letter) => letter.toUpperCase());
  const name = nameFromEmail || 'School Admin';
  $('#profileName').textContent = name;
  $('#profileEmail').textContent = email;
  $('#greetingName').textContent = name.split(' ')[0];
  loginScreen.hidden = true;
  workspace.hidden = false;
  $('#todayDate').textContent = new Intl.DateTimeFormat('en', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }).format(new Date());
}

loginForm.addEventListener('submit', (event) => {
  event.preventDefault();
  const email = $('#email').value.trim();
  const password = $('#password').value;
  if (!loginForm.reportValidity()) return;
  if (password.length < 4) {
    loginError.textContent = 'Please enter a password with at least 4 characters.';
    loginError.hidden = false;
    return;
  }
  loginError.hidden = true;
  showWorkspace(email);
});

$('#togglePassword').addEventListener('click', (event) => {
  const password = $('#password');
  const visible = password.type === 'password';
  password.type = visible ? 'text' : 'password';
  event.currentTarget.textContent = visible ? 'Hide' : 'Show';
  event.currentTarget.setAttribute('aria-label', visible ? 'Hide password' : 'Show password');
});

function renderStudents() {
  const query = $('#studentSearch').value.trim().toLowerCase();
  const grade = $('#gradeFilter').value;
  const filtered = students.filter((student) => {
    const matchesQuery = `${student.name} ${student.id} ${student.grade}`.toLowerCase().includes(query);
    return matchesQuery && (grade === 'all' || student.grade === grade);
  });
  studentRows.innerHTML = filtered.map((student) => `
    <tr>
      <td><div class="student-name"><span class="student-avatar ${student.color}">${student.initials}</span><strong>${student.name}</strong></div></td>
      <td class="student-id">${student.id}</td>
      <td><span class="grade-badge">${student.grade}</span></td>
      <td>${student.gender}</td>
      <td><span class="status-badge"><i></i> Enrolled</span></td>
      <td><button class="row-more" aria-label="More options for ${student.name}" title="More options">···</button></td>
    </tr>`).join('');
  $('#emptyState').hidden = filtered.length !== 0;
  $('#resultCount').textContent = filtered.length ? `Showing ${filtered.length} sample ${filtered.length === 1 ? 'student' : 'students'} of 248 enrolled` : 'No matching students';
}

$('#studentSearch').addEventListener('input', renderStudents);
$('#gradeFilter').addEventListener('change', renderStudents);

function setView(view) {
  const isStudents = view === 'students';
  $('#dashboardView').hidden = isStudents;
  $('#studentsView').hidden = !isStudents;
  $('#breadcrumbCurrent').textContent = isStudents ? 'Students' : 'Dashboard';
  document.querySelectorAll('.nav-item').forEach((item) => {
    const active = item.dataset.view === view;
    item.classList.toggle('active', active);
    if (active) item.setAttribute('aria-current', 'page');
    else item.removeAttribute('aria-current');
  });
  $('#sidebar').classList.remove('sidebar-open');
  if (isStudents) renderStudents();
}

document.querySelectorAll('.nav-item').forEach((item) => item.addEventListener('click', () => setView(item.dataset.view)));
$('#dashboardStudents').addEventListener('click', () => setView('students'));
$('#logoutButton').addEventListener('click', () => {
  workspace.hidden = true;
  loginScreen.hidden = false;
  loginForm.reset();
  $('#password').type = 'password';
  $('#togglePassword').textContent = 'Show';
  setView('dashboard');
});
$('#mobileMenu').addEventListener('click', () => $('#sidebar').classList.toggle('sidebar-open'));

document.addEventListener('click', (event) => {
  if (!event.target.closest('#sidebar') && !event.target.closest('#mobileMenu')) $('#sidebar').classList.remove('sidebar-open');
});
