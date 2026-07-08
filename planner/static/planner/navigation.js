const CONTENT_ID = "page-content";

function updateActiveLinks() {

    document.querySelectorAll(".nav-link").forEach(link => {

        const href = new URL(link.href).pathname;

        if (href === location.pathname) {
            link.classList.add("active");
        } else {
            link.classList.remove("active");
        }

    });

}


async function loadPage(url, push = true) {
    try {
        const response = await fetch(url, {
            headers: {
                "X-Requested-With": "XMLHttpRequest"
            }
        });

        if (!response.ok) {
            window.location.href = url;
            return;
        }

        const html = await response.text();

        const parser = new DOMParser();
        const doc = parser.parseFromString(html, "text/html");

        const newContent = doc.querySelector(`#${CONTENT_ID}`);
        const currentContent = document.querySelector(`#${CONTENT_ID}`);

        if (!newContent || !currentContent) {
            window.location.href = url;
            return;
        }

        currentContent.innerHTML = newContent.innerHTML;

        document.title = doc.title;

        if (push) {
            history.pushState({}, "", url);
        }

        updateActiveLinks();

        document.dispatchEvent(new CustomEvent("page:loaded"));

        window.scrollTo({
            top: 0,
            behavior: "instant"
        });

    } catch (error) {
        console.error(error);
        window.location.href = url;
    }
}

document.addEventListener("click", (event) => {

    const link = event.target.closest("a");

    if (!link) return;

    const href = link.getAttribute("href");

    if (!href) return;

    if (
        href.startsWith("#") ||
        href.startsWith("http") ||
        href.startsWith("mailto:") ||
        href.startsWith("javascript:")
    ) {
        return;
    }

    if (
        link.target === "_blank" ||
        link.hasAttribute("download")
    ) {
        return;
    }

    if (
        event.ctrlKey ||
        event.metaKey ||
        event.shiftKey ||
        event.button !== 0
    ) {
        return;
    }

    event.preventDefault();

    loadPage(href);

});

window.addEventListener("popstate", () => {
    loadPage(location.pathname + location.search, false);
    updateActiveLinks();
});