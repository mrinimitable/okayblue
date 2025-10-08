import mrinimitable


def get_context(context):
	context.no_cache = 1

	task = mrinimitable.get_doc("Task", mrinimitable.form_dict.task)

	context.comments = mrinimitable.get_all(
		"Communication",
		filters={"reference_name": task.name, "comment_type": "comment"},
		fields=["subject", "sender_full_name", "communication_date"],
	)

	context.doc = task
