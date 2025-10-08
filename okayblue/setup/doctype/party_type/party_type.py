# Copyright (c) 2015, Mrinimitable Technologies and contributors
# For license information, please see license.txt


import mrinimitable
from mrinimitable.model.document import Document


class PartyType(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		account_type: DF.Literal["Payable", "Receivable"]
		party_type: DF.Link
	# end: auto-generated types

	pass


@mrinimitable.whitelist()
@mrinimitable.validate_and_sanitize_search_inputs
def get_party_type(doctype, txt, searchfield, start, page_len, filters):
	cond = ""
	account_type = None

	if filters and filters.get("account"):
		account_type = mrinimitable.db.get_value("Account", filters.get("account"), "account_type")
		if account_type:
			if account_type in ["Receivable", "Payable"]:
				# Include Employee regardless of its configured account_type, but still respect the text filter
				cond = "and (account_type = %(account_type)s or name = 'Employee')"
			else:
				cond = "and account_type = %(account_type)s"

	# Build parameters dictionary
	params = {"txt": "%" + txt + "%", "start": start, "page_len": page_len}
	if account_type:
		params["account_type"] = account_type

	result = mrinimitable.db.sql(
		f"""select name from `tabParty Type`
        where `{searchfield}` LIKE %(txt)s {cond}
        order by name limit %(page_len)s offset %(start)s""",
		params,
	)

	return result or []
