import mrinimitable


def execute():
	mrinimitable.reload_doc("projects", "doctype", "project")

	mrinimitable.db.sql(
		"""UPDATE `tabProject`
		SET
			naming_series = 'PROJ-.####'
		WHERE
			naming_series is NULL"""
	)
