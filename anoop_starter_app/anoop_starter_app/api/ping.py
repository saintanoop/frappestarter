import frappe


@frappe.whitelist(allow_guest=True)
def ping():
    return {
        "ok": True,
        "app": "anoop_starter_app",
    }
