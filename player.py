# player.py
import cv2
import time
import sys
import os
import shutil
import subprocess
from converter import frame_to_ascii

def extract_audio(mediafile):
	audio_path = "/tmp/asciiplayer_audio.mp3"
	subprocess.run(
		["ffmpeg", "-i", mediafile, "-q:a", "0", "-map", "a", audio_path, "-y"],
		capture_output=True
	)
	return audio_path

def play(mediafile):
	video = cv2.VideoCapture(mediafile)
	fps = video.get(cv2.CAP_PROP_FPS)
	vid_width = video.get(cv2.CAP_PROP_FRAME_WIDTH)
	vid_height = video.get(cv2.CAP_PROP_FRAME_HEIGHT)
	ratio = vid_width / vid_height

	audio_path = extract_audio(mediafile)
	audio_proc = subprocess.Popen(
		["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", audio_path]
	)

	print("\033[?25l", end="")
	print("\033[2J", end="")

	while True:
		success, frame = video.read()
		if not success:
			break
		term_width, term_height = shutil.get_terminal_size()
		new_width = term_width
		new_height = int(new_width / ratio / 2)
		if new_height > term_height - 1:
			new_height = term_height - 1
			new_width = int(new_height * ratio * 2)
		frame = cv2.resize(frame, (new_width, new_height))
		pixels = frame_to_ascii(frame)
		sys.stdout.write("\033[H")
		for line in pixels:
			sys.stdout.write(line + "\033[K\n")
		sys.stdout.flush()
		time.sleep(1 / fps)

	print("\033[?25h")
	audio_proc.terminate()
	os.remove(audio_path)
	video.release()