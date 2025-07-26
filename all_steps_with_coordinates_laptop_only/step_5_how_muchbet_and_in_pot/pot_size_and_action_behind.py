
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
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot(0.6)}')
