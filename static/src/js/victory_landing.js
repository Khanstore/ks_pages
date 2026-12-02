/** @odoo-module **/

(function () {
    "use strict";

    function buildWhatsappUrl(form) {
        var number = (form && form.dataset.waNumber) || "8801720569256";
        number = number.replace(/[^\d]/g, "");

        var value = function (id) {
            var field = document.getElementById(id);
            return field ? field.value.trim() : "";
        };

        var lines = [
            "Assalamu Alaikum Khan Store,",
            "I want to update my ceremonial uniform items for Victory Day."
        ];

        var name = value("ks_officer_name");
        var bp = value("ks_officer_bp");
        var rank = value("ks_officer_rank");
        var unit = value("ks_officer_unit");
        var notes = value("ks_custom_notes");

        if (name) lines.push("Name: " + name);
        if (rank) lines.push("Rank: " + rank);
        if (bp) lines.push("BP: " + bp);
        if (unit) lines.push("Unit/District: " + unit);

        var selected = document.querySelectorAll(".ks-item-checkbox:checked");
        if (selected.length) {
            lines.push("Selected Items:");
            selected.forEach(function (checkbox) {
                if (checkbox.value) lines.push("- " + checkbox.value);
            });
        }

        if (notes) lines.push("Details/Notes: " + notes);

        return "https://wa.me/" + number + "?text=" + encodeURIComponent(lines.join("\n"));
    }

    function bindWhatsappButton() {
        var button = document.getElementById("ks_send_whatsapp_btn");
        if (!button || button.dataset.waBound === "1") return;

        button.dataset.waBound = "1";
        button.addEventListener("click", function (event) {
            event.preventDefault();
            var form = document.getElementById("ks_whatsapp_form");
            var url = buildWhatsappUrl(form);

            // Open WhatsApp in a new tab while keeping the Khan Store page open.
            // This runs directly inside the click handler to avoid popup blockers.
            var whatsappTab = window.open(url, "_blank");
            if (whatsappTab) {
                whatsappTab.opener = null;
            }
        });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", bindWhatsappButton);
    } else {
        bindWhatsappButton();
    }
})();
