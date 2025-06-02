
import os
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
		# self.total_bet_amount_under_pot_f = self.total_bet_amount_under_pot()

	def pot_size(self, big_blind, pre_flop=False):
		"""
		This function simply returns the size of the pot; post flop it takes a ss of the pot.
		Pre_flop it will simply sum the action_so_far dictionary values.
		I need to calculate it pre-flop because of the SPR tracker, which uses the pot size to calculate SPR.
		crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).

		N.B. The pot size is the number that's higher up; it won't change as people bet on the current street.
		Whereas the number that's just below it is the 'total current bet' and includes the bets/calls currently
		out there.

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		if pre_flop:  # not needed pre_flop, we compare amount on our button to blinds
			return False
		else:
			pot_size = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pot_size.png", region=(
				911, 636, 61, 20))
			# pot_size.show()

			im = Image.open(f"{sys.path[0]}/photo_dump/pot_size.png")
			# The number in screenshot is small so we enlarge it for better detection
			new_im = im.resize((109, 45))
			# new_im.show()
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
				# You cannot set pot_size to total_bet_amount_under_pot;
				# Because I calculate guy_to_right_bet_size = 0 based on comparing pot_size and total_pot_size_incl_bets

				# Could not detect pot_size image, so look if can detect total_bet_amount_under_pot
				return 0


# x = PotSizeAndActionBehindMe(1)
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot()}')
# print(f'the pot size is: {x.pot_size(0.6)}')
