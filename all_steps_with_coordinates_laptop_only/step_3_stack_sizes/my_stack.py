import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys, os
from PIL import Image
import pytesseract
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


def get_pot_size(image_all_stacks, big_blind):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).
	"""
	pot_size_segment = (304, 186,380, 211)
	cropped_im = image_all_stacks.crop(pot_size_segment)
	# cropped_im.show()
	# breakpoint()
	cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/pot_size.png")
	cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/pot_size.png"
	new_im = Image.open(cropped_im_path)
	pot_size = pytesseract.image_to_string(new_im, config='--psm 6')

	if '.' not in pot_size:
		final_pot_size = [char for char in pot_size if char.isdigit()]
		final_pot_size = ''.join(final_pot_size)
		if final_pot_size == '':
			return 3
		return float(final_pot_size)

	final_pot_size = ''
	for char in pot_size:
		if char.isdigit() or char == '.':
			final_pot_size += char
	try:
		final_pot_size = float(final_pot_size)
		# See bottom of function comments; correct decimal detectionAdd commentMore actions
		if final_pot_size >= big_blind * 100 * 6:
			logger.info(f'dividing final_pot_size {final_pot_size} by 100')
			final_pot_size = final_pot_size / 100
		return final_pot_size
	except:
		# WARNING!!!!!
		# You CANNOT set pot_size to total_bet_amount_under_pot;
		# Because I calculate guy_to_right_bet_size = 0 based on comparing pot_size and total_pot_size_incl_bets
		###### MUST GET pot_size right; a lot of things like guy_to_right_bet_size is based on it!!! ######
		os.system("echo 'pot size could not be detected, setting it to three point two ON THE FLOP, please look'")
		os.system("say 'pot size could not be detected, setting it to three point two ON THE FLOP, please look'")
		logger.error(f'#########  WARNING:  Setting it to 3.2 ON THE FLOP ##########################')
		return 3.2


def get_stack_sizes_and_pot_size(my_position, big_blind):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).
	"""
	stack_tracker = dict()
	# App coordinates
	big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
					region=(600, 448, 810, 1030))
	# big_ss.show()
	# breakpoint()

	# Grab stacks from each position in the ssAdd commentMore actions
	image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png")
	# (LEFT, UPPER, RIGHT, LOWER).

	# TODO: 4.84 was 484, but after adjusting it detected '.'
	stack_segments = [(285, 993, 390, 1026),
					  (0, 690, 94, 720),
					  (47, 285, 143, 309),
					  (299, 40, 382, 69),
					  (545, 276, 630, 309),
					  (582, 690, 690, 721),
					  ]
	current_pos = my_position
	for pos, stack_position in enumerate(stack_segments, 1):
		# if pos == 1:
			# start with my stack and go round clockwise
		cropped_im = image_all_stacks.crop(stack_position)
		# cropped_im.show()

		cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
		cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
		new_im = Image.open(cropped_im_path)
		current_stack = pytesseract.image_to_string(new_im, config='--psm 6')

		# breakpoint()
		# Usually current_stack looks like 10.01/n, and the /n is the last char and counts as one char.
		if current_stack:
			current_stack = current_stack[:len(current_stack) - 1]
		# start by filling in my stack, for first loop where pos=1
		stack_tracker[current_pos] = current_stack
		current_pos += 1  # moving current_pos clockwise starting from my position
		current_pos = current_pos % 7
		if current_pos == 0:
			current_pos = 1

	valid_numbers_and_decimals = '1234567890.'
	for key in stack_tracker:
		if not all([num in valid_numbers_and_decimals for num in stack_tracker[key]]):
			# seat is empty, so set stack to 0
			stack_tracker[key] = 0
			continue

	pot_size = get_pot_size(image_all_stacks, big_blind)
	return stack_tracker, pot_size


# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# print(get_stack_sizes_and_pot_size(3, 0.4))
