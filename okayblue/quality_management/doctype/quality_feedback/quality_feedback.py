# Copyright (c) 2019, Mrinimitable Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt


import mrinimitable
from mrinimitable.model.document import Document


class QualityFeedback(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		from okayblue.quality_management.doctype.quality_feedback_parameter.quality_feedback_parameter import (
			QualityFeedbackParameter,
		)

		document_name: DF.DynamicLink
		document_type: DF.Literal["User", "Customer"]
		parameters: DF.Table[QualityFeedbackParameter]
		template: DF.Link
	# end: auto-generated types

	@mrinimitable.whitelist()
	def set_parameters(self):
		if self.template and not getattr(self, "parameters", []):
			for d in mrinimitable.get_doc("Quality Feedback Template", self.template).parameters:
				self.append("parameters", dict(parameter=d.parameter, rating=1))

	def validate(self):
		if not self.document_name:
			self.document_type = "User"
			self.document_name = mrinimitable.session.user
		self.set_parameters()
