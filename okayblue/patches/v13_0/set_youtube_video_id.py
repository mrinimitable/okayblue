import mrinimitable

from okayblue.utilities.doctype.video.video import get_id_from_url


def execute():
	mrinimitable.reload_doc("utilities", "doctype", "video")

	for video in mrinimitable.get_all("Video", fields=["name", "url", "youtube_video_id"]):
		if video.url and not video.youtube_video_id:
			mrinimitable.db.set_value("Video", video.name, "youtube_video_id", get_id_from_url(video.url))
