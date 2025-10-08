import click
import mrinimitable


def execute():
	table = "tabStock Ledger Entry"
	index = "posting_datetime_creation_index"

	if not mrinimitable.db.has_index(table, index):
		return

	try:
		mrinimitable.db.sql_ddl(f"ALTER TABLE `{table}` DROP INDEX `{index}`")
		click.echo(f"✓ dropped {index} index from {table}")
	except Exception:
		mrinimitable.log_error("Failed to drop index")
