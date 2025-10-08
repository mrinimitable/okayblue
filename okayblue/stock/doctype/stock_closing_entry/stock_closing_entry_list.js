mrinimitable.listview_settings["Stock Closing Entry"] = {
	add_fields: ["status"],
	get_indicator: function (doc) {
		return [__(doc.status), mrinimitable.utils.guess_colour(doc.status), "status,=," + doc.status];
	},
};
