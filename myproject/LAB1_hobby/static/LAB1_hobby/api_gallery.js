const loadBtn = document.getElementById("load-photos-btn");
const filterSelect = document.getElementById("featured-filter");
const loadingBox = document.getElementById("api-loading");
const messageBox = document.getElementById("api-message");
const resultsContainer = document.getElementById("api-results");

function setLoading(isLoading) {
    loadingBox.style.display = isLoading ? "block" : "none";
    loadBtn.disabled = isLoading;
}

function showStatus(text, type) {
    messageBox.textContent = text;
    messageBox.className = `status-box ${type}`;
}

function clearStatus() {
    messageBox.textContent = "";
    messageBox.className = "status-box";
}

function renderItems(items) {
    resultsContainer.textContent = "";

    if (!Array.isArray(items) || items.length === 0) {
        showStatus("Brak rekordów spełniających wybrane kryteria.", "empty");
        return;
    }

    clearStatus();

    items.forEach((item) => {
        const card = document.createElement("article");
        card.className = "api-card";

        const titleEl = document.createElement("h4");
        titleEl.textContent = item.title;

        const dateEl = document.createElement("p");
        dateEl.textContent = `Data wykonania: ${item.photo_date}`;

        const cameraEl = document.createElement("p");
        cameraEl.textContent = `Sprzęt: ${item.camera_model || "Brak danych"}`;

        const descEl = document.createElement("p");
        descEl.textContent = item.description;

        const badgeEl = document.createElement("span");
        badgeEl.className = item.is_featured ? "badge-featured" : "badge-standard";
        badgeEl.textContent = item.is_featured ? "Wyróżnione" : "Standardowe";

        const linkEl = document.createElement("a");
        linkEl.href = `/lab1/gallery/${item.id}/`;
        linkEl.textContent = "Zobacz szczegóły";
        linkEl.style.display = "block";
        linkEl.style.marginTop = "10px";

        card.appendChild(titleEl);
        card.appendChild(dateEl);
        card.appendChild(cameraEl);
        card.appendChild(descEl);
        card.appendChild(badgeEl);
        card.appendChild(linkEl);

        resultsContainer.appendChild(card);
    });
}

async function fetchPhotos() {
    clearStatus();
    setLoading(true);

    const selectedFilter = filterSelect.value;
    const url = selectedFilter
        ? `/api/items/?featured=${encodeURIComponent(selectedFilter)}`
        : "/api/items/";

    try {
        const response = await fetch(url);
        const data = await response.json().catch(() => ({}));

        if (!response.ok) {
            throw new Error(data.error || `Błąd serwera HTTP (${response.status}).`);
        }

        renderItems(data.items || []);
    } catch (error) {
        resultsContainer.textContent = "";
        showStatus(
            error.message || "Nie udało się połączyć z API. Spróbuj ponownie.",
            "error"
        );
    } finally {
        setLoading(false);
    }
}

loadBtn.addEventListener("click", fetchPhotos);
