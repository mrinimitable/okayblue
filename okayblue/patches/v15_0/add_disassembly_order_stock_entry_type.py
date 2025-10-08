import mrinimitable


def execute():
	if not mrinimitable.db.exists("Stock Entry Type", "Disassemble"):
		mrinimitable.get_doc(
			{
				"doctype": "Stock Entry Type",
				"name": "Disassemble",
				"purpose": "Disassemble",
				"is_standard": 1,
			}
		).insert(ignore_permissions=True)
