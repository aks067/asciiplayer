import cv2

ASCII_CHARS = " .:-=+*#%@"

def pixel_to_ascii(pixel_value):
	index = int(pixel_value) * len(ASCII_CHARS) // 256
	return ASCII_CHARS[index]

def frame_to_ascii(frame):
	gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
	ascii_strings = []
	for row in gray:
		line = ""
		for pixel in row:
			line += pixel_to_ascii(pixel)
		ascii_strings.append(line)
	return ascii_strings