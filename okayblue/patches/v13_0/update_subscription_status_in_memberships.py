import mrinimitable


def execute():
	if mrinimitable.db.exists("DocType", "Member"):
		mrinimitable.reload_doc("Non Profit", "doctype", "Member")

		if mrinimitable.db.has_column("Member", "subscription_activated"):
			mrinimitable.db.sql(
				'UPDATE `tabMember` SET subscription_status = "Active" WHERE subscription_activated = 1'
			)
			mrinimitable.db.sql_ddl("ALTER table `tabMember` DROP COLUMN subscription_activated")
