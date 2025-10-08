import mrinimitable
from mrinimitable.model.utils.rename_field import rename_field


def execute():
	mrinimitable.reload_doc("assets", "doctype", "asset")
	if mrinimitable.db.has_column("Asset", "purchase_receipt_amount"):
		rename_field("Asset", "purchase_receipt_amount", "purchase_amount")
