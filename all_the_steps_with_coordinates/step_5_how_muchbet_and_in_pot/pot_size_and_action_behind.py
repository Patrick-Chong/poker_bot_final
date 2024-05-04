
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


def read_colour_of_billboard_to_determine_action_of_each_player(position_of_player_to_position_of_image_path, stack_tracker):
	"""
	This function will try and ready the colour of the billboard, this is because I know that:
	1) Green = Call
	2) Orange = Bet
	3) Pink = All in
	4) Blue = Check
	5) Fold = Grey - need to detect this, to make distinction with someone who hasn't acted yet.

	If none of the above conditions are met, then the person hasn't acted yet; the above represent
	all of the possible actions - if any are missing, add to it.

	I will pass stack_tracker as an argument, because someone's stack is 0 if they have folded,
	so by default, I can mark their billboard as 'Fold' - note, I DO NOT mark it as None, because this
	implies that they are yet to act!!! - but fold represents the fact that they will not be acting,
	which is what this billboard thing is about- to determine if someone is yet to act ahead of me. Or if someone
	has bet behind me.

	Caveats/edge cases:
	1) if someone hasn't acted yet, then there is no sign on their head.
	Usually when you scan the top of their head it will be the pokerbros background which is grey.
	So I make the distinction between this and folding (which also looks at greyness), by checking white pixels.
	In FOLD there are white pixels, but the pokerbros background does not.
	- The above holds try for all players, except for the guy ONE TO MY LEFT, when he hasn't acted, and we are on
	the flop or beyond, the cards gets in the way and lots of white is detected on his billboard, so I set a range of num_of_white_pixels
	and this works.

	2) 'SB'-small blind and 'BB' are also blue - but they only come up pre_flop, so need to consider this.
	I HAVE NOT YET CODED ANYTHING FOR THIS- THINK ABOUT IT.

	3) When players have folded, sometimes it does NOT show the 'Fold' billboard above their head.
	And I think for others too, but their stack will be 0.
	So this combination will be enough to tell you what you need to know, just need to keep this in
	mind when coding things.

	4) As mentioned further up, if someone has folded or empty seat their stack is 0, so mark as folded.
	The one caveat is if someone goes all in! Their stack will also be 0.
	But this is dealt with nicely, I check for all in first, then check if stack=0.

	5) I have not factored in 'Raise', which is also orange; same as 'Bet'.
	"""
	player_position_to_action = {}
	for pos in position_of_player_to_position_of_image_path:
		im = Image.open(position_of_player_to_position_of_image_path[pos])
		pixels = list(im.getdata())
		total_pixels = len(pixels)
		num_of_green_pixel = 0
		num_of_blue_pixel = 0
		num_of_pink_pixel = 0
		num_of_orange_pixels = 0
		num_of_grey_pixels = 0
		num_of_white_pixels = 0  # to distinguish fold vs. not acted yet - FOLD has white pixels
		for pixel in pixels:
			R,G,B,C = pixel

			if B > 100 and G > 100 and R > 100:
				num_of_white_pixels += 1
			if B > G > R:
				num_of_blue_pixel += 1
			if abs(G-R) >= 40 and abs(G-B) >= 40:
				num_of_green_pixel += 1
			if R > 120 and G < 120 and B > 120:
				num_of_pink_pixel += 1
			if R > 100 and G > 100 and B < 100:
				num_of_orange_pixels += 1
			if abs(R-G) <= 10 and abs(G-B) <= 10 and abs(R-B) <= 10:
				num_of_grey_pixels += 1

		# DO NOT change order of the below - it matters for pink pixel detection only
		if num_of_pink_pixel >= 0.35*total_pixels:
			player_position_to_action[pos] = 'all in'
		if stack_tracker[pos] == 0:
			player_position_to_action[pos] = 'fold'
		elif num_of_green_pixel >= 0.5*total_pixels and num_of_green_pixel > num_of_blue_pixel and num_of_orange_pixels <= 950:
			player_position_to_action[pos] = 'call'
		elif num_of_blue_pixel >= 0.9*total_pixels:
			player_position_to_action[pos] = 'check'
		elif num_of_orange_pixels >= 0.3*total_pixels:
			player_position_to_action[pos] = 'bet'
		elif num_of_grey_pixels >= 0.8*total_pixels:
			if num_of_white_pixels >= 0.25*total_pixels and num_of_white_pixels < 1100:
				player_position_to_action[pos] = 'fold'
			else:
				player_position_to_action[pos] = None
		else:
			# if none of the above detected, it means player has not acted yet - i.e. no billboard on their head
			player_position_to_action[pos] = None

	return player_position_to_action


class PotSizeAndActionBehindMe:

	def __init__(self, my_position, fold_tracker, stack_tracker, pre_flop=False):
		#  CALL THE BELOW DIRECTLY RATHER THAN THROUGH THIS CLASS!!!! - because you do not want to use an old value!
		self.my_position = my_position
		self.stack_tracker = stack_tracker
		self.fold_tracker = fold_tracker

		self.total_bet_amount_under_pot_f = self.total_bet_amount_under_pot()
		self.scan_action_of_the_table_f = self.scan_action_of_the_table()


		"""
		Here is a list of the 'real' functions, all other functions are used to support these:
		self.scan_action_of_the_table
		self.pot_size
		self.scan_call_button_to_see_bet_amount
		self.how_much_can_i_raise_to
		self.calculate_SPR
		self.positions_of_players_to_act_ahead_of_me
		"""

	def read_check_bet_fold_sign_on_billboard(self, images):
		"""
		In the images: images = [image1, image2, image3, image4, image5, image6]
		N.B.
		THIS IS ALWAYS TRUE: image1 is me, image2 is guy to my left, image3 guy two to my self, etc. going round.
		"""
		position_of_player_to_position_of_image_path = {}
		curr_position = self.my_position
		for i in range(6):
			position_of_player_to_position_of_image_path[curr_position] = images[i]
			curr_position += 1
			if curr_position == 7:
				curr_position = 1

		# this returns a dictionary of player position and their action on their billboard, in a dictionary.
		return read_colour_of_billboard_to_determine_action_of_each_player(position_of_player_to_position_of_image_path, self.stack_tracker)

	def scan_action_of_the_table(self):
		'''
		This scans the billboard thing above a players' head when they have acted - it is to check if someone
		has Checked, Bet, Raised, etc.

		crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).
		'''

		# image1 will always be my stack, then we go clockwise round
		image1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/image1.png", region=(893, 1274, 83, 30))
		# Guy to my left
		image2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/image2.png", region=(657, 956, 83, 27))
		# Guy two to left
		image3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/image3.png", region=(706, 550, 83, 24))
		# Guy top of screen
		image4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/image4.png", region=(898, 312, 81, 24))
		# Guy top + 1
		image5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/image5.png", region=(1147, 550, 81, 24))
		# Guy top + 2
		image6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/image6.png", region=(1195, 957, 81, 24))
		# image1 will always be my stack, then we go clockwise round
		images = [image1, image2, image3, image4, image5, image6]

		# image1.show()
		# image2.show()
		# image3.show()
		# image4.show()
		# image5.show()
		# image6.show()

		# image paths
		image1 = f"{sys.path[0]}/photo_dump/image1.png"
		image2 = f"{sys.path[0]}/photo_dump/image2.png"
		image3 = f"{sys.path[0]}/photo_dump/image3.png"
		image4 = f"{sys.path[0]}/photo_dump/image4.png"
		image5 = f"{sys.path[0]}/photo_dump/image5.png"
		image6 = f"{sys.path[0]}/photo_dump/image6.png"
		images = [image1, image2, image3, image4, image5, image6]

		return self.read_check_bet_fold_sign_on_billboard(images)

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
		if '.' not in total_bet_amount_under_pot:
			# SOMETIMES THE FULL STOP ISN'T DETECTED IN THE AMOUNT, SO DO A CHECK IF AMOUNT LOOKS SENSIBLE
			# Determine if we need to add a decimal point
			bet_larger_than_stack = 0
			for stack in self.stack_tracker:
				if self.stack_tracker[stack]:  # if empty seat or folded stack_tracker has value 0 for that seat
					if total_bet_amount_under_pot == '':
						continue
					if self.stack_tracker[stack] < float(total_bet_amount_under_pot):
						bet_larger_than_stack += 1
			number_of_players_in_pot = sum(1 for folded in self.fold_tracker.values() if not folded)
			if bet_larger_than_stack >= number_of_players_in_pot:

				# Adding decimal point to third position from the right
				total_bet_amount_under_pot = total_bet_amount_under_pot[:len(total_bet_amount_under_pot)-2] + '.' + total_bet_amount_under_pot[len(total_bet_amount_under_pot)-2:]
				try:
					final_bet_amount = float(total_bet_amount_under_pot)
					return final_bet_amount
				except:
					print(f'HITTING A BREAKPOINT!! bet amount looks like {total_bet_amount_under_pot}')
					total_bet_amount_under_pot_ss.show()
					breakpoint()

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

	def calculate_SPR(self, how_much_can_i_bet_or_raise_to):
		"""
		In this function I simply take how much I can bet/raise to, and compare it to opponents' stack.

		So it's not really calculating SPR, but I get a good idea of what needs to be bet to get the money in,
		and on which street and whether I can/need to raise to achieve this.

		FOR EXAMPLE:
		we are on the flop, it is my turn and I can raise to 300, and opponent with biggest stack has stack of 1700, then
		the SPR is 6ish; keep in mind the rule:
		(R)!!!!!!!
		**************************************
		- if SPR is 12 on the flop, you can get it in by the river by betting turn and river full pot.
		- if SPR is 27 on the flop you need to be able to raise to get in the money by the river by potting turn and river
		**************************************
		So with an SPR of 6ish, most of the money will go in on the turn if I pot it.

		FOR EXAMPLE:
		biggest stack 1200, I can bet 100 on flop and it is my turn to act, making an SPR of 12.
		flop: 300 in the middle if they call, they have 1100
		turn: pot 300, they call, pot is now 900 and they have 800 in stack.
		river: pot is 900 they have 800 in stack.
		"""
		spr_tracker = {}

		# N.B. regardless of whether it was bet ahead of me or checked, how_much_can_i_bet_or_raise_to will
		# hold the amount that can be bet/raised, so the SPR is just the opponent's stack divided by that. Simple.
		# N.B. stack_tracker will hold 0 for those who have folded.
		for opp in self.stack_tracker:
			spr_tracker[opp] = self.stack_tracker[opp] / how_much_can_i_bet_or_raise_to

		return spr_tracker

	def are_there_players_to_act_ahead_of_me(self, guy_to_right_bet_size, pot_size):
		"""
		This function will return the number of players who are yet to act ahead of me.

		Two possibilities:
		1) if it has been checked behind me, need to check if anyone still in pot that has not checked.
		2) if it has been bet behind me, then need to check if anyone still in pot that hasn't bet/called that amount
		There is a 'Call' button just like 'Check' and 'Bet', so use that.

		1) can be calculated by looking at my position, then from my position to button, including button, look
		at stack_tracker and see if people are still in - those are still to act!
		2) can be calculated by looking at the amount below the pot size (this is pot size + all current bets).
		Then you look at how many ppl are in pot total, by looking at stack_tracker.
		Then you do;
			- Check if it has been 3-bet by looking at button amount, and comparing with pot size, if it's the same as pot size it has not been 3-bet
			if it has been 3-bet my decision is easier as I will only play nuts (return True regardless, as this symbolises I will play more passively)
			- if it has NOT been 3-bet (amount_below_pot - pot_size) / pot size ;
			Then you do number of players in pot minus the above value and that is how many ppl to act ahead of me.

			N.B. if it has been 3-bet, I will just return 3, to symbolise 3 ppl to act ahead of me, i.e. I should be careful.
		"""

		# It has been bet or 3-bet before me
		if guy_to_right_bet_size > 0:
			if guy_to_right_bet_size > pot_size:
				# It has been bet then raised ahead of me, no need to calculate exactly because when 3-bet you will be in a situation where you
				# get it all in or FOLD 99% of the time. So play it like there's lots of people ahead of me.
				return 4
			else:
				# It has been bet ahead of me
				amount_to_determine_num_players_to_act_ahead = math.floor((self.total_bet_amount_under_pot_f - pot_size) / pot_size)
				number_of_players_in_pot = sum([True for stack in self.stack_tracker.values() if stack > 0])
				return number_of_players_in_pot - amount_to_determine_num_players_to_act_ahead

		# If checked to me
		else:
			position_of_players_btw_me_and_button = [6 - i for i in range(6-self.my_position)]
			if self.my_position == 6:  # I am on the button
				return 0
			players_to_act_ahead_of_me = 0
			for i, pos in enumerate(position_of_players_btw_me_and_button):
				if self.stack_tracker[pos]:
					pass
				else:
					players_to_act_ahead_of_me += 1
			return players_to_act_ahead_of_me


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




# stack_tracker = {1: 633.46, 2: 58.19, 3: 271.84, 4: 311.57, 5: 342.21, 6: 382.34}
# fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
# x = PotSizeAndActionBehindMe(1, fold_tracker, stack_tracker)
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot()}')

# print(f'amount on my button is:{x.scan_call_button_to_see_bet_amount()}')

# REMINDER!: if you get an unexpected 'Fold' in scanning the billboard below, check what you have set the
# stack_tracker of that position, because if you set the stack to 0, then 'Fold' is correct!
# print(f'billboard action above each players head: {x.scan_action_of_the_table()}')

# print(f'the pot size is: {x.pot_size()}')

# For the below two functions, 'how_much_I_can_raise_to' are the arguments being passed into the function
# print(f'SPR of the table: {x.calculate_SPR(0)}')
# print(f'are there players to act ahead of me: {x.are_there_players_to_act_ahead_of_me(0)}')
