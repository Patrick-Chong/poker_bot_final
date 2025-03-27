import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image
import pytesseract
import pyautogui
import time
import os
from pytesseract import pytesseract
logging.basicConfig(filename='../../test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


class TheFlop:

	def __init__(self):
		self.flop1, self.flop2, misdetected_board = self.organise_flop()

	def organise_flop(self):
		"""
		flop_nums = [[13, 2, 6], [14, 12, 8]]
		flop_suits = [['H', 'H', 'C'], ['D', 'D', 'C']]

		we are returning:
		flop1 = [[13, 'H'], [6, 'C'], [2, 'H']]
		flop2 = [[14, 'D'], [12, 'D'], [8, 'C']]
		"""
		flop1, flop2, misdetected_flop_num = TheFlop.detect_flop_nums_and_suit()
		if not misdetected_flop_num:
			flop1 = list(map(list, sorted(flop1, key=lambda x: x[0], reverse=True)))  # Sorting from largest to smallest, hence reverse=True
			flop2 = list(map(list,sorted(flop2, key=lambda x: x[0], reverse=True)))  # Sorting from largest to smallest, hence reverse=True
		print(f'flop1 looks like: {flop1} and flop2 looks like: {flop2}')
		logger.info(f'flop1 looks like: {flop1} and flop2 looks like: {flop2}')
		return flop1, flop2, misdetected_flop_num

	@staticmethod
	def number_corrector(num_list_or_turn_or_river_num, flop2_suit=None):
		"""
		Sometimes the number recogniser reads the number slightly wrong and takes it as a letter.
		I'll map some of the common examples here so that we can correct it, and add to it as I run it on
		many different scenarios.

		N.B. The 7 of Diamonds on the third card ALWAYS gets misdetected - it is the only card that I've
		noticed gets misdetected in all the bot_runs, so just hard-code it, if it is the third card on flop2.
		"""
		misdetected_board = False
		valid_nums = {'1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'}
		corrector = {'T': '7', '1': '10', 'v': '7', 'g': '9', 'c': '9', 'S': '6', 'f': '9', 'a': '7', '&': '8',
					 'i': '6', 'Ty': '7', 're':'7', 'v4':'7', 'V4':'7', 've':'7', 'if':'7'}
		# flop
		if isinstance(num_list_or_turn_or_river_num, list):
			for pos, i in enumerate(num_list_or_turn_or_river_num):
				if i not in valid_nums:
					if i in corrector:
						num_list_or_turn_or_river_num[pos] = corrector[i]
					else:
						if i not in valid_nums:
							# edge case; third card on flop2 7 of Diamonds is always misdected, so hard-code it
							if pos == 2 and flop2_suit:
								if flop2_suit[2] == 'D':
									num_list_or_turn_or_river_num[pos] = '7'
							else:
								misdetected_board = True
								return num_list_or_turn_or_river_num, misdetected_board
		# turn and river card
		else:
			if num_list_or_turn_or_river_num in corrector:
				num_list_or_turn_or_river_num = corrector[num_list_or_turn_or_river_num]
			elif num_list_or_turn_or_river_num not in valid_nums:
				misdetected_board = True
		return num_list_or_turn_or_river_num, misdetected_board

	@staticmethod
	def convert_j_q_k_a(num_list_or_turn_or_river_card):
		"""
		I will catch any misdetection in this function, for the flop, turn and river.

		N.B. I cannot raise an Exception or just try/except because this breaks the flow of the code.
		"""
		j_q_k_a_converter = {'J': '11', 'Q': '12', 'K': '13', 'A': '14'}
		all_acceptable_nums = ['2', '3', '4', '5', '6', '7', '8', '9', '10']
		misdetected_card = False

		# We go into this if statement if we are on the flop
		if isinstance(num_list_or_turn_or_river_card, list):
			for pos, i in enumerate(num_list_or_turn_or_river_card):
				if i in j_q_k_a_converter:
					num_list_or_turn_or_river_card[pos] = j_q_k_a_converter.get(i)
				elif i in all_acceptable_nums:
					pass
				else:
					misdetected_card = True
		# We are in this else statement if we are on the turn
		else:
			if num_list_or_turn_or_river_card in j_q_k_a_converter:
				num_list_or_turn_or_river_card = j_q_k_a_converter.get(num_list_or_turn_or_river_card)
			elif num_list_or_turn_or_river_card in all_acceptable_nums:
				pass
			else:
				misdetected_card = True

		return num_list_or_turn_or_river_card, misdetected_card

	@staticmethod
	def determine_suit_clubs_hearts_diamonds(cropped_im_path):
		image = Image.open(cropped_im_path, "r")
		pixels = list(image.getdata())
		r_pixels = []
		g_pixels = []
		b_pixels = []
		for pixel in pixels:
			r, g, b, c = pixel
			if r > 180 or r == 0:
				continue
			elif g > 180 or g == 0:
				continue
			elif b > 180 or b == 0:
				continue
			else: 
				r_pixels.append(r)
				g_pixels.append(g)
				b_pixels.append(b)

		r_average = sum(r_pixels) / len(r_pixels)
		g_average = sum(g_pixels) / len(g_pixels)
		b_average = sum(b_pixels) / len(b_pixels)

		if r_average > g_average and r_average > b_average:
			return 'H'
		elif g_average > r_average and g_average > b_average:
			return 'C'
		elif b_average > r_average and b_average > g_average:
			return 'D'
		else:
			print('misdetected hand')
			logger.info('misdetected')

	@staticmethod
	def determine_black_spades(cropped_im_path):
		image = Image.open(cropped_im_path, "r")
		pixels = list(image.getdata())
		differences = []

		for pixel in pixels: 
			current_h_a_d = 0
			r, g, b, c = pixel
			current_h_a_d += abs(r - g)
			current_h_a_d += abs(g - b)
			differences.append(current_h_a_d)
		differences = list(filter(lambda x: (x > 60), differences))

		# Not a black suit
		if len(differences) > 150: 
			return TheFlop.determine_suit_clubs_hearts_diamonds(cropped_im_path)
		else: 
			return 'S'

	@staticmethod
	def detect_flop_nums_and_suit():
		# (R)!!!! NOTE THAT FOR NUMBER OF LETTER DETECTION, THE MORE YOU CENTRALISE!! THE CARD THE BETTER IT DETECTS!
		# IT'S NOT ABOUT ENLARGING THE IMAGE, IT'S ABOUT MAKING IT MORE CENTAL, SO IF IT LOOKS TOO FAR TO THE LEFT, THE EXTEND THE 
		# IMAGE LEFT A BIT SO THAT THE NUMBER ITSELF IS MORE IN THE CENTER OF THE OVERALL IMAGE!
		# (LEFT, UPPER, RIGHT, LOWER)

		flop1_num = []
		flop1_suit = []
		flop2_num = []
		flop2_suit = []

		# REAL APP COORDINATES
		pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop1.png", region=(
			686, 740, 233, 33))
		pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop2.png", region=(
			692, 858, 233, 27))
		image_of_flop1_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop1.png")
		image_of_flop2_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop2.png")
		# image_of_flop1_cards.show()
		# image_of_flop2_cards.show()

		# Get the three individual nums and suits from the TWO separate flop cards
		crop_coordinates_of_flop1_cards = [(0, 0, 28, 70), (94, 3, 120, 67), (187, 3, 216, 65)]
		crop_coordinates_of_flop2_cards = [(0, 1, 29, 44), (92, 0, 120, 44), (183, 1, 210, 54)]
		two_flop_coordinates = [crop_coordinates_of_flop1_cards, crop_coordinates_of_flop2_cards]
		for pos, curr_flop in enumerate(two_flop_coordinates):
			for flop_coord in curr_flop:
				if pos == 0:  # flop1
					cropped_im = image_of_flop1_cards.crop(flop_coord)
					cropped_im.save(f"{sys.path[0]}/photo_dump/flop1_card.png")
					cropped_im_path = f"{sys.path[0]}/photo_dump/flop1_card.png"
					new_im = Image.open(cropped_im_path)
					# new_im.show()
					current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
					flop1_num.append(current_num)
					# get suit of the card
					flop1_suit.append(TheFlop.determine_black_spades(cropped_im_path))
				elif pos == 1:  # flop2
					cropped_im = image_of_flop2_cards.crop(flop_coord)
					cropped_im.save(f"{sys.path[0]}/photo_dump/flop2_card.png")
					cropped_im_path = f"{sys.path[0]}/photo_dump/flop2_card.png"
					new_im = Image.open(cropped_im_path)
					# new_im.show()
					current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
					flop2_num.append(current_num)
					# get suit of the card
					flop2_suit.append(TheFlop.determine_black_spades(cropped_im_path))

		flop1_num = [i[:len(i)-1] for i in flop1_num]  # screenshot has additional chars, so only choose the number
		flop1_num, misdetected_flop = TheFlop.number_corrector(flop1_num)
		if misdetected_flop:
			return 'flop1_num_misdetected', flop1_num, True

		for pos, num in enumerate(flop1_num):
			if len(num) != 1 and num != '10':
				print('################  ALERT   #######################')
				print(f'###### num misdetected in flop1_nums position {pos}, FOLDING AND MOVING TO NEXT HAND ##########')
				print('Saving picsture of cards to misdetected_Cards directory')
				logger.info(f'###### num misdetected in flop1_nums position {pos}, FOLDING AND MOVING TO NEXT HAND ##########')
				# os.rename(f"{sys.path[0]}/photo_dump/flop1_card.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards/flop1_card.png')
				return 'flop1_num_misdetected', 'flop1_num_misdetected', True

		flop2_num = [i[:len(i)-1] for i in flop2_num]  # screenshot has additional chars, so only choose the number
		flop2_num, misdetected_flop = TheFlop.number_corrector(flop2_num, flop2_suit)
		if misdetected_flop:
			return 'flop2_num_misdetected', flop2_num, True

		for pos, num in enumerate(flop2_num):
			if len(num) != 1 and num != '10':
				print('################  ALERT   #######################')
				print(f'###### num misdetected in flop2_nums position {pos}, FOLDING AND MOVING TO NEXT HAND ##########')
				print('Saving picsture of cards to misdetected_Cards directory')
				logger.info(f'###### num misdetected in flop2_nums position {pos}, FOLDING AND MOVING TO NEXT HAND ##########')
				# it breaks when I save it; because the latter is a directory; if I change it to a file the latter it will
				# just replace the current file that is saved with that name- too much headache. I'll capture
				# the misdetects in the video recording
				# os.rename(f"{sys.path[0]}/photo_dump/flop2_card.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards/flop2_card.png')
				return 'flop2_num_misdetected', flop2_num, True

		# converting J Q K A to -> 11, 12, 13, 14 ; it also turns all the values into an integer
		flop1_num, misdetected_num_on_flop1 = TheFlop.convert_j_q_k_a(flop1_num)
		flop2_num, misdetected_num_on_flop2 = TheFlop.convert_j_q_k_a(flop2_num)

		flop1_num = list(map(int, flop1_num))
		flop2_num = list(map(int, flop2_num))

		flop1 = zip(flop1_num, flop1_suit)
		flop2 = zip(flop2_num, flop2_suit)

		# misdetected card, save image of board to misdetected_hand and raise Exception so we fold our current hand
		if misdetected_num_on_flop1:
			print('################  ALERT   #######################')
			print(f'misdetected a card on flop1, flop1 looks like: {flop1_num}, saving flop image to misdetected_cards')
			logger.info(f'misdetected a card on flop1, flop1 looks like: {flop1_num}')
			# os.rename(f"{sys.path[0]}/photo_dump/flop1_card.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards')

		if misdetected_num_on_flop2:
			print('################  ALERT   #######################')
			print(f'misdetected a card on flop2, flop2 looks like: {flop2_num}, saving flop image to misdetected_cards')
			logger.info(f'misdetected a card on flop2, flop2 looks like: {flop2_num}')
			# os.rename(f"{sys.path[0]}/photo_dump/flop2_card.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards')
		misdetected_flop_card = True if (misdetected_num_on_flop1 or misdetected_num_on_flop2) else False

		return flop1, flop2, misdetected_flop_card


class TheTurn(TheFlop):

	def __init__(self):
		TheFlop.__init__(self)
		self.turn1, self.turn2, misdetected_board = self.organise_turn()

	def detect_turn_nums_and_suit(self):
		"""
		This function will simply take a picture of the two turn cards, and return them in
		two lists, so that they can be easily added to self.flop.

		Detects perfectly, only thing it misreads is the 7 (that is non-black)

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		turn1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn1.png", region=(
			967, 742, 27, 32))
		turn2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn2.png", region=(
			967, 858, 26, 30))
		turn1_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn1.png"
		turn2_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn2.png"
		# turn1_image.show()
		# turn2_image.show()

		# turn card num and suit detection
		turn1_string = pytesseract.image_to_string(turn1_image_path, config='--psm 6')
		turn2_string = pytesseract.image_to_string(turn2_image_path, config='--psm 6')

		try:
			# here it looks like '6\n' or '10\n'
			if turn1_string[:2] == '10':
				turn1_num = '10'
			else:
				turn1_num = turn1_string[0]
			if turn2_string[:2] == '10':
				turn2_num = '10'
			else:
				turn2_num = turn2_string[0]
		except:
			# to block against when someone is all in before river and the cards just run out; the above breaks
			# so instead just 'fold' the current hand - nothing will happen because someone is all in
			return 'filler', 'filler', True

		# get suit of the card
		turn1_suit = TheFlop.determine_black_spades(turn1_image_path)
		turn2_suit = TheFlop.determine_black_spades(turn2_image_path)

		# common number recognition problems, try correct
		turn1_num, misdetected_turn_num1 = TheFlop.number_corrector(turn1_num)
		turn2_num, misdetected_turn_num2 = TheFlop.number_corrector(turn2_num)
		if misdetected_turn_num1 or misdetected_turn_num2:
			return 'misdetected_turn_num', 'misdetected_turn_num', True

		# convert the turn num to number if it is a face card
		turn1_num, misdetected_turn1_num = self.convert_j_q_k_a(turn1_num)
		turn2_num, misdetected_turn2_num = self.convert_j_q_k_a(turn2_num)

		turn1_card = [turn1_num, turn1_suit]
		turn2_card = [turn2_num, turn2_suit]

		# misdetected card, save image of board to misdetected_hand and raise Exception so we fold our current hand
		if misdetected_turn1_num:
			print('################  ALERT   #######################')
			print(f'misdetected a card on turn1, turn1 looks like: {turn1_num}, saving turn1_num image to misdetected_cards')
			logger.info(f'misdetected a card on turn1, turn1 looks like: {turn1_num}')
			# os.rename(f"{sys.path[0]}/photo_dump/ss_of_turn1.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards/ss_of_turn1.png')
		if misdetected_turn2_num:
			print('################  ALERT   #######################')
			print(f'misdetected a card on turn2, turn2 looks like: {turn2_num}, saving turn2_num image to misdetected_cards')
			logger.info(f'misdetected a card on turn1, turn1 looks like: {turn2_num}')
			# os.rename(f"{sys.path[0]}/photo_dump/ss_of_turn2.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards/ss_of_turn2.png')
		misdetected_turn = True if (misdetected_turn1_num or misdetected_turn2_num) else False

		return turn1_card, turn2_card, misdetected_turn

	def organise_turn(self):
		"""
		self.flop looks like: [[13, 'S'], [10, 'C'], [9, 'S']]
		turn will look like: [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C']] ; after we sort it.
		"""
		turn1_card, turn2_card = None, None

		turn1_card, turn2_card, misdetected_turn = self.detect_turn_nums_and_suit()
		if misdetected_turn:
			return 'misdetected_turn_num', 'misdetected_turn_num', True

		turn1_card[0] = int(turn1_card[0])
		turn2_card[0] = int(turn2_card[0])

		turn1 = self.flop1 + [turn1_card]
		turn2 = self.flop2 + [turn2_card]

		# Sort the turn cards with flop so everything is in descending order
		turn1 = sorted(turn1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		turn2 = sorted(turn2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		print(f'turn1 looks like: {turn1} and turn2 looks like: {turn2}')
		logger.info(f'turn1 looks like: {turn1} and turn2 looks like: {turn2}')
		return turn1, turn2, misdetected_turn


class TheRiver(TheTurn):

	def __init__(self):
		TheTurn.__init__(self)

	def detect_river_nums_and_suit(self):
		"""
		Basically the same as the turn function above.

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		river1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river1.png", region=(
			1060, 744, 27, 32))
		river2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river2.png", region=(
			1056, 857, 26, 32))
		river1_image_path = f"{sys.path[0]}/photo_dump/ss_of_river1.png"
		river2_image_path = f"{sys.path[0]}/photo_dump/ss_of_river2.png"
		# river1_image.show()
		# river2_image.show()
		# breakpoint()

		# river card num and suit detection
		river1_string = pytesseract.image_to_string(river1_image_path, config='--psm 6')
		river2_string = pytesseract.image_to_string(river2_image_path, config='--psm 6')

		# here it looks like '6\n' or '10\n'
		try:
			if river1_string[:2] == '10':
				river1_num = '10'
			else:
				river1_num = river1_string[0]
			if river2_string[:2] == '10':
				river2_num = '10'
			else:
				river2_num = river2_string[0]
		except:
			return 'misdetected_river_num', 'misdetected_river_num', True

		# get suit of the card
		river1_suit = TheFlop.determine_black_spades(river1_image_path)
		river2_suit = TheFlop.determine_black_spades(river2_image_path)

		# common number recognition problems, try correct
		river1_num, misdetected_river1 = TheFlop.number_corrector(river1_num)
		river2_num, misdetected_river2 = TheFlop.number_corrector(river2_num)
		if misdetected_river1 or misdetected_river2:
			return 'misdetected_river_num', 'misdetected_river_num', True

		# convert the river num to number if it is a face card
		river1_num, misdetected_river1_num = self.convert_j_q_k_a(river1_num)
		river2_num, misdetected_river2_num = self.convert_j_q_k_a(river2_num)

		river1_num = int(river1_num)
		river2_num = int(river2_num)

		river1_card = [river1_num, river1_suit]
		river2_card = [river2_num, river2_suit]

		# misdetected card, save image of board to misdetected_hand and raise Exception so we fold our current hand
		if misdetected_river1_num:
			print('################  ALERT   #######################')
			print(f'misdetected a card on river1, river1 looks like: {river1_num}, saving river1_num image to misdetected_cards')
			logger.info(f'misdetected a card on river2, river2 looks like: {river2_num}')
			# os.rename(f"{sys.path[0]}/photo_dump/ss_of_river1.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards/ss_of_river1.png')

		if misdetected_river2_num:
			print('################  ALERT   #######################')
			print(f'misdetected a card on turn2, turn2 looks like: {river2_num}, saving river2_num image to misdetected_cards')
			logger.info(f'misdetected a card on turn1, turn1 looks like: {river2_num}')
			# os.rename(f"{sys.path[0]}/photo_dump/ss_of_river2.png", '/Users/patrickchong/Desktop/PLO6_printer_simpler/misdetected_cards/ss_of_river2.png')
		misdetected_river_num = True if (misdetected_river1_num or misdetected_river2_num) else False

		return river1_card, river2_card, misdetected_river_num

	def organise_river(self):
		"""
		river will look like: [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C'], [2, 'C] ; after we sort it.
		"""

		river1_card, river2_card, misdetected_river_num = self.detect_river_nums_and_suit()
		if misdetected_river_num:
			return 'misdetected_river_num', 'misdetected_river_num', True

		river1 = self.turn1 + [river1_card]
		river2 = self.turn2 + [river2_card]

		# Sort the turn cards with flop so everything is in descending order
		river1 = sorted(river1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		river2 = sorted(river2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		print(f'river1 looks like: {river1} and river2 looks like: {river2}')
		logger.info(f'river1 looks like: {river1} and river2 looks like: {river2}')
		return river1, river2, misdetected_river_num


# x = TheFlop()
# y, z, misdetect_flop = x.detect_flop_nums_and_suit()
# print(f'flop1 looks like: {[card for card in y]}')
# print(f'flop2 looks like: {[card for card in z]}')

# y = TheTurn()
# print(y.detect_turn_nums_and_suit())

# z = TheRiver()
# print(z.detect_river_nums_and_suit())
