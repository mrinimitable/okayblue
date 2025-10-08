# Copyright (c) 2025, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

# import mrinimitable
from mrinimitable.model.document import Document


class PeggedCurrencies(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		from okayblue.accounts.doctype.pegged_currencies.pegged_currencies import PeggedCurrencies

		pegged_currency_item: DF.Table[PeggedCurrencies]
	# end: auto-generated types

	pass
