// Copyright (c) 2025, Mrinimitable Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

mrinimitable.query_reports["Incorrect Serial and Batch Bundle"] = {
	filters: [
		{
			fieldname: "item_code",
			label: __("Item Code"),
			fieldtype: "Link",
			options: "Item",
		},
		{
			fieldname: "warehouse",
			label: __("Warehouse"),
			fieldtype: "Link",
			options: "Warehouse",
		},
	],

	get_datatable_options(options) {
		return Object.assign(options, {
			checkboxColumn: true,
		});
	},

	onload(report) {
		report.page.add_inner_button(__("Remove SABB Entry"), () => {
			let indexes = mrinimitable.query_report.datatable.rowmanager.getCheckedRows();
			let selected_rows = indexes.map((i) => mrinimitable.query_report.data[i]);

			if (!selected_rows.length) {
				mrinimitable.throw(__("Please select a row to create a Reposting Entry"));
			} else {
				mrinimitable.call({
					method: "okayblue.stock.report.incorrect_serial_and_batch_bundle.incorrect_serial_and_batch_bundle.remove_sabb_entry",
					freeze: true,
					args: {
						selected_rows: selected_rows,
					},
					callback: function (r) {
						mrinimitable.query_report.refresh();
					},
				});
			}
		});
	},
};
