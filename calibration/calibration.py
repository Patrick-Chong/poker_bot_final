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
	ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/my_hand.png", region=(543,123, 158, 39))
	ss_of_my_hand.show()

	num_list_6_cards =  [(3, 0, 25, 80), (28, 0, 52, 80), (54, 0, 79, 80),
						(80, 0, 104, 80), (106, 0, 130, 80), (135, 0, 156, 80)]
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

def number_corrector(num_list_or_turn_or_river_num):
	valid_nums = {'1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'}
	corrector = {'T': '7', '1': '10', 'v': '7', 'g': '9', 'c': '9', 'S': '6', 'f': '9', 'a': '7', '&': '8',
				 'i': '6', 'Ty': '7', 're':'7', 'v4':'7', 'V4':'7', 've':'7', 'if':'7'}
	# flop
	if isinstance(num_list_or_turn_or_river_num, list):
		for pos, i in enumerate(num_list_or_turn_or_river_num):
			if i not in valid_nums:
				if i in corrector:
					num_list_or_turn_or_river_num[pos] = corrector[i]
	# turn and river card
	else:
		if num_list_or_turn_or_river_num in corrector:
			num_list_or_turn_or_river_num = corrector[num_list_or_turn_or_river_num]
	return num_list_or_turn_or_river_num

def convert_j_q_k_a(num_list_or_turn_or_river_card):
	j_q_k_a_converter = {'J': '11', 'Q': '12', 'K': '13', 'A': '14'}
	all_acceptable_nums = ['2', '3', '4', '5', '6', '7', '8', '9', '10']
	misdetected_card = False

	# We go into this if statement if we are on the flop
	if isinstance(num_list_or_turn_or_river_card, list):
		for pos, i in enumerate(num_list_or_turn_or_river_card):
			if i in j_q_k_a_converter:
				num_list_or_turn_or_river_card[pos] = j_q_k_a_converter.get(i)
			elif i in all_acceptable_nums:
				pass
			else:
				misdetected_card = True
	# We are in this else statement if we are on the turn
	else:
		if num_list_or_turn_or_river_card in j_q_k_a_converter:
			num_list_or_turn_or_river_card = j_q_k_a_converter.get(num_list_or_turn_or_river_card)
		elif num_list_or_turn_or_river_card in all_acceptable_nums:
			pass
		else:
			misdetected_card = True

	return num_list_or_turn_or_river_card, misdetected_card

def detect_flop_nums_and_suit():
	# (LEFT, UPPER, RIGHT, LOWER)
	flop1_num = []
	flop2_num = []

	# REAL APP COORDINATES
	pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop1.png", region=(732, 780, 233, 30))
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

	flop1_num = [i[:len(i)-1] for i in flop1_num]  # screenshot has additional chars, so only choose the number
	flop1_num = number_corrector(flop1_num)
	flop2_num = [i[:len(i)-1] for i in flop2_num]  # screenshot has additional chars, so only choose the number
	flop2_num = number_corrector(flop2_num)

	flop1_num, misdetected_num_on_flop1 = convert_j_q_k_a(flop1_num)
	flop2_num, misdetected_num_on_flop2 = convert_j_q_k_a(flop2_num)

	print(f'flop1_nums looks like {flop1_num}')
	print(f'flop2_nums looks like {flop2_num}')

def detect_turn_nums_and_suit():
	"""
	(LEFT, UPPER, RIGHT, LOWER)
	"""
	turn1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn1.png", region=(1029, 781, 29, 31))
	turn2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn2.png", region=(1029, 901, 26, 31))
	turn1_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn1.png"
	turn2_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn2.png"
	turn1_image.show()
	turn2_image.show()

	# turn card num and suit detection
	turn1_string = pytesseract.image_to_string(turn1_image_path, config='--psm 6')
	turn2_string = pytesseract.image_to_string(turn2_image_path, config='--psm 6')

	# here it looks like '6\n' or '10\n'
	if turn1_string[:2] == '10':
		turn1_num = '10'
	else:
		turn1_num = turn1_string[0]
	if turn2_string[:2] == '10':
		turn2_num = '10'
	else:
		turn2_num = turn2_string[0]

	# common number recognition problems, try correct
	turn1_num = number_corrector(turn1_num)
	turn2_num = number_corrector(turn2_num)
	turn1_num, misdetected_turn1_num = convert_j_q_k_a(turn1_num)
	turn2_num, misdetected_turn2_num = convert_j_q_k_a(turn2_num)
	print(f'turn1_num looks like {turn1_num}')
	print(f'turn2_num looks like {turn2_num}')

def detect_river_nums_and_suit():
	"""
	(LEFT, UPPER, RIGHT, LOWER)
	"""
	river1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river1.png", region=(1130, 780, 26, 31))
	river2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river2.png", region=(1125, 901, 26, 31))
	river1_image_path = f"{sys.path[0]}/photo_dump/ss_of_river1.png"
	river2_image_path = f"{sys.path[0]}/photo_dump/ss_of_river2.png"
	river1_image.show()
	river2_image.show()

	# turn card num and suit detection
	river1_string = pytesseract.image_to_string(river1_image_path, config='--psm 6')
	river2_string = pytesseract.image_to_string(river2_image_path, config='--psm 6')

	# here it looks like '6\n' or '10\n'
	if river1_string[:2] == '10':
		river1_num = '10'
	else:
		river1_num = river1_string[0]
	if river2_string[:2] == '10':
		river2_num = '10'
	else:
		river2_num = river2_string[0]

	# common number recognition problems, try correct
	river1_num = number_corrector(river1_num)
	river2_num = number_corrector(river2_num)
	# convert the river num to number if it is a face card
	river1_num, misdetected_river1_num = convert_j_q_k_a(river1_num)
	river2_num, misdetected_river2_num = convert_j_q_k_a(river2_num)
	print(f'river1_num looks like {river1_num}')
	print(f'river2_num looks like {river2_num}')


def read_white_text_on_image_my_button_bet_size(image_path, ss):
	im = Image.open(image_path)

	# verify it was Checked by scanning the button; if it is a blue background it means it is a check.
	# crop the right side of the image so none of the white 'check' is in the picture, then detect blue colour
	im = Image.open(image_path)
	im.crop((120, 8, 200, 200))
	ss = Image.open(image_path)
	pixels = list(ss.getdata())
	total_pixels = len(pixels)
	num_of_blue_pixel = 0
	for pixel in pixels:
		R,G,B,C = pixel
		if B > 110:
			num_of_blue_pixel += 1
	if num_of_blue_pixel >= 0.8*total_pixels:
		# it was checked before me, so return 0 as bet size
		return 0
	else:
		return 'green'


def scan_call_button_to_see_bet_amount(pot_size):
	"""
	This function scans my 'call' button at the bottom of the screen, which shows the
	largest bet amount that I need to call to continue the hand or it will show 'Check'.

	(R)!!!
	I had issues reading the number on my call button, so instead of reading I'll assume that opp bet the
	pot if a 'Check' is not detected.
	TO DO: if it was raised or three bet or more?
	"""
	# bet size or 'Check' on my button
	ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/largest_bet_size_my_button.png", region=(897, 1607, 149, 41))
	# ss.show()

	image_path = f"{sys.path[0]}/photo_dump/largest_bet_size_my_button.png"
	final_bet_amount = read_white_text_on_image_my_button_bet_size(image_path, ss)
	if final_bet_amount == 'green':
		return pot_size
	else:
		return final_bet_amount  # should be 0, as it is checked :)


def detect_yellow_strip(image):
	pixels = list(image.getdata())
	yellow_count = 0
	non_yellow_count = 0

	for pixel in pixels:
		r, g, b, c = pixel
		if r >= (2*b) and g >= (2*b):  # this is a yellow strip!
			yellow_count += 1
		else:
			non_yellow_count += 1
	if yellow_count > non_yellow_count:
		return True

def is_it_my_turn_to_act():
	"""
	crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).

	Instead of scanning the bottom yellow bar, I scan the top yellow bar - there is one at the top where my hand is
	that counts down exactly the same - it is easier to scan that.

	You only want to scan the first part of the bar, because if you scan the whole thing there is an issue
	since a big part of it will be black/grey as the timer runs down! And since we are using colour to
	analyse it, it's best to scan the start of the bar which will stay yellow the longest.
	"""
	# Yellow strip just below my hand at top of screen
	my_strip = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/my_top_yellow_strip.png", region=(535, 203, 10, 10))
	my_strip.show()
	my_strip = Image.open(f"{sys.path[0]}/photo_dump/my_top_yellow_strip.png", "r")
	if detect_yellow_strip(my_strip):
		return True
	else:
		return False




print(generate_num_list_from_my_hand())  # generated image of 6 cards in my hand and each individual card
#
# print(get_stack_sizes())  # generates image of everyone's stack size
#
# print(detect_flop_nums_and_suit())  # generates image of the 3 cards on the flop
#
# print(detect_turn_nums_and_suit())  # generates image of the turn card by itself
# #
# print(detect_river_nums_and_suit())  # generates image of the river card by itself

# print(is_it_my_turn_to_act())

# print(scan_call_button_to_see_bet_amount(1.8))
