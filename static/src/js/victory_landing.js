/** @odoo-module **/

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("ks_whatsapp_form");
    if (!form) {
        return;
    }

    form.addEventListener("submit", (ev) => {
        ev.preventDefault();
        const waNumber = form.dataset.waNumber || "8801700000000";
        const bp = (document.getElementById("ks_officer_bp")?.value || "").trim();
        const rank = (document.getElementById("ks_officer_rank")?.value || "").trim();
        const name = (document.getElementById("ks_officer_name")?.value || "").trim();
        const unit = (document.getElementById("ks_officer_unit")?.value || "").trim();
        const notes = (document.getElementById("ks_custom_notes")?.value || "").trim();

        const selectedItems = Array.from(
            document.querySelectorAll(".ks-item-checkbox:checked")
        ).map((cb) => `- ${cb.value}`);

        const lines = [
            "Assalamu Alaikum Khan Store,",
            "I want to update my ceremonial uniform items for Victory Day:",
        ];

        if (name) {
            lines.push(`Name: ${name}`);
        }
        if (rank) {
            lines.push(`Rank: ${rank}`);
        }
        if (bp) {
            lines.push(`BP: ${bp}`);
        }
        if (unit) {
            lines.push(`Unit/District: ${unit}`);
        }
        if (selectedItems.length > 0) {
            lines.push("Selected Items:");
            lines.push(...selectedItems);
        }
        if (notes) {
            lines.push(`Details/Notes: ${notes}`);
        }

        const encodedText = encodeURIComponent(lines.join("\n"));
        window.open(`https://wa.me/${waNumber}?text=${encodedText}`, "_blank", "noopener");
    });
});
