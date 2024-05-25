import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image
import pytesseract
import pyautogui


def convert_J_Q_K_A(num_list):
	J_Q_K_A_converter = {'J': '11', 'Q': '12', 'K': '13', 'A': '14'}
	for pos, i in enumerate(num_list):
		if i in J_Q_K_A_converter:
			num_list[pos] = J_Q_K_A_converter[i]
	# Convert all strings to integers
	for pos, i in enumerate(num_list):
		num_list[pos] = int(i)
	return num_list

def generate_num_list_from_my_hand():
	"""
	crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).

	After going through a sample of 150 hands, the only misreads that come up is '10' being detected as '0' - a few cases
	of this.
	And one misdetect a 9 of hearts as '2)'
	"""
	# Common cards used to fill num list
	common_num_cards = {'A', 'K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2'}
	num_list_detection = []
	ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/my_hand.png", region=(542, 123, 158, 39))
	ss_of_my_hand.show()

	num_list_6_cards = [(4, 0, 27, 47), (28, 0, 52, 45), (55, 1, 80, 54),
						(82, 0, 105, 47), (108, 0, 131, 45), (133, 1, 158, 54)]
	num_list_image_open = Image.open(f"{sys.path[0]}/photo_dump/my_hand.png")
	count = 1
	for coordinate_split in num_list_6_cards:
		cropped_im = num_list_image_open.crop(coordinate_split)
		# commented out is to test individual cards - what they look like
		cropped_im.save(f"{sys.path[0]}/photo_dump/individual_card_{count}.png")
		cropped_im_path = f"{sys.path[0]}/photo_dump/individual_card_{count}.png"
		new_im = Image.open(cropped_im_path)
		new_im.show()
		# breakpoint()
		current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
		num_list_detection.append(current_num)

	# Here num_list looks like: ['A\n', 'K\n', '10\n', '10\n', '8\n', '7\n']
	num_list = []
	for card in num_list_detection:
		if len(card) == 2:
			num_list.append(card[0])
		elif len(card) == 3:
			num_list.append(card[:2])

	# Changing '0' -> '10'  and '2)' -> '9'  and  'S' -> 9 of SPADES only; only nums that get mis-detected
	for pos, num in enumerate(num_list):
		if num == '0':
			num_list[pos] = '10'
		elif num == '2)':
			num_list[pos] = '9'
		elif num == 'S':
			num_list[pos] = '9'

	if not all(card in common_num_cards for card in num_list):
		print('HITTING A BREAKPOINT!! detected a card in my hand that is not a card in the deck')
		ss_of_my_hand.show()
		breakpoint()

	# in here num_list gets turned into integers
	num_list = convert_J_Q_K_A(num_list)
	num_list = sorted(num_list, key=int, reverse=True)

	return num_list

#########################################################

def get_stack_sizes():
	"""
	crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).
	"""
	stack_tracker = dict()
	# App coordinates

	# my stack
	stack1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack1.png", region=(919, 1458, 94, 30))
	# guy to my left
	stack2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack2.png", region=(617, 1147, 94, 30))
	# guy two to my left
	stack3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack3.png", region=(667, 726, 94, 30))
	# guy top of screen
	# two ss for guy top of screen as detection fails only on this seat, sometimes
	stack4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack4.png", region=(918, 482, 94, 30))
	stack4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack4.png", region=(921, 482, 94, 30))
	# top of screen + 1
	stack5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack5.png", region=(1173, 727, 94, 30))
	# top of screen + 2
	stack6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack6.png", region=(1225, 1147, 94, 30))

	stack1.show()
	stack2.show()
	stack3.show()
	stack4.show()
	stack5.show()
	stack6.show()

###################################################################


def detect_flop_nums_and_suit():
	# (LEFT, UPPER, RIGHT, LOWER)
	flop1_num = []
	flop2_num = []

	# REAL APP COORDINATES
	pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop1.png", region=(731, 780, 233, 30))
	pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop2.png", region=(735, 900, 233, 31))
	image_of_flop1_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop1.png")
	image_of_flop2_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop2.png")
	image_of_flop1_cards.show()
	image_of_flop2_cards.show()

	# Get the three individual nums and suits from the TWO separate flop cards
	crop_coordinates_of_flop1_cards = [(0, 0, 30, 47), (97, 0, 129, 45), (197, 1, 226, 54)]
	crop_coordinates_of_flop2_cards = [(1, 1, 33, 44), (97, 0, 129, 44), (195, 1, 223, 51)]
	two_flop_coordinates = [crop_coordinates_of_flop1_cards, crop_coordinates_of_flop2_cards]
	for pos, curr_flop in enumerate(two_flop_coordinates):
		for flop_coord in curr_flop:
			if pos == 0:  # flop1
				cropped_im = image_of_flop1_cards.crop(flop_coord)
				cropped_im.save(f"{sys.path[0]}/photo_dump/flop1_card.png")
				cropped_im_path = f"{sys.path[0]}/photo_dump/flop1_card.png"
				new_im = Image.open(cropped_im_path)
				new_im.show()
				current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
				flop1_num.append(current_num)
			elif pos == 1:  # flop2
				cropped_im = image_of_flop2_cards.crop(flop_coord)
				cropped_im.save(f"{sys.path[0]}/photo_dump/flop2_card.png")
				cropped_im_path = f"{sys.path[0]}/photo_dump/flop2_card.png"
				new_im = Image.open(cropped_im_path)
				new_im.show()
				current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
				flop2_num.append(current_num)


def detect_turn_nums_and_suit():
		"""
		This function will simply take a picture of the two turn cards, and return them in
		two lists, so that they can be easily added to self.flop.

		Detects perfectly, only thing it misreads is the 7 (that is non-black)

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		turn1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn1.png", region=(1029, 781, 29, 31))
		turn2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn2.png", region=(1029, 902, 26, 31))
		turn1_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn1.png"
		turn2_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn2.png"
		turn1_image.show()
		turn2_image.show()

def detect_river_nums_and_suit():
		"""
		Basically the same as the turn function above.

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		river1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river1.png", region=(1130, 780, 26, 31))
		river2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river2.png", region=(1125, 901, 26, 31))
		river1_image_path = f"{sys.path[0]}/photo_dump/ss_of_river1.png"
		river2_image_path = f"{sys.path[0]}/photo_dump/ss_of_river2.png"
		river1_image.show()
		river2_image.show()


# print(generate_num_list_from_my_hand())  # generated image of 6 cards in my hand and each individual card
#
# print(get_stack_sizes())  # generates image of everyone's stack size

# print(detect_flop_nums_and_suit())  # generates image of the 3 cards on the flop

# print(detect_turn_nums_and_suit())  # generates image of the turn card by itself
#
# print(detect_river_nums_and_suit())  # generates image of the river card by itself


