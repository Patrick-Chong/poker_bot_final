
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
		"""
		if pre_flop:  # not needed pre_flop, we compare amount on our button to blinds
			return False
		else:
			pot_size = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pot_size.png", region=(
				882, 602, 60, 23))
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
				if final_pot_size >= big_blind * 18:
					print('###############BIG POT ALERT!!###################')
					logger.info('###############BIG POT ALERT!!###################')
					print(f'pot size is: {final_pot_size}')
					logger.info(f'pot size is: {final_pot_size}')
				return final_pot_size
			except:
				total_bet_amount_under_pot = self.total_bet_amount_under_pot()
				print(f'Issue detecting pot_size so returning total_bet_amount_under_pot, which is {total_bet_amount_under_pot}')
				logger.info(f'Issue detecting pot_size so returning total_bet_amount_under_pot, which is {total_bet_amount_under_pot}')
				return total_bet_amount_under_pot

	def total_bet_amount_under_pot(self):
		"""
		This function will scan the number below the pot number, and return it.
		(LEFT, UPPER, RIGHT, LOWER)
		"""
		total_bet_amount_under_pot_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pot_size.png", region=(
			878, 653, 64, 24))
		# total_bet_amount_under_pot_ss.show()
		im = Image.open(f"{sys.path[0]}/photo_dump/pot_size.png")
		new_im = im.resize((109, 45))
		# im.show()
		total_bet_amount_under_pot = pytesseract.image_to_string(new_im, config='--psm 6')
		# if '.' not in total_bet_amount_under_pot:
			# SOMETIMES THE FULL STOP ISN'T DETECTED IN THE AMOUNT, SO DO A CHECK IF AMOUNT LOOKS SENSIBLE
			# Determine if we need to add a decimal point
			# I REMOVED LOGIC BELOW- COMPARE IT TO MY STACK, BECAUSE THAT'S THE ONLY STACK I WILL BE DETECTING!

		# misdetected '7.00' with '7A00\n' before
		try:
			total_bet_amount_under_pot =float(total_bet_amount_under_pot)
			return total_bet_amount_under_pot
		except:
			digits_in_bet_amount = [dig for dig in total_bet_amount_under_pot if dig.isdigit()]
			if digits_in_bet_amount.count('0') == 2:
				for digit in digits_in_bet_amount:
					if digit != '0':
						return float(digit)
			print(f'total_bet_amount_under_pot misdetected, the misdetect looks like: {digits_in_bet_amount} so setting it to 10000')
			logger.info(f'total_bet_amount_under_pot misdetected, the misdetect looks like: {digits_in_bet_amount} so setting it to 10000')
			return float(10000)  # if I return an extremely high pot amount I will fold most likely unless I have a monster.
								# what ends up happening is that it detects a 3-bet automatically which initially confused me but with logging and print above makes more sense


# x = PotSizeAndActionBehindMe(1)
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot()}')
# print(f'the pot size is: {x.pot_size(0.6)}')
