import mrinimitable
from mrinimitable.model.utils.rename_field import rename_field


def execute():
	if mrinimitable.db.has_column("Material Request", "price_list"):
		rename_field(
			"Material Request",
			"price_list",
			"buying_price_list",
		)
