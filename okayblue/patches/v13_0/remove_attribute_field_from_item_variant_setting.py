import mrinimitable


def execute():
	"""Remove has_variants and attribute fields from item variant settings."""
	mrinimitable.reload_doc("stock", "doctype", "Item Variant Settings")

	mrinimitable.db.sql(
		"""delete from `tabVariant Field`
			where field_name in ('attributes', 'has_variants')"""
	)
