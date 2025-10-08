import mrinimitable


def execute():
	if "lending" in mrinimitable.get_installed_apps():
		return

	mrinimitable.delete_doc("Module Def", "Loan Management", ignore_missing=True, force=True)

	mrinimitable.delete_doc("Workspace", "Loans", ignore_missing=True, force=True)

	print_formats = mrinimitable.get_all(
		"Print Format", {"module": "Loan Management", "standard": "Yes"}, pluck="name"
	)
	for print_format in print_formats:
		mrinimitable.delete_doc("Print Format", print_format, ignore_missing=True, force=True)

	reports = mrinimitable.get_all("Report", {"module": "Loan Management", "is_standard": "Yes"}, pluck="name")
	for report in reports:
		mrinimitable.delete_doc("Report", report, ignore_missing=True, force=True)

	doctypes = mrinimitable.get_all("DocType", {"module": "Loan Management", "custom": 0}, pluck="name")
	for doctype in doctypes:
		mrinimitable.delete_doc("DocType", doctype, ignore_missing=True, force=True)

	notifications = mrinimitable.get_all(
		"Notification", {"module": "Loan Management", "is_standard": 1}, pluck="name"
	)
	for notifcation in notifications:
		mrinimitable.delete_doc("Notification", notifcation, ignore_missing=True, force=True)

	for dt in ["Web Form", "Dashboard", "Dashboard Chart", "Number Card"]:
		records = mrinimitable.get_all(dt, {"module": "Loan Management", "is_standard": 1}, pluck="name")
		for record in records:
			mrinimitable.delete_doc(dt, record, ignore_missing=True, force=True)

	custom_fields = {
		"Loan": ["repay_from_salary"],
		"Loan Repayment": ["repay_from_salary", "payroll_payable_account"],
	}

	for doc, fields in custom_fields.items():
		filters = {"dt": doc, "fieldname": ["in", fields]}
		records = mrinimitable.get_all("Custom Field", filters=filters, pluck="name")
		for record in records:
			mrinimitable.delete_doc("Custom Field", record, ignore_missing=True, force=True)
