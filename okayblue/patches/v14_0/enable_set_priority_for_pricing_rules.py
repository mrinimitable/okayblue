import mrinimitable


def execute():
	pr_table = mrinimitable.qb.DocType("Pricing Rule")
	(
		mrinimitable.qb.update(pr_table)
		.set(pr_table.has_priority, 1)
		.where((pr_table.priority.isnotnull()) & (pr_table.priority != ""))
	).run()
