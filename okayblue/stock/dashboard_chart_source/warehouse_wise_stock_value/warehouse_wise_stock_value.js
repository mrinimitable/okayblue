mrinimitable.provide("mrinimitable.dashboards.chart_sources");

mrinimitable.dashboards.chart_sources["Warehouse wise Stock Value"] = {
	method: "okayblue.stock.dashboard_chart_source.warehouse_wise_stock_value.warehouse_wise_stock_value.get",
	filters: [
		{
			fieldname: "company",
			label: __("Company"),
			fieldtype: "Link",
			options: "Company",
			default: mrinimitable.defaults.get_user_default("Company"),
		},
	],
};
