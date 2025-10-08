# Copyright (c) 2018, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt


from mrinimitable.model.document import Document


class ContractTemplateFulfilmentTerms(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		requirement: DF.Data | None
	# end: auto-generated types

	pass
