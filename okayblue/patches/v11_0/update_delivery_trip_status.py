# Copyright (c) 2017, Mrinimitable and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable


def execute():
	mrinimitable.reload_doc("setup", "doctype", "global_defaults", force=True)
	mrinimitable.reload_doc("stock", "doctype", "delivery_trip")
	mrinimitable.reload_doc("stock", "doctype", "delivery_stop", force=True)

	for trip in mrinimitable.get_all("Delivery Trip"):
		trip_doc = mrinimitable.get_doc("Delivery Trip", trip.name)

		status = {0: "Draft", 1: "Scheduled", 2: "Cancelled"}[trip_doc.docstatus]

		if trip_doc.docstatus == 1:
			visited_stops = [stop.visited for stop in trip_doc.delivery_stops]
			if all(visited_stops):
				status = "Completed"
			elif any(visited_stops):
				status = "In Transit"

		mrinimitable.db.set_value("Delivery Trip", trip.name, "status", status, update_modified=False)
