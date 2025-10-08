import mrinimitable


def get_context(context):
	context.no_cache = 1

	timelog = mrinimitable.get_doc("Time Log", mrinimitable.form_dict.timelog)

	context.doc = timelog
