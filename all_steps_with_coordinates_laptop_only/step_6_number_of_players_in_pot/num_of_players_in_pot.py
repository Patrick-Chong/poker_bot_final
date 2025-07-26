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
		# Big image of everyone's stack all at once
		big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/big_ss_plyrs_in_pot.png", region=(
			530, 360, 757, 1020))
		# big_ss.show()

		# Grab stacks from each position in the ss
		image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/big_ss_plyrs_in_pot.png")
		# (LEFT, UPPER, RIGHT, LOWER).
		stack_segments = [(0, 630,74, 684),  # guy to my left
						  (45, 238,119, 292),  # guy to his left going clockwise
						  (395, 10,471, 68),
						  (638, 238,712, 292),
						  (686, 630,800, 684),
						  ]
		fold_tracker[my_position] = False
		pointer = my_position + 1
		pointer %= 7
		if pointer == 0:
			pointer = 1
		for pos, stack_position in enumerate(stack_segments, 1):
			# if pos == 5:
			# start with my stack and go round clockwise
			cropped_im = image_all_stacks.crop(stack_position)
			# cropped_im.show()

			cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/plyr_in_pot{pos}.png")
			cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/plyr_in_pot{pos}.png"

			if self.calcdiff(cropped_im_path, f"{sys.path[0]}/photo_dump/not_folded.png") > 65 and \
				self.calcdiff(cropped_im_path, f"{sys.path[0]}/photo_dump/folded.png") < 45:
				fold_tracker[pointer] = True
				pointer += 1
				pointer %= 7
				if pointer == 0:
					pointer = 1
			else:
				# player has not folded
				fold_tracker[pointer] = False
				pointer += 1
				pointer %= 7

				if pointer == 0:
					pointer = 1

		# No harm in always setting myself to not folded.
		# But it created loads of issues with SPR and betting when
		# I set my_SPR to 0 or even sometimes, so always set it to False.
		fold_tracker[my_position] = False
		return fold_tracker


# x = PlayersLeftInPot()
# print(f"fold_tracker is"
# 	  f"{x.detect_if_cards_in_hand(2)}")
