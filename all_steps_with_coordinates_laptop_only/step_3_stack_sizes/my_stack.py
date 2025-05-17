import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image
import pytesseract
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


def get_stack_sizes(my_position, fold_tracker, pot_size):
	"""
	crop_rectangle tuple represents
	(LEFT, UPPER, RIGHT, LOWER).

	Adding later if misdetected stack of anyone, then set it to the highest one!
	This is the safest thing to do.
	"""
	stack_tracker = dict()
	# App coordinates

	# my stack
	stack1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack1.png", region=(
		875, 1383, 77, 30))
	# guy to my left
	stack2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack2.png", region=(
		590, 1090, 75, 29))
	# guy two to my left
	stack3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack3.png", region=(
		636, 692, 70, 29))  # to do
	# guy top of screen
	# two ss for guy top of screen as detection fails only on this seat, sometimes
	stack4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack4.png", region=(
		878, 464, 67, 24))
	# top of screen + 1
	stack5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack5.png", region=(
		1118, 696, 65, 23))
	# top of screen + 2
	stack6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack6.png", region=(
		1160, 1092, 75, 26))

	# stack1.show()
	# stack2.show()
	# stack3.show()
	# stack4.show()
	# stack5.show()
	# stack6.show()

	current_position = my_position
	for i in range(1, 7):
		# stack1 will always be my stack.
		im = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{i}.png")
		new_im = im.resize((100, 45))
		# new_im.show()
		current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
		stack_tracker[current_position] = current_stack
		current_position = (current_position + 1) % 7

		# To adjust for the fact that modulo has 0 but my positions start from 1
		if current_position == 0: 
			current_position = 1

	# Cleaning up the stack sizes, they will be floats after the clean
	for key in stack_tracker:
		if fold_tracker[key]:  # they have folded or seat is empty
			if key == my_position:
				pass
			else:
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
				stack_tracker[current_position] = current_stack
				try:
					stack_tracker[key] = float(stack_tracker[my_position])
				except:
					logger.info(f'tried detecting my stack twice, but it does not work, detected as {current_stack}')
					raise Exception

	# bot_run113_flop_scenario2 it detected my stack as 0, consequently detecting my SPR as 0, and betting when it should not
	# I set myself as never folded, so my stack should never be 0, unless I am all in, but then we would not be here
	if stack_tracker[my_position] == 0:
		logger.info('my stack detected as 0, should not continue, raising exception')
		stack1.show()
		raise Exception
	return stack_tracker


# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# print(get_stack_sizes(3, {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 6))
