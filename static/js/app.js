document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".alert").forEach((alertElement) => {
        setTimeout(() => {
            const alert = bootstrap.Alert.getOrCreateInstance(alertElement);
            alert.close();
        }, 4500);
    });
});
