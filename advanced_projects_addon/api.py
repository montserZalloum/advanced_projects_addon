# Copyright (c) 2025, Aurevia and contributors
# For license information, please see license.txt

"""
API methods for Advanced Projects Addon
All methods are whitelisted for client-side access
"""

import frappe
from frappe import _


@frappe.whitelist()
def check_wizard_status():
	"""
	Check if methodology wizard has been completed
	Returns: dict with wizard_completed status
	"""
	try:
		settings = frappe.get_single("AP Settings")
		# Ensure we get fresh data from database
		settings.reload()
		wizard_completed = int(settings.wizard_completed or 0) == 1
		return {
			"wizard_completed": wizard_completed,
			"enabled_methodologies": settings.enabled_methodologies or ""
		}
	except Exception as e:
		frappe.log_error(f"Error checking wizard status: {str(e)}")
		return {"wizard_completed": False, "enabled_methodologies": ""}


@frappe.whitelist()
def complete_wizard(enabled_methodologies, default_methodology):
	"""
	Complete the methodology wizard and save settings
	Args:
		enabled_methodologies: Comma-separated string of methodologies
		default_methodology: Default methodology to use
	Returns: dict with success status
	"""
	try:
		settings = frappe.get_single("AP Settings")
		settings.wizard_completed = 1
		settings.enabled_methodologies = enabled_methodologies
		settings.default_methodology = default_methodology
		settings.save(ignore_permissions=True)
		frappe.db.commit()
		
		# Clear cache to ensure fresh data on next load
		frappe.clear_cache(doctype="AP Settings")
		
		# Log for debugging
		frappe.logger().info(f"Wizard completed: wizard_completed={settings.wizard_completed}, enabled={enabled_methodologies}, default={default_methodology}")
		
		return {"success": True, "message": _("Wizard completed successfully")}
	except Exception as e:
		frappe.log_error(f"Error completing wizard: {str(e)}")
		return {"success": False, "message": str(e)}
		return {"success": False, "message": str(e)}


@frappe.whitelist()
def get_default_methodology():
	"""
	Get the default methodology from settings
	Returns: dict with default_methodology
	"""
	try:
		settings = frappe.get_single("AP Settings")
		return {
			"default_methodology": settings.default_methodology or "Agile"
		}
	except Exception as e:
		frappe.log_error(f"Error getting default methodology: {str(e)}")
		return {"default_methodology": "Agile"}


@frappe.whitelist()
def get_project_dashboard(project):
	"""
	Get comprehensive dashboard data for a project
	Args:
		project: Project name
	Returns: dict with project data, counts, methodology data, and health info
	"""
	try:
		# Get project document
		project_doc = frappe.get_doc("Project", project)
		
		# Check if advanced PM is enabled
		if not project_doc.get("enable_advanced_pm"):
			return {
				"error": True,
				"message": _("Advanced Project Management is not enabled for this project")
			}
		
		# Get completion percentage
		completion_percentage = project_doc.get("percent_complete") or 0
		
		# Get task statistics
		total_tasks = frappe.db.count("Task", {"project": project})
		completed_tasks = frappe.db.count("Task", {
			"project": project,
			"status": "Completed"
		})
		
		# Get team count (count unique users assigned to tasks)
		team_members = frappe.db.sql("""
			SELECT COUNT(DISTINCT owner) 
			FROM `tabTask` 
			WHERE project = %s
		""", project)[0][0] if total_tasks > 0 else 0
		
		# Get risk counts
		try:
			risk_count = frappe.db.count("AP Risk Register", {"project": project})
			high_risk_count = frappe.db.count("AP Risk Register", {
				"project": project,
				"risk_score": [">=", 15],
				"status": ["!=", "Closed"]
			})
		except:
			risk_count = 0
			high_risk_count = 0
		
		# Get issue counts
		try:
			issue_count = frappe.db.count("AP Issue Log", {"project": project})
			open_issue_count = frappe.db.count("AP Issue Log", {
				"project": project,
				"status": ["in", ["Open", "In Progress"]]
			})
		except:
			issue_count = 0
			open_issue_count = 0
		
		# Get change request counts
		try:
			change_request_count = frappe.db.count("AP Change Request", {"project": project})
			pending_cr_count = frappe.db.count("AP Change Request", {
				"project": project,
				"status": ["in", ["Submitted", "Under Review"]]
			})
		except:
			change_request_count = 0
			pending_cr_count = 0
		
		# Get methodology-specific data
		methodology_data = {}
		try:
			if project_doc.project_methodology == "Agile":
				sprint_count = frappe.db.count("AP Sprint", {"project": project})
				active_sprints = frappe.db.count("AP Sprint", {
					"project": project,
					"status": "Active"
				})
				user_story_count = frappe.db.count("AP User Story", {"project": project})
				
				methodology_data = {
					"sprints": sprint_count,
					"active_sprints": active_sprints,
					"user_stories": user_story_count
				}
			
			elif project_doc.project_methodology == "Waterfall":
				phase_count = frappe.db.count("AP Phase", {"project": project})
				milestone_count = frappe.db.count("AP Milestone", {"project": project})
				
				methodology_data = {
					"phases": phase_count,
					"milestones": milestone_count
				}
			
			elif project_doc.project_methodology == "Lean":
				kanban_count = frappe.db.count("AP Kanban Card", {"project": project})
				waste_count = frappe.db.count("AP Waste Log", {"project": project})
				
				methodology_data = {
					"kanban_cards": kanban_count,
					"waste_logs": waste_count
				}
		except Exception as e:
			frappe.log_error(f"Error fetching methodology data: {str(e)}")
			methodology_data = {}
		
		# Calculate budget variance
		budget_variance = None
		budget_variance_percent = None
		if project_doc.get("planned_budget") and project_doc.get("estimated_costing"):
			budget_variance = project_doc.planned_budget - project_doc.estimated_costing
			budget_variance_percent = (budget_variance / project_doc.planned_budget) * 100
		
		# Get project health
		health = calculate_project_health(project, high_risk_count, open_issue_count)
		
		return {
			"project": {
				"name": project_doc.name,
				"project_name": project_doc.project_name,
				"status": project_doc.status,
				"methodology": project_doc.project_methodology,
				"start_date": project_doc.expected_start_date,
				"end_date": project_doc.expected_end_date,
				"budget": project_doc.get("planned_budget"),
				"actual_cost": project_doc.get("estimated_costing"),
				"budget_variance": budget_variance,
				"budget_variance_percent": budget_variance_percent,
				"project_manager": project_doc.get("project_manager") or "",
				"completion_percentage": completion_percentage
			},
			"counts": {
				"team_members": team_members,
				"total_tasks": total_tasks,
				"completed_tasks": completed_tasks,
				"total_risks": risk_count,
				"high_risks": high_risk_count,
				"total_issues": issue_count,
				"open_issues": open_issue_count,
				"total_change_requests": change_request_count,
				"pending_change_requests": pending_cr_count
			},
			"methodology_data": methodology_data,
			"health": health
		}
	
	except Exception as e:
		frappe.log_error(f"Error generating project dashboard: {str(e)}")
		return {
			"error": True,
			"message": str(e)
		}


def calculate_project_health(project, high_risks, open_issues):
	"""
	Calculate project health score
	Args:
		project: Project name
		high_risks: Count of high risks
		open_issues: Count of open issues
	Returns: dict with health score and status
	"""
	# Start with 100
	health_score = 100
	
	# Deduct for risks and issues
	health_score -= (high_risks * 10)
	health_score -= (open_issues * 2)
	
	# Ensure minimum 0
	health_score = max(0, health_score)
	
	# Determine status and color
	if health_score >= 80:
		status = "Healthy"
		color = "green"
	elif health_score >= 60:
		status = "At Risk"
		color = "orange"
	else:
		status = "Critical"
		color = "red"
	
	return {
		"health_score": health_score,
		"status": status,
		"color": color,
		"high_risks": high_risks,
		"open_issues": open_issues,
		"overdue_milestones": 0  # Can be calculated if needed
	}


@frappe.whitelist()
def get_methodology_stats():
	"""
	Get statistics about projects by methodology
	Returns: dict with counts by methodology
	"""
	try:
		stats = {
			"Agile": frappe.db.count("Project", {"enable_advanced_pm": 1, "project_methodology": "Agile"}),
			"Waterfall": frappe.db.count("Project", {"enable_advanced_pm": 1, "project_methodology": "Waterfall"}),
			"Lean": frappe.db.count("Project", {"enable_advanced_pm": 1, "project_methodology": "Lean"}),
			"Hybrid": frappe.db.count("Project", {"enable_advanced_pm": 1, "project_methodology": "Hybrid"}),
		}
		return stats
	except Exception as e:
		frappe.log_error(f"Error getting methodology stats: {str(e)}")
		return {}
