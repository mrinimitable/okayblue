# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt

# For license information, please see license.txt


import mrinimitable
from mrinimitable.model.document import Document
from mrinimitable.model.rename_doc import bulk_rename


class RenameTool(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from mrinimitable.types import DF

		file_to_rename: DF.Attach | None
		select_doctype: DF.Literal[None]
	# end: auto-generated types

	pass


@mrinimitable.whitelist()
def get_doctypes():
	return mrinimitable.db.sql_list(
		"""select name from tabDocType
		where allow_rename=1 and module!='Core' order by name"""
	)


@mrinimitable.whitelist()
def upload(select_doctype=None, rows=None):
	from mrinimitable.utils.csvutils import read_csv_content_from_attached_file

	if not select_doctype:
		select_doctype = mrinimitable.form_dict.select_doctype

	if not mrinimitable.has_permission(select_doctype, "write"):
		raise mrinimitable.PermissionError

	rows = read_csv_content_from_attached_file(mrinimitable.get_doc("Rename Tool", "Rename Tool"))

	# bulk rename allows only 500 rows at a time, so we created one job per 500 rows
	for i in range(0, len(rows), 500):
		mrinimitable.enqueue(
			method=bulk_rename,
			queue="long",
			doctype=select_doctype,
			rows=rows[i : i + 500],
		)
