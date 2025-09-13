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



def calcdiff(im1_path, im2_path):
	"""
	Difference in image of cards vs. no cards.
	If two images have cards, the difference is 28, if one has cards and the other doesn't, difference is 91.
	"""

	im1 = Image.open(im1_path)
	im2 = Image.open(im2_path)
	dif = ImageChops.difference(im1, im2)
	return np.mean(np.array(dif))

def detect_if_cards_in_hand(my_position):
	"""
	The below 'fold_tracker' checks if there are cards in a players' hand.
	If someone has folded there is never cards in their hand.
	(LEFT, UPPER, RIGHT, LOWER).
	"""
	# App coordinates
	big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/big_ss.png",
								  region=(530, 370, 810, 1030))
	# big_ss.show()
	# breakpoint()

	# Grab stacks from each position
	image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/big_ss.png")
	# (LEFT, UPPER, RIGHT, LOWER).

	# each segment points to the card in the players' hands
	# STARTING WITH GUY TO MY LEFT (my hand at the end of this
	# function is always set as False)
	stack_segments = [(0, 545, 76, 600),
					  (47, 154, 120, 204),
					  (398, 3, 472, 60),
					  (635, 231, 713, 287),
					  (685, 622, 760, 680),
					  ]
	image_paths = []
	for pos, image_segment in enumerate(stack_segments, 1):
		# if pos == 5:
		cropped_im = image_all_stacks.crop(image_segment)
		# cropped_im.show()
		# breakpoint()
		cropped_im.save(f"{sys.path[0]}/photo_dump/not_folded{pos}.png")
		cropped_im_path = f"{sys.path[0]}/photo_dump/not_folded{pos}.png"
		image_paths.append(cropped_im_path)

	# Add my position
	# Don't add my path to below, just set mine directly - it is just before returning
	fold_tracker = dict()
	pointer = my_position + 1
	pointer %= 7
	if pointer == 0:
		pointer = 1
	for image in image_paths:
		# Player has folded
		if calcdiff(image, f"{sys.path[0]}/photo_dump/not_folded.png") > 65 and \
				calcdiff(image, f"{sys.path[0]}/photo_dump/folded.png") < 45:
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


# print(f"fold_tracker = {detect_if_cards_in_hand(3)}")
