import frappe
def scheduled_task():
    frappe.db.delete("Error Log")
    frappe.db.commit()
    
def send_gmail():
    from frappe.core.doctype.communication.email import sendmail
    frappe.sendmail(
        recipients=["agautham2024@gmail.com"],
        subject="Test Email",
        message="This is a test email sent from Frappe.",
    )