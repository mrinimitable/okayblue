# Copyright (c) 2017, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

from collections import Counter

import mrinimitable
from mrinimitable import _
from mrinimitable.model.document import Document


class POSSettings(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		from okayblue.accounts.doctype.pos_field.pos_field import POSField
		from okayblue.accounts.doctype.pos_search_fields.pos_search_fields import POSSearchFields

		invoice_fields: DF.Table[POSField]
		invoice_type: DF.Literal["Sales Invoice", "POS Invoice"]
		pos_search_fields: DF.Table[POSSearchFields]
	# end: auto-generated types

	def validate(self):
		old_doc = self.get_doc_before_save()

		if old_doc.invoice_type != self.invoice_type:
			self.validate_invoice_type()

		self.validate_invoice_fields()

	def validate_invoice_fields(self):
		invoice_fields = [field.fieldname for field in self.invoice_fields]
		duplicate_invoice_fields = {key for key, value in Counter(invoice_fields).items() if value > 1}

		if len(duplicate_invoice_fields):
			for field in duplicate_invoice_fields:
				mrinimitable.throw(
					title=_("Duplicate POS Fields"), msg=_("'{0}' has been already added.").format(field)
				)

	def validate_invoice_type(self):
		pos_opening_entries_count = mrinimitable.db.count(
			"POS Opening Entry", filters={"docstatus": 1, "status": "Open"}
		)
		if pos_opening_entries_count:
			mrinimitable.throw(
				_("{0} cannot be changed with opened Opening Entries.").format(
					mrinimitable.bold(_("Invoice Type"))
				),
				title=_("Invoice Document Type Selection Error"),
			)
