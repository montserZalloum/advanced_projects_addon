# Copyright (c) 2025, Aurevia and contributors
# For license information, please see license.txt

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields


def after_install():
	"""
	Post-installation setup for Advanced Projects Addon
	Adds custom fields to native Project and Task doctypes
	Creates default settings
	"""
	print("Setting up Advanced Projects Addon...")
	
	# Create custom fields
	create_project_custom_fields()
	create_task_custom_fields()
	
	# Create default AP Settings
	create_default_settings()
	
	# Create custom roles if needed
	create_custom_roles()
	
	print("✓ Advanced Projects Addon setup completed!")


def create_project_custom_fields():
	"""Add custom fields to native Project doctype"""
	
	custom_fields = {
		"Project": [
			# Enable Advanced PM toggle
			{
				"fieldname": "enable_advanced_pm_section",
				"label": "Advanced Project Management",
				"fieldtype": "Section Break",
				"insert_after": "project_name",
				"collapsible": 0
			},
			{
				"fieldname": "enable_advanced_pm",
				"label": "Enable Advanced Project Management",
				"fieldtype": "Check",
				"insert_after": "enable_advanced_pm_section",
				"default": "0",
				"description": "Enable advanced methodologies and features"
			},
			{
				"fieldname": "project_methodology",
				"label": "Methodology",
				"fieldtype": "Select",
				"options": "Agile\nWaterfall\nLean\nHybrid",
				"insert_after": "enable_advanced_pm",
				"depends_on": "eval:doc.enable_advanced_pm==1",
				"mandatory_depends_on": "eval:doc.enable_advanced_pm==1"
			},
			{
				"fieldname": "project_phase_pmi",
				"label": "PMI Project Phase",
				"fieldtype": "Select",
				"options": "Initiating\nPlanning\nExecuting\nMonitoring & Controlling\nClosing",
				"insert_after": "project_methodology",
				"depends_on": "eval:doc.enable_advanced_pm==1"
			},
			{
				"fieldname": "column_break_methodology",
				"fieldtype": "Column Break",
				"insert_after": "project_phase_pmi"
			},
			
			# Sponsor field
			{
				"fieldname": "sponsor",
				"label": "Project Sponsor",
				"fieldtype": "Link",
				"options": "User",
				"insert_after": "column_break_methodology",
				"depends_on": "eval:doc.enable_advanced_pm==1"
			},
			{
				"fieldname": "planned_budget",
				"label": "Planned Budget",
				"fieldtype": "Currency",
				"insert_after": "sponsor",
				"depends_on": "eval:doc.enable_advanced_pm==1"
			},
			
			# Constraints section
			{
				"fieldname": "constraints_section",
				"label": "Constraints & Assumptions",
				"fieldtype": "Section Break",
				"insert_after": "planned_budget",
				"depends_on": "eval:doc.enable_advanced_pm==1",
				"collapsible": 1
			},
			{
				"fieldname": "constraints",
				"label": "Constraints",
				"fieldtype": "Table",
				"options": "AP Project Constraint",
				"insert_after": "constraints_section"
			},
			{
				"fieldname": "column_break_constraints",
				"fieldtype": "Column Break",
				"insert_after": "constraints"
			},
			{
				"fieldname": "assumptions",
				"label": "Assumptions",
				"fieldtype": "Table",
				"options": "AP Project Assumption",
				"insert_after": "column_break_constraints"
			},
			
			# Success Criteria section
			{
				"fieldname": "success_criteria_section",
				"label": "Success Criteria",
				"fieldtype": "Section Break",
				"insert_after": "assumptions",
				"depends_on": "eval:doc.enable_advanced_pm==1",
				"collapsible": 1
			},
			{
				"fieldname": "success_criteria",
				"label": "Success Criteria",
				"fieldtype": "Table",
				"options": "AP Success Criteria",
				"insert_after": "success_criteria_section"
			},
		]
	}
	
	create_custom_fields(custom_fields, update=True)
	print("✓ Created custom fields for Project")


def create_task_custom_fields():
	"""Add custom fields to native Task doctype"""
	
	custom_fields = {
		"Task": [
			# Agile fields
			{
				"fieldname": "agile_section",
				"label": "Agile Fields",
				"fieldtype": "Section Break",
				"insert_after": "priority",
				"collapsible": 1
			},
			{
				"fieldname": "story_points",
				"label": "Story Points",
				"fieldtype": "Int",
				"insert_after": "agile_section",
				"description": "For Agile projects"
			},
			{
				"fieldname": "sprint",
				"label": "Sprint",
				"fieldtype": "Link",
				"options": "AP Sprint",
				"insert_after": "story_points"
			},
			{
				"fieldname": "column_break_agile",
				"fieldtype": "Column Break",
				"insert_after": "sprint"
			},
			
			# Waterfall fields
			{
				"fieldname": "wbs_code",
				"label": "WBS Code",
				"fieldtype": "Data",
				"insert_after": "column_break_agile",
				"description": "Work Breakdown Structure code"
			},
			{
				"fieldname": "phase",
				"label": "Phase",
				"fieldtype": "Link",
				"options": "AP Phase",
				"insert_after": "wbs_code"
			},
		]
	}
	
	create_custom_fields(custom_fields, update=True)
	print("✓ Created custom fields for Task")


def create_default_settings():
	"""Create default AP Settings document"""
	
	if not frappe.db.exists("AP Settings", "AP Settings"):
		settings = frappe.new_doc("AP Settings")
		settings.wizard_completed = 0
		settings.enabled_methodologies = ""
		settings.enable_advanced_dashboards = 1
		settings.enable_risk_management = 1
		settings.enable_change_management = 1
		settings.enable_methodology_templates = 1
		settings.insert(ignore_permissions=True)
		frappe.db.commit()
		print("✓ Created default AP Settings")
	else:
		print("✓ AP Settings already exists")


def create_custom_roles():
	"""Create custom roles for advanced project management"""
	
	roles = [
		{
			"role_name": "AP Project Manager",
			"desk_access": 1,
			"is_custom": 1
		},
		{
			"role_name": "AP Team Member",
			"desk_access": 1,
			"is_custom": 1
		},
		{
			"role_name": "AP Stakeholder",
			"desk_access": 1,
			"is_custom": 1
		},
	]
	
	for role_data in roles:
		if not frappe.db.exists("Role", role_data["role_name"]):
			role = frappe.new_doc("Role")
			role.role_name = role_data["role_name"]
			role.desk_access = role_data["desk_access"]
			role.is_custom = role_data["is_custom"]
			role.insert(ignore_permissions=True)
			print(f"✓ Created role: {role_data['role_name']}")
		else:
			print(f"✓ Role already exists: {role_data['role_name']}")
	
	frappe.db.commit()
