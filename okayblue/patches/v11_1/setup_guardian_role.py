import mrinimitable


def execute():
	if "Education" in mrinimitable.get_active_domains() and not mrinimitable.db.exists("Role", "Guardian"):
		doc = mrinimitable.new_doc("Role")
		doc.update({"role_name": "Guardian", "desk_access": 0})

		doc.insert(ignore_permissions=True)
