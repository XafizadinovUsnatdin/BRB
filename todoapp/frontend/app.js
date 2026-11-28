// API base URL:
// - Docker compose (nginx) ishlaganda: `/api` (nginx reverse-proxy backend'ga o'tkazadi)
// - Lokal run (frontend `python -m http.server`) uchun: `http://127.0.0.1:8000`
const API_BASE_CANDIDATES = ["/api", "http://127.0.0.1:8000", "http://localhost:8000"];
let API_URL = localStorage.getItem("apiBase") || API_BASE_CANDIDATES[0];

async function fetchApi(path, options = {}) {
  const bases = [API_URL, ...API_BASE_CANDIDATES.filter((b) => b !== API_URL)];
  let lastError = null;

  for (const base of bases) {
    try {
      const response = await fetch(`${base}${path}`, options);

      // Agar `/api` proxy yo'q bo'lsa, odatda frontend serverdan HTML 404 qaytadi.
      // Bunday holatda avtomatik fallback qilib to'g'ridan-to'g'ri 8000-portdagi backend'ga urinamiz.
      if (base === "/api" && response.status === 404) {
        const contentType = response.headers.get("content-type") || "";
        if (contentType.includes("text/html")) {
          lastError = new Error("API proxy topilmadi");
          continue;
        }
      }

      API_URL = base;
      localStorage.setItem("apiBase", API_URL);
      return response;
    } catch (err) {
      lastError = err;
    }
  }

  throw lastError || new Error("Failed to fetch");
}

const MONTH_NAMES_UZ = [
  "Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun",
  "Iyul", "Avgust", "Sentabr", "Oktabr", "Noyabr", "Dekabr"
];

const elements = {
  authPage: document.getElementById("auth-page"),
  appPage: document.getElementById("app-page"),

  regUsername: document.getElementById("reg-username"),
  regPassword: document.getElementById("reg-password"),
  loginUsername: document.getElementById("login-username"),
  loginPassword: document.getElementById("login-password"),
  registerBtn: document.getElementById("register-btn"),
  loginBtn: document.getElementById("login-btn"),
  logoutBtn: document.getElementById("logout-btn"),

  notifyBox: document.getElementById("notify-box"),
  notifyBtn: document.getElementById("notify-btn"),
  notifyCount: document.getElementById("notify-count"),
  notifyPopover: document.getElementById("notify-popover"),
  notifyList: document.getElementById("notify-list"),

  grid: document.getElementById("calendar-grid"),
  monthLabel: document.getElementById("month-label"),
  yearLabel: document.getElementById("year-label"),
  prevMonth: document.getElementById("prev-month"),
  nextMonth: document.getElementById("next-month"),
  today: document.getElementById("today"),

  selectedDate: document.getElementById("selected-date"),
  selectedSubtitle: document.getElementById("selected-subtitle"),
  status: document.getElementById("status"),
  taskList: document.getElementById("task-list"),

  openAdd: document.getElementById("open-add"),
  createForm: document.getElementById("create-form"),
  cancelAdd: document.getElementById("cancel-add"),
  submitBtn: document.getElementById("submit-btn"),
  title: document.getElementById("title"),
  description: document.getElementById("description"),
};

let viewDate = startOfMonth(new Date());
let selectedDate = stripTime(new Date());
let tasks = [];
let editTaskId = null;

function stripTime(date) {
  return new Date(date.getFullYear(), date.getMonth(), date.getDate());
}

function startOfMonth(date) {
  return new Date(date.getFullYear(), date.getMonth(), 1);
}

function endOfMonth(date) {
  return new Date(date.getFullYear(), date.getMonth() + 1, 0);
}

function addDays(date, days) {
  const d = new Date(date);
  d.setDate(d.getDate() + days);
  return stripTime(d);
}

function isoDate(date) {
  const y = date.getFullYear();
  const m = String(date.getMonth() + 1).padStart(2, "0");
  const d = String(date.getDate()).padStart(2, "0");
  return `${y}-${m}-${d}`;
}

function parseIsoDate(iso) {
  const [y, m, d] = iso.split("-").map(Number);
  return stripTime(new Date(y, m - 1, d));
}

function sameDay(a, b) {
  return (
    a.getFullYear() === b.getFullYear() &&
    a.getMonth() === b.getMonth() &&
    a.getDate() === b.getDate()
  );
}

function startOfWeekMonday(date) {
  const d = stripTime(date);
  const day = d.getDay();
  const diff = day === 0 ? -6 : 1 - day;
  return addDays(d, diff);
}

function endOfWeekSunday(date) {
  return addDays(startOfWeekMonday(date), 6);
}

function calendarRangeForMonth(date) {
  return {
    start: startOfWeekMonday(startOfMonth(date)),
    end: endOfWeekSunday(endOfMonth(date)),
  };
}

function getISOWeekNumber(date) {
  const d = stripTime(date);
  const day = d.getDay() || 7;
  d.setDate(d.getDate() + 4 - day);
  const yearStart = new Date(d.getFullYear(), 0, 1);
  const diffDays = Math.floor((d - yearStart) / 86400000) + 1;
  return Math.ceil(diffDays / 7);
}

function formatLongDate(date) {
  return new Intl.DateTimeFormat("uz-UZ", {
    weekday: "long",
    year: "numeric",
    month: "long",
    day: "numeric",
  }).format(date);
}

function escapeHtml(text) {
  return (text ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function getToken() {
  return localStorage.getItem("token");
}

function showStatus(message) {
  elements.status.textContent = message || "";
}

function showAppByAuth() {
  const token = getToken();

  if (token) {
    elements.authPage.classList.add("hidden");
    elements.appPage.classList.remove("hidden");

    elements.logoutBtn.classList.remove("hidden");
    elements.today.classList.remove("hidden");
    elements.prevMonth.classList.remove("hidden");
    elements.nextMonth.classList.remove("hidden");
    elements.notifyBox.classList.remove("hidden");

    refresh();
  } else {
    elements.authPage.classList.remove("hidden");
    elements.appPage.classList.add("hidden");

    elements.logoutBtn.classList.add("hidden");
    elements.today.classList.add("hidden");
    elements.prevMonth.classList.add("hidden");
    elements.nextMonth.classList.add("hidden");
    elements.notifyBox.classList.add("hidden");

    elements.yearLabel.textContent = "";
    elements.monthLabel.textContent = "Login / Register";
  }
}

async function apiRequest(path, options = {}) {
  const token = getToken();

  const headers = {
    "Content-Type": "application/json",
    ...(options.headers || {}),
  };

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const response = await fetchApi(path, {
    ...options,
    headers,
  });

  const contentType = response.headers.get("content-type") || "";
  const data = contentType.includes("application/json")
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    const detail =
      typeof data === "object" && data && "detail" in data
        ? data.detail
        : data;

    if (response.status === 401) {
      localStorage.removeItem("token");
      showAppByAuth();
    }

    throw new Error(detail || `Xatolik: ${response.status}`);
  }

  return data;
}

function normalizeTask(task) {
  return {
    id: task.id,
    title: task.title,
    description: task.description,
    due_date: task.due_date,
    completed: task.is_done,
  };
}

async function register() {
  try {
    await apiRequest("/register", {
      method: "POST",
      body: JSON.stringify({
        username: elements.regUsername.value,
        password: elements.regPassword.value,
      }),
    });

    alert("Register bo‘ldi. Endi login qiling.");

    elements.loginUsername.value = elements.regUsername.value;
    elements.regUsername.value = "";
    elements.regPassword.value = "";
  } catch (err) {
    alert(err.message);
  }
}

async function login() {
  try {
    const formData = new URLSearchParams();
    formData.append("username", elements.loginUsername.value);
    formData.append("password", elements.loginPassword.value);

    const response = await fetchApi("/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body: formData,
    });

    const contentType = response.headers.get("content-type") || "";
    const data = contentType.includes("application/json")
      ? await response.json()
      : await response.text();

    if (!response.ok) {
      const detail =
        typeof data === "object" && data && "detail" in data
          ? data.detail
          : data;

      throw new Error(detail || "Login xato");
    }

    if (typeof data !== "object" || !data || !("access_token" in data)) {
      throw new Error("Login javobi noto‘g‘ri formatda keldi");
    }

    localStorage.setItem("token", data.access_token);

    elements.loginUsername.value = "";
    elements.loginPassword.value = "";

    showAppByAuth();
  } catch (err) {
    alert(err.message);
  }
}

function logout() {
  localStorage.removeItem("token");
  tasks = [];
  closeForm();
  closeNotifications();
  showAppByAuth();
}

async function getTasksFromApi(startDate, endDate) {
  const data = await apiRequest(
    `/tasks?start_date=${isoDate(startDate)}&end_date=${isoDate(endDate)}`
  );

  return data.map(normalizeTask);
}

async function createTask(payload) {
  const task = await apiRequest("/tasks", {
    method: "POST",
    body: JSON.stringify({
      title: payload.title,
      description: payload.description,
      due_date: payload.due_date,
    }),
  });

  return normalizeTask(task);
}

async function updateTask(taskId, patch) {
  const backendPatch = {};

  if ("title" in patch) backendPatch.title = patch.title;
  if ("description" in patch) backendPatch.description = patch.description;
  if ("due_date" in patch) backendPatch.due_date = patch.due_date;
  if ("completed" in patch) backendPatch.is_done = patch.completed;

  const task = await apiRequest(`/tasks/${taskId}`, {
    method: "PUT",
    body: JSON.stringify(backendPatch),
  });

  return normalizeTask(task);
}

async function deleteTask(taskId) {
  return apiRequest(`/tasks/${taskId}`, {
    method: "DELETE",
  });
}

function getTasksForDate(date) {
  const key = isoDate(date);
  return tasks.filter((task) => task.due_date === key);
}

function getNext5DaysTasks() {
  const today = stripTime(new Date());
  const end = addDays(today, 5);

  return tasks
    .filter((task) => {
      if (!task.due_date) return false;
      const taskDate = parseIsoDate(task.due_date);
      return taskDate >= today && taskDate <= end;
    })
    .sort((a, b) => {
      if (a.due_date !== b.due_date) {
        return a.due_date < b.due_date ? -1 : 1;
      }

      if (a.completed !== b.completed) {
        return a.completed ? 1 : -1;
      }

      return a.id - b.id;
    });
}

function renderNotifications() {
  const upcoming = getNext5DaysTasks();

  elements.notifyCount.hidden = upcoming.length === 0;
  elements.notifyCount.textContent = String(upcoming.length);

  if (upcoming.length === 0) {
    elements.notifyList.innerHTML = `<li class="notify-empty">Keyingi 5 kunda task yo‘q.</li>`;
    return;
  }

  elements.notifyList.innerHTML = upcoming
    .map((task) => {
      const due = parseIsoDate(task.due_date);
      const titleClass = task.completed ? "notify-task done" : "notify-task";

      return `
        <li class="notify-item" data-date="${task.due_date}">
          <div class="notify-date">${due.getDate()} ${MONTH_NAMES_UZ[due.getMonth()]}</div>
          <p class="${titleClass}">${escapeHtml(task.title)}</p>
        </li>
      `;
    })
    .join("");
}

function toggleNotifications(event) {
  event.stopPropagation();

  const isHidden = elements.notifyPopover.classList.contains("hidden");

  if (isHidden) {
    elements.notifyPopover.classList.remove("hidden");
  } else {
    elements.notifyPopover.classList.add("hidden");
  }
}

function closeNotifications() {
  elements.notifyPopover.classList.add("hidden");
}

function renderCalendar() {
  elements.yearLabel.textContent = viewDate.getFullYear();
  elements.monthLabel.textContent = MONTH_NAMES_UZ[viewDate.getMonth()];

  const range = calendarRangeForMonth(viewDate);
  const today = stripTime(new Date());
  const rows = [];

  for (
    let weekStart = range.start;
    weekStart <= range.end;
    weekStart = addDays(weekStart, 7)
  ) {
    const weekNum = getISOWeekNumber(weekStart);
    const cells = [`<div class="week-num">${weekNum}</div>`];

    for (let i = 0; i < 7; i++) {
      const d = addDays(weekStart, i);
      const key = isoDate(d);
      const dayTasks = tasks.filter((task) => task.due_date === key);
      const preview = dayTasks.slice(0, 3);

      const pills = preview
        .map((task) => {
          const cls = task.completed ? "task-pill done" : "task-pill";
          return `<div class="${cls}">${escapeHtml(task.title)}</div>`;
        })
        .join("");

      const more =
        dayTasks.length > 3
          ? `<div class="more">+${dayTasks.length - 3} more</div>`
          : "";

      const classes = [
        "day",
        d.getMonth() !== viewDate.getMonth() ? "other-month" : "",
        sameDay(d, selectedDate) ? "selected" : "",
        sameDay(d, today) ? "today" : "",
      ]
        .filter(Boolean)
        .join(" ");

      const dayNumberClass = d.getDay() === 0 ? "day-number weekend" : "day-number";

      cells.push(`
        <div class="${classes}" data-date="${key}">
          <div class="${dayNumberClass}">${d.getDate()}</div>
          <div class="day-tasks">${pills}${more}</div>
          <button class="day-add" type="button">+</button>
        </div>
      `);
    }

    rows.push(`<div class="week-row">${cells.join("")}</div>`);
  }

  elements.grid.innerHTML = rows.join("");
}

function renderPanel() {
  const selectedTasks = getTasksForDate(selectedDate);

  elements.selectedDate.textContent = formatLongDate(selectedDate);
  elements.selectedSubtitle.textContent = selectedTasks.length
    ? `${selectedTasks.length} ta task`
    : "Task yo‘q";

  if (!selectedTasks.length) {
    elements.taskList.innerHTML = `<li class="status">Hozircha task yo‘q.</li>`;
    return;
  }

  elements.taskList.innerHTML = selectedTasks
    .map((task) => {
      const titleClass = task.completed ? "task-title done" : "task-title";
      const desc = task.description
        ? `<p class="task-desc">${escapeHtml(task.description)}</p>`
        : "";

      return `
        <li class="task-item" data-id="${task.id}">
          <input class="toggle" type="checkbox" ${task.completed ? "checked" : ""} />
          <div>
            <p class="${titleClass}">${escapeHtml(task.title)}</p>
            ${desc}
          </div>
          <div class="task-actions">
            <button class="icon-btn edit" type="button">Edit</button>
            <button class="icon-btn danger delete" type="button">Delete</button>
          </div>
        </li>
      `;
    })
    .join("");
}

function renderAll() {
  renderCalendar();
  renderPanel();
  renderNotifications();
}

async function refresh() {
  try {
    showStatus("Yuklanyapti...");
    const range = calendarRangeForMonth(viewDate);
    const upcomingEnd = addDays(stripTime(new Date()), 5);

    const calendarTasks = await getTasksFromApi(range.start, range.end);
    const upcomingTasks = await getTasksFromApi(stripTime(new Date()), upcomingEnd);

    const map = new Map();

    for (const task of calendarTasks) {
      map.set(task.id, task);
    }

    for (const task of upcomingTasks) {
      map.set(task.id, task);
    }

    tasks = Array.from(map.values());

    renderAll();
    showStatus("");
  } catch (err) {
    showStatus(`Xatolik: ${err.message}`);
  }
}

function openCreateForm() {
  editTaskId = null;
  elements.submitBtn.textContent = "Saqlash";
  elements.title.value = "";
  elements.description.value = "";
  elements.createForm.classList.remove("hidden");
  elements.title.focus();
}

function openEditForm(task) {
  editTaskId = task.id;
  elements.submitBtn.textContent = "Yangilash";
  elements.title.value = task.title || "";
  elements.description.value = task.description || "";
  elements.createForm.classList.remove("hidden");
  elements.title.focus();
}

function closeForm() {
  editTaskId = null;
  elements.createForm.classList.add("hidden");
  elements.title.value = "";
  elements.description.value = "";
  elements.submitBtn.textContent = "Saqlash";
}

elements.registerBtn.addEventListener("click", register);
elements.loginBtn.addEventListener("click", login);
elements.logoutBtn.addEventListener("click", logout);

elements.notifyBtn.addEventListener("click", toggleNotifications);

elements.notifyPopover.addEventListener("click", (event) => {
  event.stopPropagation();
});

document.addEventListener("click", closeNotifications);

elements.notifyList.addEventListener("click", (event) => {
  const item = event.target.closest(".notify-item");
  if (!item) return;

  selectedDate = parseIsoDate(item.dataset.date);
  viewDate = startOfMonth(selectedDate);

  closeNotifications();
  refresh();
});

elements.prevMonth.addEventListener("click", () => {
  viewDate = startOfMonth(new Date(viewDate.getFullYear(), viewDate.getMonth() - 1, 1));
  selectedDate = startOfMonth(viewDate);
  closeForm();
  refresh();
});

elements.nextMonth.addEventListener("click", () => {
  viewDate = startOfMonth(new Date(viewDate.getFullYear(), viewDate.getMonth() + 1, 1));
  selectedDate = startOfMonth(viewDate);
  closeForm();
  refresh();
});

elements.today.addEventListener("click", () => {
  const now = stripTime(new Date());
  viewDate = startOfMonth(now);
  selectedDate = now;
  closeForm();
  refresh();
});

elements.grid.addEventListener("click", (event) => {
  const dayEl = event.target.closest(".day");
  if (!dayEl) return;

  selectedDate = parseIsoDate(dayEl.dataset.date);

  if (
    selectedDate.getMonth() !== viewDate.getMonth() ||
    selectedDate.getFullYear() !== viewDate.getFullYear()
  ) {
    viewDate = startOfMonth(selectedDate);
    refresh();
  } else {
    renderAll();
  }

  if (event.target.classList.contains("day-add")) {
    openCreateForm();
  }
});

elements.openAdd.addEventListener("click", openCreateForm);
elements.cancelAdd.addEventListener("click", closeForm);

elements.createForm.addEventListener("submit", async (event) => {
  event.preventDefault();

  const title = elements.title.value.trim();
  const description = elements.description.value.trim();

  if (!title) return;

  try {
    showStatus(editTaskId ? "Yangilanmoqda..." : "Saqlanyapti...");

    if (editTaskId) {
      await updateTask(editTaskId, {
        title,
        description: description || null,
      });
    } else {
      await createTask({
        title,
        description: description || null,
        due_date: isoDate(selectedDate),
      });
    }

    closeForm();
    await refresh();
  } catch (err) {
    showStatus(`Xatolik: ${err.message}`);
  }
});

elements.taskList.addEventListener("click", async (event) => {
  const item = event.target.closest(".task-item");
  if (!item) return;

  const taskId = Number(item.dataset.id);
  const task = tasks.find((t) => t.id === taskId);

  if (!task) return;

  try {
    if (event.target.classList.contains("toggle")) {
      await updateTask(taskId, {
        completed: event.target.checked,
      });
      await refresh();
    }

    if (event.target.classList.contains("edit")) {
      openEditForm(task);
    }

    if (event.target.classList.contains("delete")) {
      if (!confirm("Task o‘chirilsinmi?")) return;
      await deleteTask(taskId);
      await refresh();
    }
  } catch (err) {
    showStatus(`Xatolik: ${err.message}`);
  }
});

showAppByAuth();
