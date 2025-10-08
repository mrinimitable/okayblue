import mrinimitable


def execute():
	if mrinimitable.db.count("Asset"):
		mrinimitable.reload_doc("assets", "doctype", "Asset")
		asset = mrinimitable.qb.DocType("Asset")
		mrinimitable.qb.update(asset).set(asset.asset_quantity, 1).run()
