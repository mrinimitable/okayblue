import mrinimitable


def execute():
	if mrinimitable.db.get_value("Journal Entry Account", {"reference_due_date": ""}):
		mrinimitable.db.sql(
			"""
			UPDATE `tabJournal Entry Account`
			SET reference_due_date = NULL
			WHERE reference_due_date = ''
		"""
		)
