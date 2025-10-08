import mrinimitable
from mrinimitable.query_builder import DocType


def execute():
	default_accounting_dimension()
	ADF = DocType("Accounting Dimension Filter")
	AD = DocType("Accounting Dimension")

	accounting_dimension_filter = (
		mrinimitable.qb.from_(ADF)
		.join(AD)
		.on(AD.document_type == ADF.accounting_dimension)
		.select(ADF.name, AD.fieldname, ADF.accounting_dimension)
	).run(as_dict=True)

	for doc in accounting_dimension_filter:
		value = doc.fieldname or mrinimitable.scrub(doc.accounting_dimension)
		mrinimitable.db.set_value(
			"Accounting Dimension Filter",
			doc.name,
			"fieldname",
			value,
			update_modified=False,
		)


def default_accounting_dimension():
	ADF = DocType("Accounting Dimension Filter")
	for dim in ("Cost Center", "Project"):
		(
			mrinimitable.qb.update(ADF)
			.set(ADF.fieldname, mrinimitable.scrub(dim))
			.where(ADF.accounting_dimension == dim)
			.run()
		)
