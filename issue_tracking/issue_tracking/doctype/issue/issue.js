// Copyright (c) 2026, Gautham and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Issue", {
// 	refresh(frm) {

// 	},
// });
frappe.realtime.on("issue_updated", (data) => {
    console.log(data);
});