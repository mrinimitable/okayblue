import mrinimitable
from mrinimitable.model.utils.rename_field import rename_field


def execute():
	if mrinimitable.db.has_column("Delivery Stop", "lock"):
		rename_field("Delivery Stop", "lock", "locked")
