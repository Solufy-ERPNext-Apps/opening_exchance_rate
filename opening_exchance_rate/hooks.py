app_name = "opening_exchance_rate"
app_title = "Opening Exchance Rate"
app_publisher = "Savan"
app_description = "Chagne Exchange rate directly from opening balance tool"
app_email = "savan.p.solufy@gmail.com"
app_license = "mit"

# Apps
# ------------------
after_migrate = "opening_exchance_rate.migrate.after_migrate"

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "opening_exchance_rate",
# 		"logo": "/assets/opening_exchance_rate/logo.png",
# 		"title": "Opening Exchance Rate",
# 		"route": "/opening_exchance_rate",
# 		"has_permission": "opening_exchance_rate.api.permission.has_app_permission"
# 	}
# ]
override_doctype_class = {
    "Opening Invoice Creation Tool": "opening_exchance_rate.OpeningInvoiceCreationTool.CustomOpeningInvoiceCreationTool"
}
# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/opening_exchance_rate/css/opening_exchance_rate.css"
# app_include_js = "/assets/opening_exchance_rate/js/opening_exchance_rate.js"

# include js, css files in header of web template
# web_include_css = "/assets/opening_exchance_rate/css/opening_exchance_rate.css"
# web_include_js = "/assets/opening_exchance_rate/js/opening_exchance_rate.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "opening_exchance_rate/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "opening_exchance_rate/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "opening_exchance_rate.utils.jinja_methods",
# 	"filters": "opening_exchance_rate.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "opening_exchance_rate.install.before_install"
# after_install = "opening_exchance_rate.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "opening_exchance_rate.uninstall.before_uninstall"
# after_uninstall = "opening_exchance_rate.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "opening_exchance_rate.utils.before_app_install"
# after_app_install = "opening_exchance_rate.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "opening_exchance_rate.utils.before_app_uninstall"
# after_app_uninstall = "opening_exchance_rate.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "opening_exchance_rate.notifications.get_notification_config"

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

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"opening_exchance_rate.tasks.all"
# 	],
# 	"daily": [
# 		"opening_exchance_rate.tasks.daily"
# 	],
# 	"hourly": [
# 		"opening_exchance_rate.tasks.hourly"
# 	],
# 	"weekly": [
# 		"opening_exchance_rate.tasks.weekly"
# 	],
# 	"monthly": [
# 		"opening_exchance_rate.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "opening_exchance_rate.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "opening_exchance_rate.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "opening_exchance_rate.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "opening_exchance_rate.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["opening_exchance_rate.utils.before_request"]
# after_request = ["opening_exchance_rate.utils.after_request"]

# Job Events
# ----------
# before_job = ["opening_exchance_rate.utils.before_job"]
# after_job = ["opening_exchance_rate.utils.after_job"]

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
# 	"opening_exchance_rate.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

