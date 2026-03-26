import sys
import os
from player import *

VALID_EXTENSIONS = {'.mp4', '.avi', '.mkv', '.gif'}

def main():
	if len(sys.argv) != 2:
		print("Input media file")
		return
	mediafile = sys.argv[1]
	if not os.path.exists(mediafile):
		print("File does not exists")
		return
	ext = os.path.splitext(mediafile)[1].lower()
	if ext not in VALID_EXTENSIONS:
		print("Invalid file extension")
		return
	play(mediafile)


if __name__ == "__main__":
	main()