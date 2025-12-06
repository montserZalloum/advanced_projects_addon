# Copyright (c) 2025, Aurevia and contributors
# For license information, please see license.txt

"""
Task doctype controller extensions
Extends native ERPNext Task with methodology-specific features
"""

import frappe


def validate(doc, method=None):
	"""
	Validation hook for Task doctype
	Called before save
	"""
	# Validate sprint/phase assignments match project methodology
	if doc.project:
		project = frappe.get_doc("Project", doc.project)
		
		if project.get("enable_advanced_pm") and project.get("project_methodology"):
			methodology = project.project_methodology
			
			# Agile validation
			if methodology == "Agile" and doc.sprint:
				sprint = frappe.get_doc("AP Sprint", doc.sprint)
				if sprint.project != doc.project:
					frappe.throw(f"Sprint {doc.sprint} does not belong to project {doc.project}")
			
			# Waterfall validation
			if methodology == "Waterfall" and doc.phase:
				phase = frappe.get_doc("AP Phase", doc.phase)
				if phase.project != doc.project:
					frappe.throw(f"Phase {doc.phase} does not belong to project {doc.project}")
