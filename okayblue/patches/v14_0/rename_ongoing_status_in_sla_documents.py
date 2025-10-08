import mrinimitable


def execute():
	active_sla_documents = [
		sla.document_type for sla in mrinimitable.get_all("Service Level Agreement", fields=["document_type"])
	]

	for doctype in active_sla_documents:
		doctype = mrinimitable.qb.DocType(doctype)
		try:
			mrinimitable.qb.update(doctype).set(doctype.agreement_status, "First Response Due").where(
				doctype.first_responded_on.isnull()
			).run()

			mrinimitable.qb.update(doctype).set(doctype.agreement_status, "Resolution Due").where(
				doctype.agreement_status == "Ongoing"
			).run()

		except Exception:
			mrinimitable.log_error("Failed to Patch SLA Status")
