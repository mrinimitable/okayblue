# Copyright (c) 2025, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import mrinimitable
from mrinimitable.model.document import Document


class SalesForecastItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		adjust_qty: DF.Float
		delivery_date: DF.Date | None
		demand_qty: DF.Float
		forecast_qty: DF.Float
		item_code: DF.Link
		item_name: DF.Data | None
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		uom: DF.Link | None
		warehouse: DF.Link | None
	# end: auto-generated types

	pass
