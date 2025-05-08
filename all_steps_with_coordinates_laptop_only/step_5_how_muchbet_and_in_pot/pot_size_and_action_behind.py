
import os
import logging
from curses.ascii import isdigit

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

		N.B. / (R) CORRECTING POT_SIZE
		See bot_run64_flop scenario5, pot_size was detected as 210 instead of 2.10.
		Big_blind was 0.2.
		Max buy in is 20.

		if pot_size >= 6 X big_blinds X100 (120 in this case) -> divide pot_size by 100.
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

	def total_bet_amount_under_pot(self, big_blind):
		"""
		This function will scan the number below the pot number, and return it.
		(LEFT, UPPER, RIGHT, LOWER)

		N.B. / (R) CORRECTING POT_SIZE - not that below scenario was pot_size being misdetected as way too big but could happen
										 to total_pot_size_incl_bet all the same
		See bot_run64_flop scenario5, pot_size was detected as 210 instead of 2.10.
		Big_blind was 0.2.
		Max buy in is 20.

		if pot_size >= 6 X big_blinds X100 (120 in this case) -> divide pot_size by 100.

		N.B. ADDING LATER NEW APPROACH
		- The above check is redundant with new approach; new approach will detect total_pot_size_incl_bets
		correctly.
		"""
		total_bet_amount_under_pot_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pot_size.png", region=(
			878, 653, 64, 24))
		# total_bet_amount_under_pot_ss.show()
		im = Image.open(f"{sys.path[0]}/photo_dump/pot_size.png")
		new_im = im.resize((109, 45))
		# im.show()
		total_bet_amount_under_pot = pytesseract.image_to_string(new_im, config='--psm 6')

		# misdetected '7.00' with '7A00\n' before

		# LATEST/LATER: new approach
		# See bot_run97 flop scenario2;
		# The digits seem to ALWAYS be detected correctly, so do:
		"""
		If three digits detected, simply add a decimal point after the first one. 
        If four digits detected, add a decimal after first two. 
        If five digits, add decimal after third one! 
        
        This approach works for smaller numbers too, like 0.23 ; 023 then add . between 0 and 2;
        The reason this works is that if number is < 1, then it will lead with a 0, making it at least 2
        digits.
		"""
		try:
			digits_only = ''
			for pot_digit in total_bet_amount_under_pot:
				if pot_digit.isdigit():
					digits_only += pot_digit
			if len(digits_only) == 1:
				return float(digits_only)
			if len(digits_only) == 2:
				return float(digits_only) if '.' not in total_bet_amount_under_pot else float('0.' + digits_only)
			if len(digits_only) == 3:
				return float(digits_only[0] + '.' + digits_only[1:])
			elif len(digits_only) == 4:
				return float(digits_only[0:2] + '.' + digits_only[2:])
			elif len(digits_only) == 5:
				return float(digits_only[0:3] + '.' + digits_only[3:])
			# Add larger numbers later but any larger would be thousands.
			else:
				os.system("echo 'total pot size more than one thousand please look'")
				os.system("say 'total pot size more than one thousand please look'")
				logger.info(f'digits_only looks like {digits_only}')
				raise Exception
		except:
			os.system("echo 'total pot size misdetected please look in logs'")
			os.system("say 'total pot size misdetected please look in logs'")
			logger.info(f'total_pot_size looks like {total_bet_amount_under_pot}')
			raise Exception


# x = PotSizeAndActionBehindMe(1)
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot()}')
# print(f'the pot size is: {x.pot_size(0.6)}')
