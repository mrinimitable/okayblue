# Copyright (c) 2015, Mrinimitable Technologies Pvt. Ltd. and Contributors
# License: GNU General Public License v3. See license.txt


import mrinimitable
from mrinimitable import _
from mrinimitable.utils import formatdate

from okayblue.controllers.website_list_for_contact import get_customers_suppliers


def get_context(context):
	context.no_cache = 1
	context.show_sidebar = True
	context.doc = mrinimitable.get_doc(mrinimitable.form_dict.doctype, mrinimitable.form_dict.name)
	context.parents = mrinimitable.form_dict.parents
	context.doc.supplier = get_supplier()
	context.doc.rfq_links = get_link_quotation(context.doc.supplier, context.doc.name)
	unauthorized_user(context.doc.supplier)
	update_supplier_details(context)
	context["title"] = mrinimitable.form_dict.name


def get_supplier():
	doctype = mrinimitable.form_dict.doctype
	parties_doctype = "Request for Quotation Supplier" if doctype == "Request for Quotation" else doctype
	customers, suppliers = get_customers_suppliers(parties_doctype, mrinimitable.session.user)

	return suppliers[0] if suppliers else ""


def check_supplier_has_docname_access(supplier):
	status = True
	if mrinimitable.form_dict.name not in mrinimitable.db.sql_list(
		"""select parent from `tabRequest for Quotation Supplier`
		where supplier = %s""",
		(supplier,),
	):
		status = False
	return status


def unauthorized_user(supplier):
	status = check_supplier_has_docname_access(supplier) or False
	if status is False:
		mrinimitable.throw(_("Not Permitted"), mrinimitable.PermissionError)


def update_supplier_details(context):
	supplier_doc = mrinimitable.get_doc("Supplier", context.doc.supplier)
	context.doc.currency = supplier_doc.default_currency or mrinimitable.get_cached_value(
		"Company", context.doc.company, "default_currency"
	)
	context.doc.currency_symbol = mrinimitable.db.get_value("Currency", context.doc.currency, "symbol", cache=True)
	context.doc.number_format = mrinimitable.db.get_value(
		"Currency", context.doc.currency, "number_format", cache=True
	)
	context.doc.buying_price_list = supplier_doc.default_price_list or ""


def get_link_quotation(supplier, rfq):
	quotation = mrinimitable.db.sql(
		""" select distinct `tabSupplier Quotation Item`.parent as name,
		`tabSupplier Quotation`.status, `tabSupplier Quotation`.transaction_date from
		`tabSupplier Quotation Item`, `tabSupplier Quotation` where `tabSupplier Quotation`.docstatus < 2 and
		`tabSupplier Quotation Item`.request_for_quotation =%(name)s and
		`tabSupplier Quotation Item`.parent = `tabSupplier Quotation`.name and
		`tabSupplier Quotation`.supplier = %(supplier)s order by `tabSupplier Quotation`.creation desc""",
		{"name": rfq, "supplier": supplier},
		as_dict=1,
	)

	for data in quotation:
		data.transaction_date = formatdate(data.transaction_date)

	return quotation or None
