import mrinimitable
from mrinimitable.query_builder.functions import IfNull


def execute():
	update_delivery_note()
	update_pick_list_items()


def update_delivery_note():
	DN = mrinimitable.qb.DocType("Delivery Note")
	DNI = mrinimitable.qb.DocType("Delivery Note Item")

	mrinimitable.qb.update(DNI).join(DN).on(DN.name == DNI.parent).set(DNI.against_pick_list, DN.pick_list).where(
		IfNull(DN.pick_list, "") != ""
	).run()


def update_pick_list_items():
	PL = mrinimitable.qb.DocType("Pick List")
	PLI = mrinimitable.qb.DocType("Pick List Item")

	pick_lists = mrinimitable.qb.from_(PL).select(PL.name).where(PL.status == "Completed").run(pluck="name")

	if not pick_lists:
		return

	mrinimitable.qb.update(PLI).set(PLI.delivered_qty, PLI.picked_qty).where(PLI.parent.isin(pick_lists)).run()
