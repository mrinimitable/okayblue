import mrinimitable


def execute():
	AssetValueAdjustment = mrinimitable.qb.DocType("Asset Value Adjustment")

	mrinimitable.qb.update(AssetValueAdjustment).set(
		AssetValueAdjustment.difference_amount,
		AssetValueAdjustment.new_asset_value - AssetValueAdjustment.current_asset_value,
	).where(AssetValueAdjustment.docstatus != 2).run()
