import os
import xml.etree.ElementTree as ET
from datetime import timedelta, datetime
from ics import Calendar, Event

def export_to_ics(schedule, output_file):
    """Export schedule to an ICS calendar file."""
    calendar = Calendar()
    base_date = datetime.today().date()
    for day in schedule:
        day_offset = timedelta(days=day["day"] - 1)
        event = Event()
        event.name = f"Study Day {day['day']}"
        event.begin = base_date + day_offset
        event.make_all_day()
        event.description = "\n".join([f"{item['title']} ({item['duration']})" for item in day["plan"]])
        calendar.events.add(event)
    with open(output_file, "w") as f:
        f.writelines(calendar)

def export_day_xspf(schedule, folder_path):
    """Export each day plan as an XSPF playlist file."""
    for day in schedule:
        playlist = ET.Element("playlist", version="1", xmlns="http://xspf.org/ns/0/")
        title = ET.SubElement(playlist, "title")
        title.text = f"Study Day {day['day']} Playlist"
        tracklist = ET.SubElement(playlist, "trackList")
        for item in day["plan"]:
            track = ET.SubElement(tracklist, "track")
            location = ET.SubElement(track, "location")
            location.text = item["location"]
            ttitle = ET.SubElement(track, "title")
            ttitle.text = item["title"]
        tree = ET.ElementTree(playlist)
        filename = os.path.join(folder_path, f"Day_{day['day']}.xspf")
        tree.write(filename, encoding="utf-8", xml_declaration=True)
        print(f"📂 Created {filename}")
