import mrinimitable


def execute():
	mrinimitable.db.sql(
		"""
		update tabCustomer
		set represents_company = NULL
		where represents_company = ''
	"""
	)
