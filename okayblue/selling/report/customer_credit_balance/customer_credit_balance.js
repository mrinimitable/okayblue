// Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors and contributors
// For license information, please see license.txt

mrinimitable.query_reports["Customer Credit Balance"] = {
	filters: [
		{
			fieldname: "company",
			label: __("Company"),
			fieldtype: "Link",
			options: "Company",
			reqd: 1,
			default: mrinimitable.defaults.get_user_default("Company"),
		},
		{
			fieldname: "customer",
			label: __("Customer"),
			fieldtype: "Link",
			options: "Customer",
		},
	],
};
