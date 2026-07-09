app_name = "anoop_starter_app"
app_title = "Anoop Starter App"
app_publisher = "Anoop"
app_description = "Minimal Frappe custom app shell"
app_email = "saintanoop@gmail.com"
app_license = "MIT"
app_version = "0.0.1"

# Optional install hooks
before_install = "anoop_starter_app.setup.install.before_install"
after_install = "anoop_starter_app.setup.install.after_install"

# Add fixtures later, for example:
# fixtures = ["Custom Field", "Property Setter", "Client Script", "Server Script"]

# Add scheduler events later, for example:
# scheduler_events = {
#     "daily": [
#         "anoop_starter_app.tasks.daily"
#     ]
# }

# Add document event hooks later, for example:
# doc_events = {
#     "Sales Invoice": {
#         "validate": "anoop_starter_app.events.sales_invoice.validate"
#     }
# }
