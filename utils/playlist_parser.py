import os
import urllib.parse
import xml.etree.ElementTree as ET

def parse_xspf(file_path):
    """Parse an XSPF playlist file into tracks."""
    tree = ET.parse(file_path)
    root = tree.getroot()
    ns = {"xspf": "http://xspf.org/ns/0/"}
    tracks = []
    for track in root.find("xspf:trackList", ns):
        title = track.find("xspf:title", ns)
        location = track.find("xspf:location", ns)
        duration = track.find("xspf:duration", ns)

        if title is not None and title.text and title.text.strip():
            track_title = title.text.strip().replace("%20", "_")
        elif location is not None and location.text:
            decoded_location = urllib.parse.unquote(location.text)
            filename = os.path.splitext(os.path.basename(decoded_location))[0]
            track_title = filename.replace(" ", "_")
        else:
            track_title = "Untitled"

        tracks.append({
            "title": track_title,
            "location": location.text if location is not None else "",
            "duration": int(duration.text) // 1000 if duration is not None else 0
        })
    return tracks
