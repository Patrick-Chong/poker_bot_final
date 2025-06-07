import os, pytesseract, pyautogui, logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image, ImageChops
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
								  region=(545, 375, 815, 1030))
	# big_ss.show()
	# breakpoint()

	# Grab stacks from each position in the ssAdd commentMore actions
	image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/big_ss.png")
	# (LEFT, UPPER, RIGHT, LOWER).

	stack_segments = [(0, 661, 80, 717),
					  (48, 256, 125, 318),
					  (415, 20, 493, 80),
					  (661, 258, 741, 312),
					  (715, 660, 790, 720),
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
	im = Image.open(cropped_im_path)
	new_im = im.resize((100, 45))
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


def adjust_pot_size(stack_tracker, pot_size):
	"""Often the '.' is missed when detecting pot size, so compare it against stacks - it shoukd never be
	more than any stack, and if it is, check if it is bigger than 10x a few of the stacks, if so
	then divide it by 100."""
	pot_bigger_than_stack_count = any([stack for stack in stack_tracker if pot_size > stack * 10])
	if pot_bigger_than_stack_count:
		return pot_size / 100


def get_stack_sizes_and_pot_size_and_fold_tracker(my_position, big_blind, first_run_stacks=None):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).

	first_run_stacks will hold the stacks if it was run the first time we are on a street,
	and is being passed into this function, or will be empty and we fill it when it is my
	turn to act.
	"""
	fold_tracker = detect_if_cards_in_hand(my_position)
	stack_tracker = dict()

	# Grab stacks from each position in the ss
	image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png")
	if not first_run_stacks:
		first_run_stacks = []
		big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
						region=(600, 448, 810, 1030))
		# big_ss.show()
		# breakpoint()

		# (LEFT, UPPER, RIGHT, LOWER).

		# TODO: 4.84 was 484, but after adjusting it detected '.'
		stack_segments = [(285, 993, 390, 1026),
						  (0, 690, 93, 721),
						  (47, 283, 143, 309),
						  (299, 40, 382, 69),
						  (546, 283, 630, 309),
						  (584, 690, 689, 721),
						  ]
		for pos, stack_position in enumerate(stack_segments, 1):
			# if pos == 1:
				# start with my stack and go round clockwise
			cropped_im = image_all_stacks.crop(stack_position)

			cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
			# cropped_im.show()
			cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
			im = Image.open(cropped_im_path)
			new_im = im.resize((140, 45))
			new_im.show()
			current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
			first_run_stacks.append(current_stack)

	current_pos = my_position
	for pos, current_stack in enumerate(first_run_stacks, 1):
		# breakpoint()
		# Usually current_stack looks like 10.01/n, and the /n is the last char and counts as one char.
		if fold_tracker[current_pos]:
			stack_tracker[current_pos] = 0
		else:
			if current_stack:
				# print(f'current_stack looks like {current_stack}')
				current_stack = current_stack[:len(current_stack) - 1]  # it is a string here
				stack_tracker[current_pos] = current_stack
				# N.B. detected one 15.10. ; and broke converting it to float
				# Keep only 2 numbers after first .
				if '.' in stack_tracker:
					dot_position = current_stack.index('.')
					if len(current_stack) >= dot_position + 2:
						current_stack = current_stack[:dot_position + 2]
					else:
						# sometimes 42. is detected, so keep 42
						current_stack = current_stack[:dot_position]
				try:
					stack_tracker[current_pos] = float(current_stack)
				except:
					breakpoint()
			else:
				# We should never be here, if we are it means a real stack of someone not
				# folded has not been detected.
				os.system("echo 'someones stack who has not folded could not be detected'")
				os.system("say 'someones stack who has not folded could not be detected'")
				logger.error(f'ALERT: someones stack who has not folded could not be detected')
				raise Exception

		current_pos += 1  # moving current_pos clockwise starting from my position
		current_pos = current_pos % 7
		if current_pos == 0:
			current_pos = 1

	pot_size = get_pot_size(image_all_stacks, big_blind)
	pot_size = adjust_pot_size(stack_tracker, pot_size)
	return stack_tracker, pot_size, fold_tracker


# Stack_tracker and pot_size and fold_tracker
print(get_stack_sizes_and_pot_size_and_fold_tracker(3, 0.4))
