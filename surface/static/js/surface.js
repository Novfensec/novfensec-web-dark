(() => {
    "use strict";

    // ------------------------------------------------------------------
    // 1. Instant Search Modal (works in live Django & static builds)
    // ------------------------------------------------------------------
    const searchDialog = document.getElementById("nfsSearchDialog");
    const searchInput = document.getElementById("nfsSearchInput");
    const searchResults = document.getElementById("nfsSearchResults");
    const searchIndexEl = document.getElementById("nfs-search-index");
    let searchIndex = [];

    if (searchIndexEl) {
        try {
            searchIndex = JSON.parse(searchIndexEl.textContent || "[]");
        } catch {
            searchIndex = [];
        }
    }

    const basePath = (document.body.dataset.basePath || "").replace(/\/$/, "");

    function resolveUrl(url, isExternal) {
        if (isExternal || /^https?:\/\//i.test(url) || url.startsWith("mailto:")) {
            return url;
        }
        return `${basePath}${url}`;
    }

    function escapeHtml(value) {
        return String(value)
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function renderSearchResults(query) {
        if (!searchResults) return;
        const term = (query || "").trim().toLowerCase();
        const matches = term
            ? searchIndex.filter((item) => {
                const haystack = `${item.title} ${item.kind} ${item.description} ${item.keywords || ""}`.toLowerCase();
                return term.split(/\s+/).every((part) => haystack.includes(part));
            })
            : searchIndex.slice(0, 8);

        if (matches.length === 0) {
            searchResults.innerHTML = `<div class="p-4 text-center text-muted-nfs">No matches found for &ldquo;${escapeHtml(query)}&rdquo;.</div>`;
            return;
        }

        searchResults.innerHTML = matches
            .slice(0, 10)
            .map((item) => {
                const isExternal = item.external === "true";
                const href = resolveUrl(item.url, isExternal);
                const extAttrs = isExternal ? ' target="_blank" rel="noopener noreferrer"' : "";
                return `
                    <a class="search-result-item" href="${escapeHtml(href)}"${extAttrs}>
                        <div class="min-w-0">
                            <div class="fw-semibold">${escapeHtml(item.title)}</div>
                            <div class="small text-muted-nfs line-clamp-2">${escapeHtml(item.description)}</div>
                        </div>
                        <span class="search-result-kind">${escapeHtml(item.kind)}</span>
                    </a>
                `;
            })
            .join("");
    }

    function openSearch() {
        if (!searchDialog) return;
        if (typeof searchDialog.showModal === "function") {
            if (!searchDialog.open) searchDialog.showModal();
        } else {
            searchDialog.setAttribute("open", "");
        }
        renderSearchResults(searchInput ? searchInput.value : "");
        if (searchInput) searchInput.focus();
    }

    function closeSearch() {
        if (!searchDialog) return;
        if (typeof searchDialog.close === "function" && searchDialog.open) {
            searchDialog.close();
        } else {
            searchDialog.removeAttribute("open");
        }
    }

    document.querySelectorAll("[data-open-search]").forEach((btn) => {
        btn.addEventListener("click", openSearch);
    });

    document.querySelectorAll("[data-close-search]").forEach((btn) => {
        btn.addEventListener("click", closeSearch);
    });

    if (searchDialog) {
        searchDialog.addEventListener("click", (event) => {
            if (event.target === searchDialog) closeSearch();
        });
    }

    if (searchInput) {
        searchInput.addEventListener("input", () => {
            renderSearchResults(searchInput.value);
        });
    }

    document.addEventListener("keydown", (event) => {
        const tag = event.target && event.target.tagName;
        const isEditing = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || event.target.isContentEditable;
        if ((event.key === "k" || event.key === "K") && (event.metaKey || event.ctrlKey)) {
            event.preventDefault();
            openSearch();
        } else if (event.key === "/" && !isEditing && searchDialog && !searchDialog.open) {
            event.preventDefault();
            openSearch();
        }
    });

    // ------------------------------------------------------------------
    // 2. Portfolio Category & Keyword Filter
    // ------------------------------------------------------------------
    const projectGrid = document.getElementById("projectGrid");
    if (projectGrid) {
        const cards = Array.from(projectGrid.querySelectorAll("[data-project-card]"));
        const pills = Array.from(document.querySelectorAll("[data-filter-category]"));
        const keywordInput = document.getElementById("projectSearch");
        const countLabel = document.getElementById("projectCount");
        const emptyState = document.getElementById("projectEmpty");

        const params = new URLSearchParams(window.location.search);
        let activeCategory = params.get("category") || projectGrid.dataset.initialCategory || "all";
        const validCategories = new Set(pills.map((pill) => pill.dataset.filterCategory));
        if (!validCategories.has(activeCategory)) activeCategory = "all";

        function applyFilters() {
            const term = keywordInput ? keywordInput.value.trim().toLowerCase() : "";
            let visible = 0;

            cards.forEach((card) => {
                const cat = card.dataset.category || "";
                const hay = (card.dataset.search || "").toLowerCase();
                const matchesCat = activeCategory === "all" || cat === activeCategory;
                const matchesTerm = !term || term.split(/\s+/).every((part) => hay.includes(part));
                const show = matchesCat && matchesTerm;
                card.hidden = !show;
                if (show) visible += 1;
            });

            pills.forEach((pill) => {
                const isActive = pill.dataset.filterCategory === activeCategory;
                pill.classList.toggle("active", isActive);
                pill.setAttribute("aria-pressed", String(isActive));
            });

            if (countLabel) {
                countLabel.textContent = `Showing ${visible} of ${cards.length} projects`;
            }
            if (emptyState) {
                emptyState.hidden = visible !== 0;
            }
        }

        pills.forEach((pill) => {
            pill.addEventListener("click", () => {
                activeCategory = pill.dataset.filterCategory || "all";
                applyFilters();
                try {
                    const url = new URL(window.location.href);
                    if (activeCategory === "all") {
                        url.searchParams.delete("category");
                    } else {
                        url.searchParams.set("category", activeCategory);
                    }
                    window.history.replaceState({}, "", url);
                } catch {
                    // ignore file:// URL edge cases
                }
            });
        });

        if (keywordInput) {
            keywordInput.addEventListener("input", applyFilters);
        }

        applyFilters();
    }

    // ------------------------------------------------------------------
    // 3. Copy Email Button
    // ------------------------------------------------------------------
    document.querySelectorAll("[data-copy-text]").forEach((btn) => {
        btn.addEventListener("click", async () => {
            const value = btn.dataset.copyText || "";
            const label = btn.querySelector("[data-copy-label]");
            const original = label ? label.textContent : btn.textContent;
            try {
                await navigator.clipboard.writeText(value);
                if (label) label.textContent = "Copied!";
                setTimeout(() => {
                    if (label) label.textContent = original;
                }, 2000);
            } catch {
                if (label) label.textContent = value;
            }
        });
    });

    // ------------------------------------------------------------------
    // 4. Dual-Mode Contact Form (Static mailto/Formspree fallback)
    // ------------------------------------------------------------------
    const contactForm = document.getElementById("nfsContactForm");
    if (contactForm && contactForm.dataset.staticMode === "true") {
        const statusEl = document.getElementById("contactStatus");
        const endpoint = (contactForm.dataset.formspree || "").trim();

        contactForm.addEventListener("submit", async (event) => {
            event.preventDefault();
            const formData = new FormData(contactForm);
            const name = String(formData.get("name") || "").trim();
            const email = String(formData.get("email") || "").trim();
            const phone = String(formData.get("phone") || "").trim();
            const message = String(formData.get("message") || "").trim();

            if (!name || !email || !message) {
                if (statusEl) {
                    statusEl.className = "alert alert-nfs alert-danger mt-3 mb-0";
                    statusEl.textContent = "Please fill in your name, email address, and message.";
                    statusEl.hidden = false;
                }
                return;
            }

            if (endpoint) {
                try {
                    const response = await fetch(endpoint, {
                        method: "POST",
                        headers: { Accept: "application/json" },
                        body: formData,
                    });
                    if (!response.ok) throw new Error("Request failed");
                    contactForm.reset();
                    if (statusEl) {
                        statusEl.className = "alert alert-nfs mt-3 mb-0";
                        statusEl.textContent = "Message sent. Thanks for reaching out.";
                        statusEl.hidden = false;
                    }
                    return;
                } catch {
                    if (statusEl) {
                        statusEl.className = "alert alert-nfs alert-danger mt-3 mb-0";
                        statusEl.textContent = "Could not send directly right now. Opening your email client as a fallback...";
                        statusEl.hidden = false;
                    }
                }
            }

            const recipient = contactForm.dataset.recipient || "novfensec@protonmail.com";
            const subject = encodeURIComponent(`Novfensec Contact from ${name}`);
            const bodyLines = [
                `Name: ${name}`,
                `Email: ${email}`,
                ...(phone ? [`Phone: ${phone}`] : []),
                "",
                message,
            ];
            const body = encodeURIComponent(bodyLines.join("\n"));
            window.location.href = `mailto:${recipient}?subject=${subject}&body=${body}`;

            if (statusEl) {
                statusEl.className = "alert alert-nfs mt-3 mb-0";
                statusEl.innerHTML = `Opening your email client addressed to <strong>${escapeHtml(recipient)}</strong>. If nothing opens, copy the email address on the right.`;
                statusEl.hidden = false;
            }
        });
    }

    // ------------------------------------------------------------------
    // 5. Auth Password Visibility Toggle
    // ------------------------------------------------------------------
    document.querySelectorAll("[data-toggle-password]").forEach((btn) => {
        btn.addEventListener("click", () => {
            const targetId = btn.dataset.togglePassword;
            const input = targetId ? document.getElementById(targetId) : null;
            if (!input) return;
            const show = input.type === "password";
            input.type = show ? "text" : "password";
            btn.textContent = show ? "Hide" : "Show";
            btn.setAttribute("aria-label", show ? "Hide password" : "Show password");
        });
    });

    // ------------------------------------------------------------------
    // 6. Smooth Back to Top
    // ------------------------------------------------------------------
    document.querySelectorAll("[data-back-to-top]").forEach((btn) => {
        btn.addEventListener("click", (event) => {
            event.preventDefault();
            window.scrollTo({ top: 0, behavior: "smooth" });
        });
    });

    // ------------------------------------------------------------------
    // 7. Session-dismissible Support / Donate Banner (sessionStorage)
    // ------------------------------------------------------------------
    const SUPPORT_DISMISS_KEY = "nfs_support_dismissed";
    const supportBanner = document.getElementById("nfsSupportBanner");
    const bannerToggleBtn = document.querySelector("[data-toggle-support-banner]");

    function readBannerDismissed() {
        try {
            return window.sessionStorage.getItem(SUPPORT_DISMISS_KEY) === "1";
        } catch {
            return false;
        }
    }

    function writeBannerDismissed(dismissed) {
        try {
            if (dismissed) {
                window.sessionStorage.setItem(SUPPORT_DISMISS_KEY, "1");
            } else {
                window.sessionStorage.removeItem(SUPPORT_DISMISS_KEY);
            }
        } catch {
            // ignore storage errors in restricted browsing modes
        }
    }

    function syncSupportBanner() {
        const dismissed = readBannerDismissed();
        if (supportBanner) {
            supportBanner.hidden = dismissed;
            document.body.classList.toggle("has-support-banner", !dismissed);
        }
        if (bannerToggleBtn) {
            bannerToggleBtn.textContent = dismissed
                ? "Show banner for this session"
                : "Hide banner for this session";
        }
    }

    document.querySelectorAll("[data-dismiss-support]").forEach((btn) => {
        btn.addEventListener("click", () => {
            writeBannerDismissed(true);
            syncSupportBanner();
        });
    });

    if (bannerToggleBtn) {
        bannerToggleBtn.addEventListener("click", () => {
            writeBannerDismissed(!readBannerDismissed());
            syncSupportBanner();
        });
    }

    syncSupportBanner();

    // ------------------------------------------------------------------
    // 8. Dark / Light Theme Toggle (localStorage, dark default)
    // ------------------------------------------------------------------
    const THEME_KEY = "nfs_theme";
    const themeToggle = document.getElementById("nfsThemeToggle");
    const themeColorMeta = document.getElementById("nfsThemeColor");

    function getCurrentTheme() {
        return document.documentElement.getAttribute("data-bs-theme") === "light"
            ? "light"
            : "dark";
    }

    function applyTheme(theme, persist) {
        const next = theme === "light" ? "light" : "dark";
        document.documentElement.setAttribute("data-bs-theme", next);
        if (themeColorMeta) {
            themeColorMeta.setAttribute("content", next === "light" ? "#f4f7fa" : "#15202b");
        }
        if (themeToggle) {
            const isLight = next === "light";
            themeToggle.setAttribute("aria-pressed", String(isLight));
            themeToggle.setAttribute(
                "aria-label",
                isLight ? "Switch to dark mode" : "Switch to light mode"
            );
            themeToggle.setAttribute(
                "title",
                isLight ? "Switch to dark mode" : "Switch to light mode"
            );
        }
        if (persist) {
            try {
                window.localStorage.setItem(THEME_KEY, next);
            } catch {
                // ignore storage errors in restricted browsing modes
            }
        }
    }

    if (themeToggle) {
        themeToggle.addEventListener("click", () => {
            applyTheme(getCurrentTheme() === "light" ? "dark" : "light", true);
        });
    }

    // ------------------------------------------------------------------
    // 9. Printable CV button
    // ------------------------------------------------------------------
    document.querySelectorAll("[data-print-cv]").forEach((btn) => {
        btn.addEventListener("click", () => {
            window.print();
        });
    });

    applyTheme(getCurrentTheme(), false);
})();
