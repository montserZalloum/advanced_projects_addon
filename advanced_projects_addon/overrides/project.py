# Copyright (c) 2025, Aurevia and contributors
# For license information, please see license.txt

"""
Project doctype controller extensions
Extends native ERPNext Project with advanced PM features
"""

import frappe


def validate(doc, method=None):
	"""
	Validation hook for Project doctype
	Called before save
	"""
	if doc.get("enable_advanced_pm"):
		# Validate methodology is selected
		if not doc.get("project_methodology"):
			frappe.throw("Please select a Project Methodology when Advanced PM is enabled")
		
		# Validate enabled methodologies (if wizard completed)
		try:
			settings = frappe.get_single("AP Settings")
			if settings.get("wizard_completed") and settings.get("enabled_methodologies"):
				enabled = [m.strip() for m in settings.enabled_methodologies.split(",")]
				if doc.project_methodology not in enabled:
					frappe.throw(f"Methodology '{doc.project_methodology}' is not enabled in AP Settings")
		except Exception as e:
			# If settings don't exist or have issues, just log and continue
			frappe.log_error(f"AP Settings validation skipped: {str(e)}", "Advanced Projects Validation")


def on_update(doc, method=None):
	"""
	On update hook for Project doctype
	Called after save
	"""
	# You can add post-save logic here
	# For example: auto-create default phases for Waterfall projects
	pass
