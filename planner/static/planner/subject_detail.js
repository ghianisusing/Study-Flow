function getCookie(name) {
    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {
            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }

    return cookieValue;
}

function initSubjectDetail() {

    console.log("initSubjectDetail called");

    document.querySelectorAll(".toggle-btn").forEach(button => {

        if (button.dataset.initialized) return;
        button.dataset.initialized = "true";

        button.addEventListener("click", () => {

            console.log("clicked");

            const id = button.dataset.id;

            fetch(`/assignments/${id}/toggle/`, {
                method: "POST",
                headers: {
                    "X-CSRFToken": getCookie("csrftoken")
                }
            })
                .then(response => response.json())
                .then(data => {

                    const title = document.querySelector(`#title-${id}`);
                    const badge = document.querySelector(`#badge-${id}`);
                    const card = document.querySelector(`#assignment-${id}`);

                    const isOverdue =
                        card?.dataset.overdue === "true";

                    if (data.completed) {

                        title.classList.add(
                            "text-decoration-line-through",
                            "text-muted"
                        );

                        card.classList.add("is-complete");
                        card.classList.remove("is-overdue");

                        badge.className = "status-badge complete";
                        badge.textContent = "Completed";

                        button.textContent = "Mark incomplete";

                    } else {

                        title.classList.remove(
                            "text-decoration-line-through",
                            "text-muted"
                        );

                        card.classList.remove("is-complete");

                        if (isOverdue) {

                            card.classList.add("is-overdue");
                            badge.className = "status-badge overdue";
                            badge.textContent = "Overdue";

                        } else {

                            badge.className = "status-badge pending";
                            badge.textContent = "Pending";

                        }

                        button.textContent = "Mark complete";
                    }

                });

        });

    });

}

window.initSubjectDetail = initSubjectDetail;

document.addEventListener("DOMContentLoaded", initSubjectDetail);
document.addEventListener("page:loaded", initSubjectDetail);