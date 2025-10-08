import mrinimitable


def execute():
	mrinimitable.reload_doctype("Maintenance Visit")
	mrinimitable.reload_doctype("Maintenance Visit Purpose")

	# Updates the Maintenance Schedule link to fetch serial nos
	from mrinimitable.query_builder.functions import Coalesce

	mvp = mrinimitable.qb.DocType("Maintenance Visit Purpose")
	mv = mrinimitable.qb.DocType("Maintenance Visit")

	mrinimitable.qb.update(mv).join(mvp).on(mvp.parent == mv.name).set(
		mv.maintenance_schedule, Coalesce(mvp.prevdoc_docname, "")
	).where((mv.maintenance_type == "Scheduled") & (mvp.prevdoc_docname.notnull()) & (mv.docstatus < 2)).run(
		as_dict=1
	)
