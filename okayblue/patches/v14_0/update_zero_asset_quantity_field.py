import mrinimitable


def execute():
	asset = mrinimitable.qb.DocType("Asset")
	mrinimitable.qb.update(asset).set(asset.asset_quantity, 1).where(asset.asset_quantity == 0).run()
