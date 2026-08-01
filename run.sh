#!/bin/bash

# Exit immediately if a command fails
set -e

# Check if user provided a file argument
if [ $# -lt 1 ]; then
  echo "Usage: ./run_schedule.sh <video.mp4 | video.mkv | playlist.xspf>"
  exit 1
fi

INPUT_FILE=$1

# Define your scheduler directory and venv location here
# SCHEDULER_DIR="$HOME/.local/bin/schedule_creator"

SCHEDULER_DIR="$HOME/projects/schedule_maker"

VENV_DIR="$SCHEDULER_DIR/venv"

# Ensure scheduler directory exists
if [ ! -d "$SCHEDULER_DIR" ]; then
  echo "🔧 This $SCHEDULER_DIR location does not exits. please specify the correct locaiton in bash script..."
  exit 1
fi

# Create venv if not exists
if [ ! -d "$VENV_DIR" ]; then
  echo "🔧 This $VENV_DIR location does not exits. please specify the correct locaiton......"
  python3 -m venv venv
  source "$VENV_DIR/bin/activate"
  if [ ! -f "$SCHEDULER_DIR/requirements.txt" ]; then
    pip install ics ffmpeg-python
  else
    pip install -r requirements.txt
  fi

else
  # Activate venv
  source "$VENV_DIR/bin/activate"
fi


# Upgrade pip and install dependencies (only once if needed)

# Run the Python script with the given input file
python3 "$SCHEDULER_DIR/schedule_maker.py" "$INPUT_FILE"

# Deactivate venv
deactivate

