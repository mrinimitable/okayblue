import mrinimitable


def execute():
	mrinimitable.reload_doc("maintenance", "doctype", "Maintenance Schedule Detail")
	mrinimitable.db.sql(
		"""
		UPDATE `tabMaintenance Schedule Detail`
		SET completion_status = 'Pending'
		WHERE docstatus < 2
	"""
	)
