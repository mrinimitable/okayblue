import mrinimitable


def execute():
	if mrinimitable.db.has_table("Tax Withholding Category") and mrinimitable.db.has_column(
		"Tax Withholding Category", "round_off_tax_amount"
	):
		mrinimitable.db.sql(
			"""
			UPDATE `tabTax Withholding Category` set round_off_tax_amount = 0
			WHERE round_off_tax_amount IS NULL
		"""
		)
