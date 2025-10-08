import click
import mrinimitable


def execute():
	table = "tabStock Ledger Entry"
	index_list = ["posting_datetime_creation_index", "item_warehouse", "batch_no_item_code_warehouse_index"]

	for index in index_list:
		if not mrinimitable.db.has_index(table, index):
			continue

		try:
			mrinimitable.db.sql_ddl(f"ALTER TABLE `{table}` DROP INDEX `{index}`")
			click.echo(f"✓ dropped {index} index from {table}")
		except Exception:
			mrinimitable.log_error("Failed to drop index")
