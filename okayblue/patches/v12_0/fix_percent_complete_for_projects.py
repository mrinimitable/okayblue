import mrinimitable
from mrinimitable.utils import flt


def execute():
	for project in mrinimitable.get_all("Project", fields=["name", "percent_complete_method"]):
		total = mrinimitable.db.count("Task", dict(project=project.name))
		if project.percent_complete_method == "Task Completion" and total > 0:
			completed = mrinimitable.db.sql(
				"""select count(name) from tabTask where
					project=%s and status in ('Cancelled', 'Completed')""",
				project.name,
			)[0][0]
			percent_complete = flt(flt(completed) / total * 100, 2)
			if project.percent_complete != percent_complete:
				mrinimitable.db.set_value("Project", project.name, "percent_complete", percent_complete)
				if percent_complete == 100:
					mrinimitable.db.set_value("Project", project.name, "status", "Completed")
