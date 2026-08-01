import ffmpeg

def extract_chapters(video_file):
    """
    Extract chapters from a video file using ffmpeg-python.
    Returns a list of dicts with title, location, and duration.
    """
    try:
        # Probe the file for metadata
        probe = ffmpeg.probe(video_file)

        # Chapters are stored under 'chapters' key
        chapters = probe.get("chapters", [])
        parsed_chapters = []

        for ch in chapters:
            start = float(ch.get("start_time", 0))
            end = float(ch.get("end_time", 0))
            title = ch.get("tags", {}).get("title", f"Chapter_{len(parsed_chapters)+1}")

            parsed_chapters.append({
                "title": title,
                "location": video_file,
                "duration": int(end - start)
            })

        return parsed_chapters

    except ffmpeg.Error as e:
        print("⚠️ ffmpeg error:", e)
        return []
