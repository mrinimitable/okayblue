import mrinimitable


# not able to use mrinimitable.qb because of this bug https://github.com/mrinimitable/mrinimitable/issues/20292
def execute():
	if mrinimitable.db.has_column("Asset Repair", "warehouse"):
		# nosemgrep
		mrinimitable.db.sql(
			"""UPDATE `tabAsset Repair Consumed Item` ar_item
			JOIN `tabAsset Repair` ar
			ON ar.name = ar_item.parent
			SET ar_item.warehouse = ar.warehouse
			WHERE ifnull(ar.warehouse, '') != ''"""
		)
