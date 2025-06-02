import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image, ImageChops
import pytesseract
import pyautogui
import numpy as np
from pytesseract import pytesseract
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


class PlayersLeftInPot:

	def calcdiff(self, im1_path, im2_path):
		"""
		Difference in image of cards vs. no cards.
		If two images have cards, the difference is 28, if one has cards and the other doesn't, difference is 91.
		"""

		im1 = Image.open(im1_path)
		im2 = Image.open(im2_path)
		dif = ImageChops.difference(im1, im2)
		return np.mean(np.array(dif))

	def detect_if_cards_in_hand(self, my_position):
		"""
		The below 'fold_tracker' checks if there are cards in a players' hand.
		If someone has folded there is never cards in their hand.
		(LEFT, UPPER, RIGHT, LOWER).
		"""
		fold_tracker = dict()
		# My position - I always set myself to not folded - no harm in doing this
		image1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/img1.png", region=(
			1060, 1325, 76, 50))
		image1_path = f"{sys.path[0]}/photo_dump/img1.png"
		# Guy to my left
		image2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/img2.png", region=(
			550, 1040, 65,52))
		image2_path = f"{sys.path[0]}/photo_dump/img2.png"
		# Guy two to left
		image3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/img3.png", region=(
			605, 637, 65,52))
		image3_path = f"{sys.path[0]}/photo_dump/img3.png"
		# Guy top of screen
		image4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/img4.png", region=(
			965, 400, 65, 52))
		image4_path = f"{sys.path[0]}/photo_dump/img4.png"
		# Guy top of screen + 1
		image5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/img5.png", region=(
			1209, 634, 65,52))
		image5_path = f"{sys.path[0]}/photo_dump/img5.png"
		# Guy top of screen + 2
		image6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/img6.png", region=(
			1264, 1040, 65,52))
		image6_path = f"{sys.path[0]}/photo_dump/img6.png"

		# image1.show()
		# image2.show()
		# image3.show()
		# image4.show()
		# image5.show()
		# image6.show()

		# Add my position
		# Don't add my path to below, just set mine directly - it is just before returning
		images = [image2_path, image3_path, image4_path, image5_path, image6_path]
		# images = [image4_path]

		pointer = my_position + 1
		pointer %= 7
		if pointer == 0:
			pointer = 1
		for image in images:
			# Player has folded
			if self.calcdiff(image, f"{sys.path[0]}/photo_dump/not_folded.png") > 65 and \
					self.calcdiff(image, f"{sys.path[0]}/photo_dump/folded.png") < 45:
				# breakpoint()
				fold_tracker[pointer] = True
				pointer += 1
				pointer %= 7
				if pointer == 0:
					pointer = 1
			else:
				# breakpoint()
				# player has not folded
				fold_tracker[pointer] = False
				pointer += 1
				pointer %= 7

				if pointer == 0:
					pointer = 1
		# No harm in always setting myself to not folded.
		# But it created loads of issues with SPR and betting when
		# I set my_SPR to 0 or even sometimes, so ALWAYS SET MY POSITION TO FALSE.
		fold_tracker[my_position] = False
		return fold_tracker


# x = PlayersLeftInPot()
# print(f"fold_tracker is"
# 	  f"{x.detect_if_cards_in_hand(2)}")
