let allTasks = [];
let currentFilter = "all";

const taskForm = document.getElementById("task-form");
const taskInput = document.getElementById("task-input");
const taskList = document.getElementById("task-list");
const messageBox = document.getElementById("message-box");
const totalCountEl = document.getElementById("total-count");
const completedCountEl = document.getElementById("completed-count");
const filterButtons = document.querySelectorAll(".filters button");

function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) {
        return parts.pop().split(";").shift();
    }
    const hiddenInput = document.querySelector(`input[name="${name}"]`);
    if (hiddenInput && hiddenInput.value) {
        return hiddenInput.value;
    }
    return "";
}

function showMessage(text, type = "error") {
    messageBox.textContent = text;
    messageBox.className = `message ${type}`;
}

function clearMessage() {
    messageBox.textContent = "";
    messageBox.className = "message";
}

function updateCounters(tasks) {
    const total = tasks.length;
    const completed = tasks.filter((task) => task.completed).length;
    totalCountEl.textContent = String(total);
    completedCountEl.textContent = String(completed);
}

function getFilteredTasks(tasks, filter) {
    if (filter === "active") {
        return tasks.filter((task) => !task.completed);
    }
    if (filter === "completed") {
        return tasks.filter((task) => task.completed);
    }
    return tasks;
}

function renderTasks(tasks) {
    updateCounters(tasks);
    const visibleTasks = getFilteredTasks(tasks, currentFilter);
    taskList.textContent = "";

    if (visibleTasks.length === 0) {
        const emptyItem = document.createElement("li");
        emptyItem.className = "task-item";
        emptyItem.textContent = "Brak zadań spełniających kryteria.";
        taskList.appendChild(emptyItem);
        return;
    }

    visibleTasks.forEach((task) => {
        const li = document.createElement("li");
        li.className = `task-item ${task.completed ? "completed" : "active"}`;

        const titleSpan = document.createElement("span");
        titleSpan.className = "task-title";
        titleSpan.textContent = task.title;

        const actionsDiv = document.createElement("div");
        actionsDiv.className = "task-actions";

        const toggleBtn = document.createElement("button");
        toggleBtn.type = "button";
        toggleBtn.textContent = task.completed ? "Oznacz jako aktywne" : "Ukończ";
        toggleBtn.addEventListener("click", () => toggleTask(task));

        const deleteBtn = document.createElement("button");
        deleteBtn.type = "button";
        deleteBtn.textContent = "Usuń";
        deleteBtn.addEventListener("click", () => deleteTask(task.id));

        actionsDiv.appendChild(toggleBtn);
        actionsDiv.appendChild(deleteBtn);

        li.appendChild(titleSpan);
        li.appendChild(actionsDiv);
        taskList.appendChild(li);
    });
}

async function loadTasks() {
    try {
        const response = await fetch("/api/tasks/");
        const data = await response.json().catch(() => ({}));
        if (!response.ok) {
            throw new Error(data.error || "Nie udało się pobrać listy zadań.");
        }
        allTasks = Array.isArray(data.tasks) ? data.tasks : [];
        renderTasks(allTasks);
    } catch (error) {
        showMessage(error.message || "Błąd komunikacji z serwerem.", "error");
    }
}

async function addTask(title) {
    try {
        const response = await fetch("/api/tasks/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken"),
            },
            body: JSON.stringify({ title }),
        });
        const data = await response.json().catch(() => ({}));
        if (!response.ok) {
            throw new Error(data.error || "Nie udało się dodać zadania.");
        }
        clearMessage();
        taskInput.value = "";
        await loadTasks();
    } catch (error) {
        showMessage(error.message || "Błąd podczas dodawania zadania.", "error");
    }
}

async function toggleTask(task) {
    try {
        const response = await fetch(`/api/tasks/${task.id}/`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken"),
            },
            body: JSON.stringify({ completed: !task.completed }),
        });
        const data = await response.json().catch(() => ({}));
        if (!response.ok) {
            throw new Error(data.error || "Nie udało się zmienić statusu zadania.");
        }
        clearMessage();
        await loadTasks();
    } catch (error) {
        showMessage(error.message || "Błąd podczas aktualizacji zadania.", "error");
    }
}

async function deleteTask(taskId) {
    try {
        const response = await fetch(`/api/tasks/${taskId}/`, {
            method: "DELETE",
            headers: {
                "X-CSRFToken": getCookie("csrftoken"),
            },
        });
        const data = await response.json().catch(() => ({}));
        if (!response.ok) {
            throw new Error(data.error || "Nie udało się usunąć zadania.");
        }
        clearMessage();
        await loadTasks();
    } catch (error) {
        showMessage(error.message || "Błąd podczas usuwania zadania.", "error");
    }
}

taskForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const trimmed = taskInput.value.trim();
    if (!trimmed) {
        showMessage("Treść zadania nie może być pusta.", "error");
        taskInput.focus();
        return;
    }
    addTask(trimmed);
});

filterButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
        currentFilter = btn.dataset.filter;
        filterButtons.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        renderTasks(allTasks);
    });
});

document.addEventListener("DOMContentLoaded", loadTasks);
