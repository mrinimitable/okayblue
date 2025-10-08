// Copyright (c) 2016, Mrinimitable Technologies Pvt. Ltd. and contributors
// For license information, please see license.txt

mrinimitable.ui.form.on("Selling Settings", {
	after_save(frm) {
		mrinimitable.boot.user.defaults.editable_price_list_rate = frm.doc.editable_price_list_rate;
	},
});
