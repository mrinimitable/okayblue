// Copyright (c) 2021, Mrinimitable Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

mrinimitable.ui.form.on("Campaign", {
	refresh: function (frm) {
		okayblue.toggle_naming_series();

		if (frm.is_new()) {
			frm.toggle_display(
				"naming_series",
				mrinimitable.boot.sysdefaults.campaign_naming_by == "Naming Series"
			);
		} else {
			frm.add_custom_button(
				__("View Leads"),
				function () {
					mrinimitable.route_options = { utm_source: "Campaign", utm_campaign: frm.doc.name };
					mrinimitable.set_route("List", "Lead");
				},
				"fa fa-list",
				true
			);
		}
	},
});
