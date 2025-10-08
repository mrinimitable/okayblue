import mrinimitable


def execute():
	# Erase all default item manufacturers that dont exist.
	item = mrinimitable.qb.DocType("Item")
	manufacturer = mrinimitable.qb.DocType("Manufacturer")

	(
		mrinimitable.qb.update(item)
		.set(item.default_item_manufacturer, None)
		.left_join(manufacturer)
		.on(item.default_item_manufacturer == manufacturer.name)
		.where(manufacturer.name.isnull() & item.default_item_manufacturer.isnotnull())
	).run()
