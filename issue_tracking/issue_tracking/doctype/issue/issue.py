import frappe
from frappe.model.document import Document

class Issue(Document):
# 	def validate(self):

# 		self.create_issue()
# 		self.last_document()
		
# 		frappe.delete_doc("Issue", "ISS-2026-00001")
# 		doc1 = frappe.get_doc("Issue", "ISS-2026-00002")
# 		print(doc1.description)

# 		doc2 = frappe.get_doc("Issue", "ISS-2026-00005")
# 		doc2.db_set("status", "Closed")

# 		old_doc = doc2.get_doc_before_save()
# 		if old_doc.status != doc2.status:
# 			print(f"Status changed to {doc2.status} from {old_doc.status}")

# # HOW TO CREATE A NEW ISSUE
# 	def create_issue(self):
# 		if self.issue_title != "Test Issue":
# 			issue = frappe.get_doc({
# 				"doctype": "Issue",
# 				"issue_title": "Test Issue",
# 				"description": "This is a test issue created from code.",
# 				"status": "Open",
# 				"reported_by": "Administrator"
# 			})
# 			issue.insert()

# 	def last_document(self):
# 		last_issue = frappe.get_last_doc("Issue")
# 		print(last_issue.name)
	@frappe.whitelist()
	def on_update(self):
		frappe.publish_realtime("issue_updated", {"issue_name": self.name})
		frappe.msgprint(f"Issue {self.name} has been updated.")
