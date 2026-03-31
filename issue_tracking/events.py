import frappe
def issue_created(doc, method):
    frappe.msgprint("Issue Created")
def issue_updated(doc, method):
    frappe.msgprint("Issue Updated")