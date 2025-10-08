import mrinimitable


def execute():
	mrinimitable.reload_doc("manufacturing", "doctype", "workstation")

	mrinimitable.db.sql(
		""" UPDATE `tabWorkstation`
        SET production_capacity = 1 """
	)
