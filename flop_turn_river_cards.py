import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image
import pytesseract
import pyautogui
import time
from pytesseract import pytesseract
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


class TheFlop:

	def organise_flop(self):
		"""
		Note that when I sort the num of suit, the way I wrote it, the corresponding suits get moved together,
		which is extremely important!

		flop_nums = [[13, 2, 6], [14, 12, 8]]
		flop_suits = [['H', 'H', 'C'], ['D', 'D', 'C']]

		we are returning:
		flop1 = [[13, 'H'], [6, 'C'], [2, 'H']]
		flop2 = [[14, 'D'], [12, 'D'], [8, 'C']]
		"""
		flop1, flop2 = TheFlop.detect_flop_nums_and_suit()
		flop1 = sorted(flop1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		flop2 = sorted(flop2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		return flop1, flop2

	@staticmethod
	def number_corrector(num_list_or_turn_or_river_num):
		"""
		Sometimes the number recogniser reads the number slightly wrong and takes it as a letter.
		I'll map some of the common examples here so that we can correct it, and add to it as I run it on
		many different scenarios. 
		"""
		valid_nums = {'1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'}
		corrector = {'T': '7', '1': '10', 'v': '7', 'g': '9', 'c': '9', 'S': '6', 'f': '9', 'a': '7', '&': '8',
					 'i': '6', 'Ty': '7', 're':'7', 'v4':'7', 'V4':'7', 've':'7', 'if':'7'}
		# flop
		if isinstance(num_list_or_turn_or_river_num, list):
			for pos, i in enumerate(num_list_or_turn_or_river_num):
				if i not in valid_nums:
					if i in corrector:
						num_list_or_turn_or_river_num[pos] = corrector[i]
		# turn and river card
		else:
			if num_list_or_turn_or_river_num in corrector:
				num_list_or_turn_or_river_num = corrector[num_list_or_turn_or_river_num]
		return num_list_or_turn_or_river_num

	@staticmethod
	def convert_j_q_k_a(num_list_or_turn_or_river_card):
		j_q_k_a_converter = {'J': '11', 'Q': '12', 'K': '13', 'A': '14'}

		if isinstance(num_list_or_turn_or_river_card, list):
			for pos, i in enumerate(num_list_or_turn_or_river_card):
				if i in j_q_k_a_converter:
					num_list_or_turn_or_river_card[pos] = j_q_k_a_converter.get(i)
		else:
			if num_list_or_turn_or_river_card in j_q_k_a_converter:
				num_list_or_turn_or_river_card = j_q_k_a_converter.get(num_list_or_turn_or_river_card)

		# check that the converted face card(s) can be turned into an integer
		if isinstance(num_list_or_turn_or_river_card, list):
			# Now everything should be convertable to an integer
			for pos, i in enumerate(num_list_or_turn_or_river_card):
				try:
					num_list_or_turn_or_river_card[pos] = int(i)
				except:
					print(f'HITTING A BREAKPOINT!! problem converting a number string on the flop to an integer, num_list: {num_list_or_turn_or_river_card[pos]}')
					breakpoint()
		else:
			try:
				num_list_or_turn_or_river_card = int(num_list_or_turn_or_river_card)
			except:
				print(f'HITTING A BREAKPOINT!! problem converting a number string on the flop to an integer, num_list: {num_list_or_turn_or_river_card}')
				breakpoint()

		return num_list_or_turn_or_river_card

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
			print(f'cropped image path is:{cropped_im_path}, r_average: {r_average}, g_average:{g_average}, b_average:{b_average}')
			raise Exception('something wrong with suit detection')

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
	def replace_misdetected_num_with_seven (flop_turn_or_river_num_list, misdetected_pos):
		"""
		So far only 7's have been misdetected, so if something misdetects let's just make it a 7.

		If this isn't right then change it down the line.
		"""
		flop_turn_or_river_num_list[misdetected_pos] = '7'
		return flop_turn_or_river_num_list

	@staticmethod
	def detect_flop_nums_and_suit():
		# (R)!!!! NOTE THAT FOR NUMBER OF LETTER DETECTION, THE MORE YOU CENTRALISE!! THE CARD THE BETTER IT DETECTS!
		# IT'S NOT ABOUT ENLARGING THE IMAGE, IT'S ABOUT MAKING IT MORE CENTAL, SO IF IT LOOKS TOO FAR TO THE LEFT, THE EXTEND THE 
		# IMAGE LEFT A BIT SO THAT THE NUMBER ITSELF IS MORE IN THE CENTER OF THE OVERALL IMAGE!
		"""(LEFT, UPPER, RIGHT, LOWER)

		N.B. TO DO!!!!!!
		- All numbers except '7' detects okay. The black seven detects okay, but other 7's do not.
		In the real app the definition is clear so maybe it will detect it, but otherwise you need to
		add an extra check; the first thing that came to mind is to scan the larger number on the card as a back up.
		"""
		flop1_num = []
		flop1_suit = []
		flop2_num = []
		flop2_suit = []

		# REAL APP COORDINATES
		pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop1.png", region=(731, 780, 233, 30))
		pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop2.png", region=(735, 900, 233, 31))
		image_of_flop1_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop1.png")
		image_of_flop2_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop2.png")
		# image_of_flop1_cards.show()
		# image_of_flop2_cards.show()

		# Get the three individual nums and suits from the TWO separate flop cards
		crop_coordinates_of_flop1_cards = [(2, 0, 30, 47), (98, 0, 129, 45), (197, 1, 226, 54)]
		crop_coordinates_of_flop2_cards = [(1, 1, 33, 44), (97, 0, 129, 44), (195, 1, 223, 51)]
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
		flop1_num = TheFlop.number_corrector(flop1_num)

		# One edge case for bomb pots is that before the flop hits the felt I hit this detection so it breaks because nothing is detected
		# so I think I can just re-run this function in cases like this, it prints out ['', '', ''] as the flop
		if all(card == '' for card in flop1_num):
			time.sleep(1)
			TheFlop.detect_flop_nums_and_suit()
		for pos, num in enumerate(flop1_num):
			if len(num) != 1 and num != '10':
				flop1_num = TheFlop.replace_misdetected_num_with_seven(flop1_num, pos)
				print('AAAAAALLLLLLLEEEEEERRRTTTTTTT')
				print(f'###### num misdetected in flop1_nums position {pos}, replacing it with 7 ##########')
				# print('HITTING A BREAKPOINT!! detected a number that is more than 2 chars long that is not a 10 or no number found')
				# print(f'here what flop1 that was detected as: {flop1_num}')
				# image_of_flop1_cards.show()
				# breakpoint()

		flop2_num = [i[:len(i)-1] for i in flop2_num]  # screenshot has additional chars, so only choose the number
		flop2_num = TheFlop.number_corrector(flop2_num)
		for pos, num in enumerate(flop2_num):
			if len(num) != 1 and num != '10':
				flop2_num = TheFlop.replace_misdetected_num_with_seven(flop2_num, pos)
				print('AAAAAALLLLLLLEEEEEERRRTTTTTTT')
				print(f'###### num misdetected in flop2_nums position {pos}, replacing it with 7 ##########')
				# print('HITTING A BREAKPOINT!! detected a number that is more than 2 chars long that is not a 10 or no number found')
				# print(f'here is what flop2 that was detected as: {flop2_num}')
				# image_of_flop2_cards.show()
				# breakpoint()

		# converting J Q K A to -> 11, 12, 13, 14 ; it also turns all the values into an integer
		flop1_num = TheFlop.convert_j_q_k_a(flop1_num)
		flop2_num = TheFlop.convert_j_q_k_a(flop2_num)

		flop1 = zip(flop1_num, flop1_suit)
		flop2 = zip(flop2_num, flop2_suit)
		return flop1, flop2


class TheTurn(TheFlop):

	def __init__(self):
		TheFlop.__init__(self)
		self.flop1, self.flop2 = self.organise_flop()

	def detect_turn_nums_and_suit(self):
		"""
		This function will simply take a picture of the two turn cards, and return them in
		two lists, so that they can be easily added to self.flop.

		Detects perfectly, only thing it misreads is the 7 (that is non-black)

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		turn1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn1.png", region=(1029, 781, 29, 31))
		turn2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn2.png", region=(1029, 902, 26, 31))
		turn1_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn1.png"
		turn2_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn2.png"
		# turn1_image.show()
		# turn2_image.show()

		# turn card num and suit detection
		turn1_string = pytesseract.image_to_string(turn1_image_path, config='--psm 6')
		turn2_string = pytesseract.image_to_string(turn2_image_path, config='--psm 6')

		# here it looks like '6\n' or '10\n'
		if turn1_string[:2] == '10':
			turn1_num = '10'
		else:
			turn1_num = turn1_string[0]
		if turn2_string[:2] == '10':
			turn2_num = '10'
		else:
			turn2_num = turn2_string[0]

		# get suit of the card
		turn1_suit = TheFlop.determine_black_spades(turn1_image_path)
		turn2_suit = TheFlop.determine_black_spades(turn2_image_path)

		# common number recognition problems, try correct
		turn1_num = TheFlop.number_corrector(turn1_num)
		turn2_num = TheFlop.number_corrector(turn2_num)
		# convert the turn num to number if it is a face card
		turn1_num = self.convert_j_q_k_a(turn1_num)
		turn2_num = self.convert_j_q_k_a(turn2_num)

		turn1_card = [turn1_num, turn1_suit]
		turn2_card = [turn2_num, turn2_suit]

		return turn1_card, turn2_card

	def organise_turn(self):
		"""
		self.flop looks like: [[13, 'S'], [10, 'C'], [9, 'S']]
		turn will look like: [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C']] ; after we sort it.
		"""
		TT = TheTurn()
		turn1_card, turn2_card = TT.detect_turn_nums_and_suit()

		turn1 = self.flop1 + [turn1_card]
		turn2 = self.flop2 + [turn2_card]

		# Sort the turn cards with flop so everything is in descending order
		turn1 = sorted(turn1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		turn2 = sorted(turn2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		return turn1, turn2


class TheRiver(TheTurn):

	def __init__(self):
		TheTurn.__init__(self)
		self.turn1, self.turn2 = self.organise_turn()

	def detect_river_nums_and_suit(self):
		"""
		Basically the same as the turn function above.

		(LEFT, UPPER, RIGHT, LOWER)
		"""
		river1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river1.png", region=(1130, 780, 26, 31))
		river2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river2.png", region=(1125, 901, 26, 31))
		river1_image_path = f"{sys.path[0]}/photo_dump/ss_of_river1.png"
		river2_image_path = f"{sys.path[0]}/photo_dump/ss_of_river2.png"
		# river1_image.show()
		# river2_image.show()

		# turn card num and suit detection
		river1_string = pytesseract.image_to_string(river1_image_path, config='--psm 6')
		river2_string = pytesseract.image_to_string(river2_image_path, config='--psm 6')

		# here it looks like '6\n' or '10\n'
		if river1_string[:2] == '10':
			river1_num = '10'
		else:
			river1_num = river1_string[0]
		if river2_string[:2] == '10':
			river2_num = '10'
		else:
			river2_num = river2_string[0]

		# get suit of the card
		river1_suit = TheFlop.determine_black_spades(river1_image_path)
		river2_suit = TheFlop.determine_black_spades(river2_image_path)

		# common number recognition problems, try correct
		river1_num = TheFlop.number_corrector(river1_num)
		river2_num = TheFlop.number_corrector(river2_num)
		# convert the river num to number if it is a face card
		river1_num = self.convert_j_q_k_a(river1_num)
		river2_num = self.convert_j_q_k_a(river2_num)

		river1_card = [river1_num, river1_suit]
		river2_card = [river2_num, river2_suit]

		return river1_card, river2_card

	def organise_river(self):
		"""
		river will look like: [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C'], [2, 'C] ; after we sort it.
		"""
		TR = TheRiver()
		river1_card, river2_card = TR.detect_river_nums_and_suit()

		river1 = self.turn1 + [river1_card]
		river2 = self.turn2 + [river2_card]

		# Sort the turn cards with flop so everything is in descending order
		river1 = sorted(river1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		river2 = sorted(river2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
		return river1, river2


# x = TheFlop()
# y, z = x.detect_flop_nums_and_suit()
# print(f'flop1 looks like: {[card for card in y]}')
# print(f'flop2 looks like: {[card for card in z]}')

# y = TheTurn()
# print(y.detect_turn_nums_and_suit())

# z = TheRiver()
# print(z.detect_river_nums_and_suit())
