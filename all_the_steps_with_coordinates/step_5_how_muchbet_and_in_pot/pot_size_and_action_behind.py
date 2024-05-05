
import math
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


class PotSizeAndActionBehindMe:

	def __init__(self, my_position, pre_flop=False):
		#  CALL THE BELOW DIRECTLY RATHER THAN THROUGH THIS CLASS!!!! - because you do not want to use an old value!
		self.my_position = my_position
		self.total_bet_amount_under_pot_f = self.total_bet_amount_under_pot()

		"""
		Here is a list of the 'real' functions, all other functions are used to support these:
		self.pot_size
		self.scan_call_button_to_see_bet_amount
		"""

	@staticmethod
	def pot_size(pre_flop=False):
		"""
		This function simply returns the size of the pot; post flop it takes a ss of the pot.
		Pre_flop it will simply sum the action_so_far dictionary values.
		I need to calculate it pre-flop because of the SPR tracker, which uses the pot size to calculate SPR.
		crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).
		"""
		if pre_flop:  # not needed pre_flop, we compare amount on our button to blinds
			return False
		else:
			pot_size = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pot_size.png", region=(933, 625, 70, 30))
			# pot_size.show()

			im = Image.open(f"{sys.path[0]}/photo_dump/pot_size.png")
			# The number in screenshot is small so we enlarge it for better detection
			new_im = im.resize((109, 45))
			# new_im.show()
			pot_size = pytesseract.image_to_string(new_im, config='--psm 6')
			final_pot_size = ''
			for char in pot_size:
				if char.isdigit() or char == '.':
					final_pot_size += char
			try:
				final_pot_size = float(final_pot_size)
				if final_pot_size >= 10:
					print('###############BIG POT ALERT!!###################')
				return final_pot_size
			except:
				print('HITTING A BREAKPOINT!! something went wrong with pot size string to float conversion; check if youre running pre flop there is no pot!')
				pot_size.show()
				breakpoint()

	def scan_call_button_to_see_bet_amount(self, pot_size):
		"""
		This function simply scans my 'call' button at the bottom of the screen, which shows the
		largest bet amount that I need to call to continue the hand or it will show 'Check'.

		(R)!!!
		I had issues reading the number on my call button, so instead of reading I'll assume that opp bet the
		pot if a 'Check' is not detected.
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

	def total_bet_amount_under_pot(self):
		"""
		This function will scan the number below the pot number, and return it.
		"""

		total_bet_amount_under_pot_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pot_size.png", region=(934, 682, 70, 32))
		# total_bet_amount_under_pot_ss.show()
		im = Image.open(f"{sys.path[0]}/photo_dump/pot_size.png")
		new_im = im.resize((109, 45))
		# new_im.show()
		total_bet_amount_under_pot = pytesseract.image_to_string(new_im, config='--psm 6')
		# if '.' not in total_bet_amount_under_pot:
			# SOMETIMES THE FULL STOP ISN'T DETECTED IN THE AMOUNT, SO DO A CHECK IF AMOUNT LOOKS SENSIBLE
			# Determine if we need to add a decimal point
			# I REMOVED LOGIC BELOW- COMPARE IT TO MY STACK, BECAUSE THAT'S THE ONLY STACK I WILL BE DETECTING!

		return float(total_bet_amount_under_pot)

	def how_much_can_i_raise_to(self, guy_to_right_bet_size, pot_size):
		"""
		This function scans the number below the pot amount - this number represents what the total pot is at
		the moment - including all of the bets before me. Whereas the top number represents the pot before any
		betting in the current round.

		This function will scan this bottom number.
		It then determines what amount I can raise to if I wanted to raise, by doing the following calculation:
		1) amount_i_can_raise_to = Amount on my button x 3 + (the total pot amount including current bets - amount on my button button) ;
		2) if Amount on my button = 'Check', then I can just bet the pot of course.

		crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).
		"""
		total_bet_amount = self.total_bet_amount_under_pot_f

		if not guy_to_right_bet_size:
			return pot_size
		else:
			return guy_to_right_bet_size*3 + (total_bet_amount - guy_to_right_bet_size)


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

# print(read_white_text_on_image_my_button_bet_size('',''))



# x = PotSizeAndActionBehindMe(1, fold_tracker, stack_tracker)
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot()}')

# print(f'amount on my button is:{x.scan_call_button_to_see_bet_amount()}')
# print(f'the pot size is: {x.pot_size()}')
