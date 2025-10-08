import mrinimitable


def execute():
	Asset = mrinimitable.qb.DocType("Asset")
	query = (
		mrinimitable.qb.update(Asset)
		.set(Asset.status, "Work In Progress")
		.where((Asset.docstatus == 0) & (Asset.is_composite_asset == 1))
	)
	query.run()
