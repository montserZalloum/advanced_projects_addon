app_name = "advanced_projects_addon"
app_title = "Project Module Addon"
app_publisher = "Aurevia®"
app_description = "Advanced Methodologies & Features by Aurevia®"
app_email = "info@ygroup.jp"
app_license = "agpl-3.0"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "advanced_projects_addon",
# 		"logo": "/assets/advanced_projects_addon/logo.png",
# 		"title": "Project Module Addon",
# 		"route": "/advanced_projects_addon",
# 		"has_permission": "advanced_projects_addon.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
app_include_css = "/assets/advanced_projects_addon/css/advanced_projects.css"
app_include_js = "/assets/advanced_projects_addon/js/advanced_projects.js"

# include js, css files in header of web template
# web_include_css = "/assets/advanced_projects_addon/css/advanced_projects_addon.css"
# web_include_js = "/assets/advanced_projects_addon/js/advanced_projects_addon.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "advanced_projects_addon/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
	"Project": "public/js/project_override.js",
	"Task": "public/js/task_override.js"
}
doctype_list_js = {
	"Project": "public/js/project_list.js"
}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "advanced_projects_addon/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "advanced_projects_addon.utils.jinja_methods",
# 	"filters": "advanced_projects_addon.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "advanced_projects_addon.install.before_install"
after_install = "advanced_projects_addon.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "advanced_projects_addon.uninstall.before_uninstall"
# after_uninstall = "advanced_projects_addon.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "advanced_projects_addon.utils.before_app_install"
# after_app_install = "advanced_projects_addon.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "advanced_projects_addon.utils.before_app_uninstall"
# after_app_uninstall = "advanced_projects_addon.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "advanced_projects_addon.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Project": {
		"validate": "advanced_projects_addon.overrides.project.validate",
		"on_update": "advanced_projects_addon.overrides.project.on_update",
	},
	"Task": {
		"validate": "advanced_projects_addon.overrides.task.validate",
	}
}

# Fixtures - Custom Fields
# -------------------------
# Export custom fields as fixtures for easy installation

fixtures = [
	{
		"dt": "Custom Field",
		"filters": [
			[
				"name",
				"in",
				[
					# Project custom fields
					"Project-enable_advanced_pm",
					"Project-project_methodology",
					"Project-project_phase_pmi",
					"Project-sponsor",
					"Project-planned_budget",
					"Project-constraints",
					"Project-assumptions",
					"Project-success_criteria",
					# Task custom fields
					"Task-story_points",
					"Task-wbs_code",
					"Task-sprint",
					"Task-phase",
				]
			]
		]
	}
]

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"advanced_projects_addon.tasks.all"
# 	],
# 	"daily": [
# 		"advanced_projects_addon.tasks.daily"
# 	],
# 	"hourly": [
# 		"advanced_projects_addon.tasks.hourly"
# 	],
# 	"weekly": [
# 		"advanced_projects_addon.tasks.weekly"
# 	],
# 	"monthly": [
# 		"advanced_projects_addon.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "advanced_projects_addon.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "advanced_projects_addon.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "advanced_projects_addon.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["advanced_projects_addon.utils.before_request"]
# after_request = ["advanced_projects_addon.utils.after_request"]

# Job Events
# ----------
# before_job = ["advanced_projects_addon.utils.before_job"]
# after_job = ["advanced_projects_addon.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"advanced_projects_addon.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

