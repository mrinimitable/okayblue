import mrinimitable


def execute():
	mrinimitable.reload_doc("manufacturing", "doctype", "bom_operation")
	mrinimitable.reload_doc("manufacturing", "doctype", "work_order_operation")

	mrinimitable.db.sql(
		"""
        UPDATE
            `tabBOM Operation` bo
        SET
            bo.batch_size = 1
    """
	)
	mrinimitable.db.sql(
		"""
        UPDATE
            `tabWork Order Operation` wop
        SET
            wop.batch_size = 1
    """
	)
