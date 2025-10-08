import mrinimitable


def execute():
	mrinimitable.reload_doc("core", "doctype", "scheduled_job_type")
	if mrinimitable.db.exists("Scheduled Job Type", "repost_item_valuation.repost_entries"):
		mrinimitable.db.set_value("Scheduled Job Type", "repost_item_valuation.repost_entries", "stopped", 0)
