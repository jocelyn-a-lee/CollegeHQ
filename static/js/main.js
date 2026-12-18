const sidebar = document.querySelector(".sidebar");

function toggleSidebar() {
    console.log("Clicked!");
    sidebar.classList.toggle("open");
}
function setTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem("theme", theme);
    updateThemeButtons()
}
function updateThemeButtons() {
    const currentTheme = document.documentElement.dataset.theme;

    document.querySelectorAll(".theme-card").forEach(button => {
        const isActive = button.dataset.themeChoice === currentTheme;

        button.classList.toggle("active", isActive);
        button.setAttribute("aria-pressed", isActive);
    });
}
document.addEventListener("DOMContentLoaded", updateThemeButtons);