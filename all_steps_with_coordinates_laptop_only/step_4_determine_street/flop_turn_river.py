import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
import os
from PIL import Image
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


class FlopTurnRiver:

	@staticmethod
	def determine_on_what_street():
		# (LEFT, UPPER, RIGHT, LOWER)
		image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/flop.png", region=(
			735, 785, 470, 60))

		# image.show()

		image_of_flop_turn_river_cards = Image.open(f"{sys.path[0]}/photo_dump/flop.png")
		# Note below coordinates represent river, turn, flop
		crop_flop_turn_river = [(370, 1, 400, 300), (270, 1, 310, 53), (180, 20, 220, 200)]
		# crop_flop_turn_river = [(340, 1, 400, 300)]  # river
		for pos, crop_coord in enumerate(crop_flop_turn_river):
			# if pos == 1:
			cropped_image = image_of_flop_turn_river_cards.crop(crop_coord)
			# cropped_image.show()
			if FlopTurnRiver.check_card(cropped_image):
				if pos == 0:
					return 'on_river'
				elif pos == 1:
					return 'on_turn'
				elif pos == 2:
					return 'on_flop'
		return 'pre_flop_play'

	@staticmethod
	def check_card(screenshot_of_card):
		"""
		This function will check if the area being scanned is a card; 
		to help determine if we are on the flop, turn or river street.
		"""
		pixels = list(screenshot_of_card.getdata())
		r_biggest = 0
		g_biggest = 0
		b_biggest = 0
		black_detection = 0
		for pixel in pixels:
			r, g, b, c = pixel
			if r > r_biggest:
				r_biggest = r
			if g > g_biggest:
				g_biggest = g
			if b > b_biggest:
				b_biggest = b
			# Check if bot detection is on screen - black pixels will have first three numbers all very low (less than 10, but > 0)
			if 0<r<10 and 0<g<10 and 0<b<10:
				black_detection += 1

		# check if bot detection is on screen
		if black_detection >= 800:
			os.system("echo 'Bot detection has been hit, please solve the puzzle'")
			os.system("say 'Bot detection has been hit, please solve the puzzle'")
			logging.error(f'Bot detection has been hit flop_turn_river.py')
			print(f'Bot detection has been hit flop_turn_river.py')
			raise Exception('Bot detection has been hit in flop_turn_river.py')

		# print(R_biggest, g_biggest, b_biggest)
		if r_biggest > 230 or b_biggest > 230 or g_biggest > 230:
			return True


# x = FlopTurnRiver()
# print(x.determine_on_what_street())
