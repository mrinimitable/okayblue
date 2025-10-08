# Copyright (c) 2020, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	if mrinimitable.db.exists("DocType", "Issue"):
		mrinimitable.reload_doc("support", "doctype", "issue")
		rename_status()


def rename_status():
	mrinimitable.db.sql(
		"""
		UPDATE
			`tabIssue`
		SET
			status = 'On Hold'
		WHERE
			status = 'Hold'
	"""
	)
