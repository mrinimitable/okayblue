import mrinimitable


def execute():
	if mrinimitable.db.exists("DocType", "Membership"):
		if "webhook_payload" in mrinimitable.db.get_table_columns("Membership"):
			mrinimitable.db.sql("alter table `tabMembership` drop column webhook_payload")
