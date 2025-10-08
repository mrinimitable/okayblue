import mrinimitable


def execute():
	mrinimitable.reload_doc("stock", "doctype", "batch")

	for batch in mrinimitable.get_all("Batch", fields=["name", "batch_id"]):
		batch_qty = (
			mrinimitable.db.get_value(
				"Stock Ledger Entry",
				{"docstatus": 1, "batch_no": batch.batch_id, "is_cancelled": 0},
				[{"SUM": "actual_qty"}],
			)
			or 0.0
		)
		mrinimitable.db.set_value("Batch", batch.name, "batch_qty", batch_qty, update_modified=False)
