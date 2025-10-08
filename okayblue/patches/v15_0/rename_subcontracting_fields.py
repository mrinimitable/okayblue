import mrinimitable
from mrinimitable.model.utils.rename_field import rename_field


def execute():
	if mrinimitable.db.table_exists("Purchase Order Item") and mrinimitable.db.has_column(
		"Purchase Order Item", "sco_qty"
	):
		rename_field("Purchase Order Item", "sco_qty", "subcontracted_quantity")

	if mrinimitable.db.table_exists("Subcontracting Order Item") and mrinimitable.db.has_column(
		"Subcontracting Order Item", "sc_conversion_factor"
	):
		rename_field("Subcontracting Order Item", "sc_conversion_factor", "subcontracting_conversion_factor")
