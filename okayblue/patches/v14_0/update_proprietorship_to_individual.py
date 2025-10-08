import mrinimitable


def execute():
	for doctype in ["Customer", "Supplier"]:
		field = doctype.lower() + "_type"
		mrinimitable.db.set_value(doctype, {field: "Proprietorship"}, field, "Individual")
