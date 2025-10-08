import mrinimitable
from mrinimitable.model.utils.rename_field import rename_field


def execute():
	mrinimitable.db.set_value(
		"DocField",
		{"parent": "Purchase Receipt Item", "fieldname": "rate_difference_with_purchase_invoice"},
		"label",
		"Amount Difference with Purchase Invoice",
	)
	rename_field(
		"Purchase Receipt Item",
		"rate_difference_with_purchase_invoice",
		"amount_difference_with_purchase_invoice",
	)
	mrinimitable.clear_cache(doctype="Purchase Receipt Item")
