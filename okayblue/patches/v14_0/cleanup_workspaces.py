import mrinimitable


def execute():
	for ws in ["Retail", "Utilities"]:
		mrinimitable.delete_doc_if_exists("Workspace", ws)

	for ws in ["Integrations", "Settings"]:
		mrinimitable.db.set_value("Workspace", ws, "public", 0)
