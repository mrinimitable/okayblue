# Copyright (c) 2017, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt


import mrinimitable
from mrinimitable import _
from mrinimitable.model.document import Document


class ProjectType(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		description: DF.Text | None
		project_type: DF.Data
	# end: auto-generated types

	def on_trash(self):
		if self.name == "External":
			mrinimitable.throw(_("You cannot delete Project Type 'External'"))
