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


def get_stack_sizes_and_pot_size(my_position, big_blind):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).

	Adding later if misdetected stack of anyone, then set it to the highest one!
	This is the safest thing to do.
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
	pot_size = get_pot_size(image_all_stacks, big_blind)
	return stack_tracker, pot_size

def get_pot_size(image_all_stacks, big_blind):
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
	"""
	pot_size_segment = (317, 155,380, 179)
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

		# See bottom of function comments; correct decimal detection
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

# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# print(get_stack_sizes_and_pot_size(3, 1))
