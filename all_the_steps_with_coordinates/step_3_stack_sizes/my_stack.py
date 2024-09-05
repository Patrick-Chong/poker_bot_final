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
		hand = hand[:len(hand)-2] + '.' + hand[len(hand)-2:]
		try:
			stack_tracker[key] = float(hand)
		except:
			# Note that WHEN WE RUN THIS SCRIPT IN ISOLATION, I.E. NOT PART OF THE BOT the below will set every stack
			# that cannot be detected (i.e. an empty seat) it will set it to the value of an existing stack that is in the hand.
			# But when running real thing - we consider people who have folded and set their stack to 0.
			print(f'something went wrong converting a stack: {hand} to float, it is positions {key} stack causing the issue')
			print(f'So I am setting the stack size of position {key} to the same as my own stack size')
			temp_stack = 0
			for pos in stack_tracker:
				curr_stack = stack_tracker.get(pos)
				if isinstance(curr_stack, float) and curr_stack > 0:
					temp_stack = stack_tracker[pos]
					break
			stack_tracker[key] = temp_stack

	# Calculate my SPR
	my_SPR = stack_tracker[my_position] / pot_size

	return stack_tracker, my_SPR


# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# print(9999(4, {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}))
