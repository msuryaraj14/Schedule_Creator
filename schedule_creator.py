import sys
import os
from utils.video_parser import extract_chapters
from utils.playlist_parser import parse_xspf
from utils.scheduler import build_schedule
from utils.exporters import export_to_ics, export_day_xspf

def main():
    if len(sys.argv) < 2:
        print("Usage: python schedule_creator.py <playlist.xspf | video.mp4 | video.mkv>")
        sys.exit(1)

    file_path = sys.argv[1]
    study_hours = int(input("Enter daily study hours (e.g., 4): "))
    course_name = input("Enter course name (e.g., AWS Cloud Practitioner): ")

    home_dir = os.path.expanduser("~")
    playlist_folder = os.path.join(home_dir, "playlist", course_name.replace(" ", "_"))
    os.makedirs(playlist_folder, exist_ok=True)

    if file_path.endswith(".xspf"):
        tracks = parse_xspf(file_path)
    elif file_path.endswith((".mp4", ".mkv")):
        tracks = extract_chapters(file_path)
        if not tracks:
            print("⚠️ No chapters found in video. Treating entire file as one block.")
            tracks = [{"title": os.path.basename(file_path), "location": file_path, "duration": study_hours * 3600}]
    else:
        print("Unsupported file format. Provide .xspf, .mp4, or .mkv")
        sys.exit(1)

    schedule = build_schedule(tracks, daily_limit_hours=study_hours)

    for day in schedule:
        print(f"Day {day['day']}")
        for item in day["plan"]:
            print(f"  {item['title']} ({item['duration']})")
        print()

    ics_file = os.path.join(playlist_folder, "study_schedule.ics")
    export_to_ics(schedule, ics_file)
    print(f"✅ Day-based schedule exported to {ics_file}")

    export_day_xspf(schedule, playlist_folder)
    print(f"✅ Individual day playlists exported to {playlist_folder}")

if __name__ == "__main__":
    main()
