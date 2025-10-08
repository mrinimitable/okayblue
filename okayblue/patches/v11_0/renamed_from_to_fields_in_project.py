# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable
from mrinimitable.model.utils.rename_field import rename_field


def execute():
	mrinimitable.reload_doc("projects", "doctype", "project")

	if mrinimitable.db.has_column("Project", "from"):
		rename_field("Project", "from", "from_time")
		rename_field("Project", "to", "to_time")
