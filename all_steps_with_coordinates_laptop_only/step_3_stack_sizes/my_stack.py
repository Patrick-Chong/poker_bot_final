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


def get_total_pot_including_bets(image_all_stacks, pot_size):
	"""
		crop_rectangle tuple represents
		(LEFT, UPPER, RIGHT, LOWER).
		"""
	total_pot_size_segment = (303, 236, 380, 268)
	# image_all_stacks.show()
	cropped_im = image_all_stacks.crop(total_pot_size_segment)
	# cropped_im.show()
	# breakpoint()
	cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/total_pot_size.png")
	cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/total_pot_size.png"
	im = Image.open(cropped_im_path)
	new_im = im.resize((110, 45))
	# new_im.show()
	# breakpoint()

	total_pot_size = pytesseract.image_to_string(new_im, config='--psm 6')
	total_pot_size = total_pot_size[:len(total_pot_size) - 1]  # remove \n at the end
	try:
		total_pot_size = float(total_pot_size)
		print(f'total_pot_size looks like {total_pot_size}')
		logger.info(f'total_pot_size looks like {total_pot_size}')
		return total_pot_size
	except:
		print(f'total_pot_size could not be detected, it looks like {total_pot_size}')
		return None
	# try:
	# 	total_pot_size = [char for char in total_pot_size if char.isdigit()]
	# 	final_total_pot_size = ''.join(total_pot_size)  # it is a string here
	# 	if final_total_pot_size:
	# 		if final_total_pot_size[0] == '0' and len(final_total_pot_size) >= 2:
	# 			return float(final_total_pot_size[0] + '.' + final_total_pot_size[1:])
	#
	# 	# TODO: monitor: I am going to assume that decimal place is always detected.
	# 	# If not, then need to think of a way around knowing when it is actually there and when it is not.
	# 	if '.' in pot_size:
	# 		if len(final_total_pot_size) == 3:
	# 			return float(final_total_pot_size[0] + '.' + final_total_pot_size[1:])
	# 		elif len(final_total_pot_size) == 4:
	# 			return float(final_total_pot_size[:2] + '.' + final_total_pot_size[2:])
	# 		elif len(final_total_pot_size) == 5:
	# 			return float(final_total_pot_size[:3] + '.' + final_total_pot_size[3:])
	# 		else:
	# 			print(f'More than 5 digits detected for final_total_pot_size, final_total_pot_size looks like {final_total_pot_size}')
	# 			raise Exception(
	# 				f'More than 5 digits detected for final_total_pot_size, final_total_pot_size looks like {final_total_pot_size}')
	# except:
	# 	final_total_pot_size = None
	# 	print(f'final_total_pot_size could not be detected, it looks like {final_total_pot_size}')
	# 	return final_total_pot_size


def get_stack_sizes_and_pot_size(my_position, big_blind):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).
	"""
	stack_tracker = dict()
	# App coordinates

	big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png", region=(
		565, 448, 800, 982))
	# big_ss.show()

	# Grab stacks from each position in the ss
	image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png")
	# (LEFT, UPPER, RIGHT, LOWER).
	stack_segments = [(300, 940,388, 964),
					  (16, 641,108, 671),
					  (54, 242,150, 275),
					  (306, 18,382, 40),
					  (549, 242,622, 275),
					  (582, 641,675, 671),
					  ]
	current_pos = my_position
	for pos, stack_position in enumerate(stack_segments, 1):
		# if pos == 4:
		# start with my stack and go round clockwise
		cropped_im = image_all_stacks.crop(stack_position)
		# cropped_im.show()
		# breakpoint()
		cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
		cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
		new_im = Image.open(cropped_im_path)
		current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
		# breakpoint()
		# Usually current_stack looks like 10.01/n, and the /n is the last char and counts as one char.
		if current_stack:
			current_stack = current_stack[:len(current_stack)-1]
		else:
			current_stack = 0
		# start by filling in my stack, for first loop where pos=1
		stack_tracker[current_pos] = current_stack
		current_pos += 1  # moving current_pos clockwise starting from my position
		current_pos = current_pos % 7

		# To adjust for the fact that modulo has 0 but my positions start from 1
		if current_pos == 0:
			current_pos = 1

	valid_numbers_and_decimals = '1234567890.'
	# Cleaning up the stack sizes, they will be floats after the clean
	for key in stack_tracker:
		if not all([num in valid_numbers_and_decimals for num in stack_tracker[key]]):
			# seat is empty, so set stack to 0
			stack_tracker[key] = 0
			continue
		stack = stack_tracker.get(key)
		hand = ''
		for num in stack:
			if num == '.' or num == '':
				# this is if someone has gone all in, their stack will be 0.
				pass
			else:
				try:
					int(num)
					hand = hand + num
				except:
					pass

		# If no decimals detected in someone's stack then it is a whole number
		hand = hand[:len(hand)-2] + '.' + hand[len(hand)-2:] if '.' in stack else hand

		try:
			stack_tracker[key] = float(hand)
		except:
			try:
				# REMINDER: WHEN THIS SCRIPT IS RUN IN ISOLATION, I.E. NOT PART OF THE BOT the below will set every stack
				# that cannot be detected (i.e. an empty seat) it will set it to the value of an existing stack that is
				# in the hand.
				# But when running real thing - we consider people who have folded and set their stack to 0.

				# N.B. sometimes for some reason the below breaks with: - ValueError: could not convert string to float: 'KYA}\n'
				# SO I AM ADDING SOMETHING NEW BELOW: WHICH IS TO TRY DETECT IT A SECOND TIME!
				stack_tracker[key] = float(stack_tracker[my_position])
			except:
				# TRY detecting my hand one more time
				# my stack
				stack1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack1.png", region=(
					875, 1383, 77, 30))
				im = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack1.png")
				new_im = im.resize((100, 45))
				current_stack = pytesseract.image_to_string(new_im, config='--psm 6')

				stack_tracker[key] = current_stack
				try:
					stack_tracker[key] = float(stack_tracker[my_position])
				except:
					logger.info(f'tried detecting my stack twice, but it does not work, detected as {current_stack}')
					# raise Exception
	pot_size = get_pot_size(image_all_stacks)
	return stack_tracker, pot_size

def get_pot_size(image_all_stacks):
	"""
	This function simply returns the size of the pot; post flop it takes a ss of the pot.
	Pre_flop it will simply sum the action_so_far dictionary values.
	I need to calculate it pre-flop because of the SPR tracker, which uses the pot size to calculate SPR.
	crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).

	N.B. The pot size is the number that's higher up; it won't change as people bet on the current street.
	Whereas the number that's just below it is the 'total current bet' and includes the bets/calls currently
	out there.

	N.B. / (R) CORRECTING POT_SIZE
	See bot_run64_flop scenario5, pot_size was detected as 210 instead of 2.10.
	Big_blind was 0.2.
	Max buy in is 20.

	if pot_size >= 6 X big_blinds X100 (120 in this case) -> divide pot_size by 100.

	(LEFT, UPPER, RIGHT, LOWER).
	"""
	pot_size_segment = (305, 186,380, 211)

	# image_all_stacks.show()
	cropped_im = image_all_stacks.crop(pot_size_segment)
	# cropped_im.show()
	# breakpoint()
	cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/pot_size.png")
	cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/pot_size.png"
	im = Image.open(cropped_im_path)
	new_im = im.resize((140, 45))
	# new_im.show()
	# breakpoint()

	pot_size = pytesseract.image_to_string(new_im, config='--psm 6')
	pot_size = pot_size[:len(pot_size)-1]  # remove \n at the end

	final_pot_size = [char for char in pot_size if char.isdigit()]
	final_pot_size = ''.join(final_pot_size)  # it is a string here
	if final_pot_size:
		if final_pot_size[0] == '0' and len(final_pot_size) >= 2:
			return float(final_pot_size[0] + '.' + final_pot_size[1:])

	# TODO: monitor: I am going to assume that decimal place is always detected.
	# If not, then need to think of a way around knowing when it is actually there and when it is not.
	if '.' in pot_size:
		if len(final_pot_size) == 3:
			return float(final_pot_size[0] + '.' + final_pot_size[1:])
		elif len(final_pot_size) == 4:
			return float(final_pot_size[:2] + '.' + final_pot_size[2:])
		elif len(final_pot_size) == 5:
			return float(final_pot_size[:3] + '.' + final_pot_size[3:])
		else:
			raise Exception(
				f'More than 5 digits detected for final_pot_size, final_pot_size looks like {final_pot_size}')
	else:
		return float(final_pot_size)


def adjust_pot_size(stack_tracker, pot_size):
	"""Often the '.' is missed when detecting pot size, so compare it against stacks - it shoukd never be
	more than any stack, and if it is, check if it is bigger than 10x a few of the stacks, if so
	then divide it by 100."""
	pot_bigger_than_stack_count = any([stack for stack in stack_tracker if pot_size > stack * 10])
	if pot_bigger_than_stack_count:
		return pot_size / 100
	else:
		return pot_size


def back_up_stack_detection(stack_tracker, current_pos, fold_tracker, my_position):
	back_up_stacks = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss_back_up.png"
	image_all_stacks = Image.open(back_up_stacks)
	stack_segments = [(285, 993, 390, 1026),
					  (0, 690, 93, 721),
					  (47, 283, 143, 308),
					  (299, 40, 382, 69),
					  (546, 283, 630, 309),
					  (584, 690, 689, 721),
					  ]
	first_run_stacks = []
	for pos, stack_position in enumerate(stack_segments, 1):
		# if pos == 1:
		# start with my stack and go round clockwise
		cropped_im = image_all_stacks.crop(stack_position)
		# cropped_im.show()

		cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
		cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
		im = Image.open(cropped_im_path)
		new_im = im.resize((140, 45))
		current_stack = pytesseract.image_to_string(new_im, config='--psm 6')

		if current_stack:
			current_stack = current_stack[:len(current_stack) - 1]
		else:
			current_stack = ''
		first_run_stacks.append(current_stack)

	current_pos = my_position
	for current_stack in first_run_stacks:
		fold_tracker_pos = current_pos
		if fold_tracker[fold_tracker_pos]:  # N.B. because of indexing, fold_tracker's pos is one behind
			stack_tracker[current_pos] = 0
		else:
			if current_stack:
				# Edge case, people with 0 in stack because they've gone all in seems to be detected as (@) always
				if ('@' in current_stack) or (('(' and ')') in current_stack):
					stack_tracker[current_pos] = 0
				else:
					print(f'current_stack first time on street: {current_stack}')

					current_stack = screenshot_to_float(current_stack)
					try:
						stack_tracker[current_pos] = float(current_stack)
					except:
						print(f'tried detecting stack in pos {current_pos} looks like {current_stack} twice but failed, setting it to 0')
						logger.info(f'tried detecting stack in pos {current_pos} looks like {current_stack} twice but failed, setting it to 0')
						raise Exception(f'tried detecting stack in position {current_pos} twice, it looks like this the second time {current_stack}')
			else:
				# Note that I set stacks = '' in app.py if an empty is found; i.e. empty seat for example
				# So set the stack to 0 here
				stack_tracker[current_pos] = 0
		current_pos += 1  # moving current_pos clockwise starting from my position (as this is how the screenshot collects stacks!)
		current_pos = current_pos % 7
		if current_pos == 0:
			current_pos = 1

	return stack_tracker


def screenshot_to_float(current_stack):
	"""Code below was in the main get_stack_sizes_and_pot_size_and_fold_tracker
	function, but moving it out to make things clearer."""

	# Very often a weird char is detected in stack, but the numbers are all correct,
	# so what I'll do is keep all the numbers and remove everything else, and
	# if 4-digit number I'll place decimal in the middle.
	# if 5-digit number, I'll place it after the third number: 543.21
	temp_stack = ''
	for potential_num in current_stack:
		if potential_num.isdigit():
			temp_stack += potential_num
		if potential_num == '.':
			if '.' not in temp_stack:  # just add one, sometimes two detected
				temp_stack += potential_num

	if '.' not in temp_stack:
		if len(temp_stack) == 1:
			# Initial worry with 1 or 2 char is that 87 is actually 0.87, however
			# then it will usually detect 087, so no worries here :)
			current_stack = temp_stack
		if len(temp_stack) == 2:
			current_stack = temp_stack
		if len(temp_stack) == 3:
			current_stack = temp_stack[:1] + '.' + temp_stack[1:]
		if len(temp_stack) == 4:
			current_stack = temp_stack[:2] + '.' + temp_stack[2:]
		elif len(temp_stack) == 5:
			current_stack = temp_stack[:3] + '.' + temp_stack[3:]

	# As per comment above, we know 86 vs. 0.86 if 0 is leading digit
	if temp_stack:
		if temp_stack[0] == 0:
			current_stack = temp_stack[0] + '.' + temp_stack[1:3]
	if '.' in current_stack:
		decimal_index = current_stack.index('.')
		current_stack = current_stack[:decimal_index + 2]
	return current_stack


def get_stack_sizes_and_pot_size_and_fold_tracker(my_position, first_run_stacks=None,
												  first_time_on_street=False):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).

	first_run_stacks will hold the stacks if it was run the first time we are on a street,
	and is being passed into this function, or will be empty and we fill it when it is my
	turn to act.

	As a reminder, everytime you use pytesseract to read numbers from image, it will add a /n to the end of the string.
	"""
	fold_tracker = detect_if_cards_in_hand(my_position)
	stack_tracker = dict()

	# When first_run_stacks is passed into this function, it looks like;
	# first_run_stacks = ['88.54', '27.66', '69.55', '68.99', '37.24', '27.50']

	# We ENTER HERE IF it is MY TURN TO ACT and we grab stacks, NNNOOOTTT when it is first time we are on street
	if not first_run_stacks:
		first_run_stacks = []
		image_all_stacks = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
						region=(600, 448, 810, 1030))
		# image_all_stacks.show()
		# breakpoint()
		# (LEFT, UPPER, RIGHT, LOWER).
		# TODO: 4.84 was 484, but after adjusting it detected '.'
		stack_segments = [(285, 993, 390, 1026),
						  (0, 690, 93, 721),
						  (47, 283, 143, 308),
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
			# new_im.show()
			current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
			current_stack = current_stack[:len(current_stack) - 1]
			first_run_stacks.append(current_stack)
		print(f'first_run_stacks from MY TURN TO ACT looks like:\n'
			  f'{first_run_stacks}')
		logger.info(f'first_run_stacks from MY TURN TO ACT looks like:\n'
			  		f'{first_run_stacks}')
	else:
		# N.B. printing below because I couldn't figure out why
		# stack_tracker_start_of_street looks like: {1: 310.6, 2: 115.5, 3: 143.2, 4: 120.4, 5: 150.8}
		# Wasn't filling ALL THE POSITIONS, position 6 in the above example
		print(f'first_run_stacks from FIRST TIME ON STREET looks like:\n'
			  f'{first_run_stacks}')
		logger.info(f'first_run_stacks from FIRST TIME ON STREET looks like:\n'
			  f'{first_run_stacks}')

	# first_run_stacks is a list where I append each stack starting from mind going clockwise
	current_pos = my_position
	for current_stack in first_run_stacks:
		# fold_tracker has pos 1 to 6, but first_run_stacks worth with indexes, so the adjustment is;
		# fold_tracker_pos = current_pos + 1 if current_pos < 6 else 1
		if fold_tracker[current_pos]:
			stack_tracker[current_pos] = 0
		else:
			if current_stack:
				one_to_nine_string_and_dec = '1234567890.'
				# Edge case, people with 0 in stack because they've gone all in seems to be detected as (@) always
				if ('@' in current_stack) or (('(' and ')') in current_stack) or (not current_stack):
					stack_tracker[current_pos] = 0
				# sometimes it detects extra stuff like '_99.92&'
				elif not all([char in one_to_nine_string_and_dec for char in current_stack]) and any([char in one_to_nine_string_and_dec for char in current_stack]):
					current_stack = [char for char in current_stack if char in one_to_nine_string_and_dec]
					current_stack = ''.join(current_stack)
					stack_tracker[current_pos] = float(current_stack)
				else:
					print(f'current_stack of non-folded player in pos {current_pos} is: {current_stack}')
					logger.info(f'current_stack of non-folded player in pos {current_pos} is: {current_stack}')

					current_stack = screenshot_to_float(current_stack)

					try:
						stack_tracker[current_pos] = float(current_stack)
					except:
						# Try detecting stacks a second time
						print(f'stack in pos {current_pos} could not be detected, looks like {current_stack},'
							  f'trying to detect it a second time')
						logger.info(f'stack in pos {current_pos} could not be detected, looks like {current_stack},'
									f'trying to detect it a second time')

						# Below we try to detect all the stacks again, so after finished if it worked, break out of the for loop we are in
						stack_tracker = back_up_stack_detection(stack_tracker, current_pos, fold_tracker, my_position)
						break
			else:
				stack_tracker[current_pos] = 0

		current_pos += 1  # moving current_pos clockwise starting from my position (as this is how the screenshot collects stacks!)
		current_pos = current_pos % 7
		if current_pos == 0:
			current_pos = 1

	if not first_time_on_street:
		pot_size = get_pot_size(image_all_stacks)
		pot_size = adjust_pot_size(stack_tracker, pot_size)
		total_pot_incl_bets = get_total_pot_including_bets(image_all_stacks, pot_size)
		print(f'total_pot_incl_bets looks like {total_pot_incl_bets}')
		logger.info(f'total_pot_incl_bets looks like {total_pot_incl_bets}')
		# V IMP NOTE: I am distinguishing between False and None; False means tot_pot was detected and is not the same as pot_size, but None means tot_pot was not detected.
		if total_pot_incl_bets:  # means total_pot_incl_bets was detected okay
			is_pot_size_same_as_total_pot_size = total_pot_incl_bets == pot_size
		else:
			is_pot_size_same_as_total_pot_size = None
	else:
		# If first time on street, I am running this detection before anyone has acted, so can set pot_size and total_pot_size the
		# same as it shouldn't be used for anything
		is_pot_size_same_as_total_pot_size = True
		pot_size = None
		total_pot_incl_bets = None
	return stack_tracker, pot_size, fold_tracker, is_pot_size_same_as_total_pot_size, total_pot_incl_bets


# Stack_tracker and pot_size and fold_tracker
# print(get_stack_sizes_and_pot_size_and_fold_tracker(5, 0.4))


######  Test to get stack detection right #######

# def fill_my_hand_rating_on_flop_turn_river(streets_completed):
#     """
#     Fill my hand rating before it is my turn to act - I only need to know what is on the flop, turn or river
#     to fill this in. So it doesn't need to be my turn to act to run this!
#     """
#     street_we_are_on = determine_on_what_street()
#     streets_completed[street_we_are_on] = True
#
#     return streets_completed
#
# from all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river import determine_on_what_street
# from all_steps_with_coordinates_laptop_only.step_1_my_button.my_button import take_ss_and_determine_position
# from all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act import is_it_my_turn_to_act
# from all_steps_with_coordinates_laptop_only.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live
# import time
#
# streets_completed = dict()
# street_to_num_mapper = {'first_run': -1, 'pre_flop_play': 0, 'on_flop': 1, 'on_turn': 2, 'on_river': 3}
# while True:
# 	if check_if_my_cards_are_live():
# 		# For each hand, we are inside this while loop
# 		action = None
# 		street_we_are_on = determine_on_what_street()
# 		while street_we_are_on not in ('on_flop', 'on_turn', 'on_river'):
# 			street_we_are_on = determine_on_what_street()
# 			time.sleep(0.5)
#
# 		# latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])
#
# 		# We run through here if it is our first time on this street
# 		if not streets_completed.get(street_we_are_on):
#
# 			# HERE IS WHERE YOU NEED TO TAKE SS OF STACKS AND OTHER STUFF
# 			# Detect pot_size when we are first time on a street.
# 			# Start by generating the static information; run all the coordinates scripts
# 			first_street_stacks = []
# 			big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
# 										  region=(600, 448, 810, 1030))
# 			# big_ss.show()
# 			# breakpoint()
# 			# (LEFT, UPPER, RIGHT, LOWER).
# 			stack_segments = [(285, 993, 390, 1026),
# 							  (0, 690, 93, 721),
# 							  (47, 283, 143, 309),
# 							  (299, 40, 382, 70),
# 							  (546, 283, 630, 309),
# 							  (584, 690, 689, 721),
# 							  ]
# 			image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png")
# 			for pos, stack_position in enumerate(stack_segments, 1):
# 				# if pos == 1:
# 				# start with my stack and go round clockwise
# 				cropped_im = image_all_stacks.crop(stack_position)
# 				# cropped_im.show()
#
# 				cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
# 				cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
# 				im = Image.open(cropped_im_path)
# 				new_im = im.resize((140, 45))
# 				current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
#
# 				# breakpoint()
# 				# Usually current_stack looks like 10.01/n, and the /n is the last char and counts as one char.
# 				if current_stack:
# 					current_stack = current_stack[:len(current_stack) - 1]
# 				else:
# 					# Need to fill each place in current stack with something because I rely on it
# 					# when filling in the stacks of each player later
# 					current_stack = ''
# 				first_street_stacks.append(current_stack)
# 			stack_tracker_start_of_street, pot_size, fold_tracker, is_pot_size_same_as_total_pot_size = get_stack_sizes_and_pot_size_and_fold_tracker(
# 				1, 3, first_run_stacks=first_street_stacks, first_time_on_street=True)
# 			for stack in stack_tracker_start_of_street:
# 				print(f'stack {stack} in stack_tracker_start_of_street looks like {stack_tracker_start_of_street[stack]}')
#
# 			streets_completed =	fill_my_hand_rating_on_flop_turn_river(streets_completed)
#
# 		if streets_completed.get(street_we_are_on):
# 			while streets_completed[street_we_are_on]:
#
# 				if is_it_my_turn_to_act():
# 					my_position = take_ss_and_determine_position()
# 					# We are on the next street
# 					street_we_are_on = determine_on_what_street()
# 					# if street_to_num_mapper[street_we_are_on] > latest_street:
# 					# 	print('moving on to next street')
# 					# 	break
#
# 					stack_tracker_my_turn_on_flop, pot_size, fold_tracker, is_pot_size_same_as_total_pot_size = get_stack_sizes_and_pot_size_and_fold_tracker(my_position, 1)
#
# 					print(f'\npot_size = {pot_size} '
# 						  f'\nis_pot_size_same_as_total_pot_size = {is_pot_size_same_as_total_pot_size} '
# 						  f'\nfold_tracker = {fold_tracker}')
# 					for pos in stack_tracker_my_turn_on_flop:
# 						print(f'\npos {pos} stack_tracker_my_turn_on_flop has stack_size {stack_tracker_my_turn_on_flop[pos]}')
#
# 	else:
# 		time.sleep(2)