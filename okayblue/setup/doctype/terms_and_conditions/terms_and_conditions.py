# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import json

import mrinimitable
from mrinimitable import _, throw
from mrinimitable.model.document import Document
from mrinimitable.utils import cint
from mrinimitable.utils.jinja import validate_template


class TermsandConditions(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		buying: DF.Check
		disabled: DF.Check
		selling: DF.Check
		terms: DF.TextEditor | None
		title: DF.Data
	# end: auto-generated types

	def validate(self):
		if self.terms:
			validate_template(self.terms)
		if not cint(self.buying) and not cint(self.selling) and not cint(self.hr) and not cint(self.disabled):
			throw(_("At least one of the Applicable Modules should be selected"))


@mrinimitable.whitelist()
def get_terms_and_conditions(template_name, doc):
	if isinstance(doc, str):
		doc = json.loads(doc)

	terms_and_conditions = mrinimitable.get_doc("Terms and Conditions", template_name)

	if terms_and_conditions.terms:
		return mrinimitable.render_template(terms_and_conditions.terms, doc)
