"""
Note from suit_list generation.
The way to build this is to detect either RED, BLUE, GREEN OR BLACK on screen.

(R)!!! V IMP
In the previous script, we cropped the image of the six cards in my hand into six
individual cards.
For each card I did something like crop_rectangle = (10, 7, 50, 100)
Where the cupe represents the PIXELS!!!! of the dimensions of the image I am cropping.
The tuple represents the (LEFT, UPPER, RIGHT, LOWER) of the image.
So for the above example we have a 40x93 pixel image!
Can calculate this by doing LEFT - RIGHT and UPPER - LOWER

image.shape ; gives you the pixel dimensions of the image.
image = cv2.imread(f"{sys.path[0]}/six_individ_cards_in_my_hand/wi_40x93.png")
40x93 image

list(image.getdata()) returns all of the pixels of the image; going row by row
so if you apply to the above image, you will get a total of 40 x 93 =3720 pixels
"""


import logging
logging.getLogger('PIL').setLevel(logging.INFO)
import sys
from PIL import Image
import pytesseract
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)
logger = logging.getLogger('something1')

def convert_J_Q_K_A(num_list):
	J_Q_K_A_converter = {'J': '11', 'Q': '12', 'K': '13', 'A': '14'}
	for pos, i in enumerate(num_list):
		if i in J_Q_K_A_converter:
			num_list[pos] = J_Q_K_A_converter[i]
	# Convert all strings to integers
	for pos, i in enumerate(num_list):
		num_list[pos] = int(i)
	return num_list


def collect_card_suit():
	suit_list = []
	for i in range(1, 7):
		suit_list.append(determine_black_spades(i))
	return suit_list


def determine_black_spades(card_number):
	"""
	The way to differentiate a black suit from the other colours (red, green, blue) is to take the
	difference between R,G,B of each pixel.
	The difference in general is far greater for non-black cards.
	So I will use a count for the number of dispersions higher than a certain number to determine
	if we have a black card.
	"""
	image = Image.open(f"{sys.path[0]}/photo_dump/card{card_number}.png", "r")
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
		return determine_suit_clubs_hearts_diamonds(card_number)
	else:
		return 'S'


def determine_suit_clubs_hearts_diamonds(card_number):
	"""
	THE WAY TO DETERMINE RED, BLUE OR GREEN IS AS FOLLOWS:

	1. GET ALL OF THE PIXELS WHOSE FIRST 3 VALUES ARE LESS THAN 180
	2. GET THE HIGHEST NUMBERS OF EACH OF THE 3
	3. IF THE HIGHEST NUMBER IS IN THE FIRST SLOT, IT IS A RED CARD
	IF HIGHEST NUMBER IS IN SECOND SLOT THEN IT'S A GREEN CARD
	IF HIGHEST NUMBER IS IN THIRD SLOT THEN IT'S A BLUE CARD
	(The reason for this is that each slot represents (R,G,B) colour breakdown of the pixel)

	WE NEED STEP 1 TO FILTER OUT ALL OF THE WHITE PIXELS.

	I take the aaverage of the 3 slots to ensure I eliminate outliers.

	I also first check that I am not dealing with a black spade by checking the difference
	in each pixel's R,G,B value; if it is black or white the difference is very small, but
	if it is one of red, blue or green the difference is quite large.
	"""

	image = Image.open(f"{sys.path[0]}/photo_dump/card{card_number}.png", "r")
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
		raise Exception('something wrong with suit detection')


def generate_suit_list_from_my_hand():
	# crop_rectangle tuple represents (LEFT, UPPER, RIGHT, LOWER).
	im = Image.open(f"{sys.path[0]}/photo_dump/my_hand.png")
	rectangle_dimensions_of_six_cards_higher_up = [(3, 0, 25, 80), (28, 0, 52, 80), (54, 0, 79, 80),
													(80, 0, 104, 80), (106, 0, 130, 80), (135, 0, 156, 80)]
	for i in range(6):
		crop_rectangle = rectangle_dimensions_of_six_cards_higher_up[i]
		cropped_im = im.crop(crop_rectangle)
		# if i == 5:
		# 	cropped_im.show()
		cropped_im.save(f"{sys.path[0]}/photo_dump/card{i+1}.png")
		cropped_im = Image.open(f"{sys.path[0]}/photo_dump/card{i+1}.png")

	return collect_card_suit()


def generate_num_list_from_my_hand():
    """
    crop_rectangle tuple represents
    (LEFT, UPPER, RIGHT, LOWER).

    After going through a sample of 150 hands, the only misreads that come up is '10' being detected as '0' - a few cases
    of this.
    And one misdetect a 9 of hearts as '2)'
    """
    # Common cards used to fill num list
    common_num_cards = {'A', 'K', 'Q', 'J', '10', '9', '8', '7', '6', '5', '4', '3', '2'}
    num_list_detection = []

    ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/my_hand.png",
                region=(509, 126, 149, 31))
    # ss_of_my_hand.show()

    #  (LEFT, UPPER, RIGHT, LOWER).
    num_list_6_cards = [(0, 0, 24, 47),
                        (24, 0, 49, 45),
                        (48, 1, 75, 54),
                        (73, 0, 99, 47),
                        (99, 0, 124, 45),
                        (123, 1, 153, 54)]
    num_list_image_open = Image.open(f"{sys.path[0]}/photo_dump/my_hand.png")
    count = 1
    for pos,coordinate_split in enumerate(num_list_6_cards):
        cropped_im = num_list_image_open.crop(coordinate_split)
        # # commented out is to test individual cards - what they look like
        cropped_im.save(f"{sys.path[0]}/photo_dump/individual_card_{count}.png")
        cropped_im_path = f"{sys.path[0]}/photo_dump/individual_card_{count}.png"
        new_im = Image.open(cropped_im_path)
        # new_im.show()
        # breakpoint()
        current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
        # print(f' {current_num}')
        num_list_detection.append(current_num)

    # Here num_list looks like: ['A\n', 'K\n', '10\n', '10\n', '8\n', '7\n']
    num_list = []
    for card in num_list_detection:
        if len(card) == 2:
            num_list.append(card[0])
        elif len(card) == 3:
            num_list.append(card[:2])

    # Changing '0' -> '10'  and '2)' -> '9'  and  'S' -> 9 of SPADES only; only nums that get mis-detected
    for pos, num in enumerate(num_list):
        if num == '0':
            num_list[pos] = '10'
        elif num == '2)':  # TODO: N.B. on flop_nums this can be 5 sometimes.
            num_list[pos] = '9'
        elif num == 'S':
            num_list[pos] = '9'
        elif num == ')':  # CONFIRMED! - on flop_nums quite a few also like this
            num_list[pos] = '5'
        elif num == '3)':
            num_list[pos] = '5'
        elif num == 'T':
            num_list[pos] = '7'
        elif num == 'i)':
            num_list[pos] = '5'
        elif num == '5)':
            num_list[pos] = '5'
        elif num == 'Ul':
            num_list[pos] = '7'
        elif num == 'i':
            num_list[pos] = '7'

    # Recently (July 2025) '4,' and '5.' have been detected, when they are 4 and 5 respectively.
    # So filter out the non-numeric characters
    # Below is tested, it works for removing the non-numeric characters
    for pos,num in enumerate(num_list):
        if '.' in num:
            num_list[pos] = num.replace('.', '')
        elif ',' in num:
            num_list[pos] = num.replace(',', '')

    if not all(card in common_num_cards for card in num_list) or len(num_list) < 6:
        print('######## Misdetected num_list, folding hand #########')
        print(f'######## num_list detected looks like {num_list} #########')
        logging.error('######## Misdetected num_list, folding hand #########')
        logging.error(f'######## num_list detected looks like {num_list} #########')
        # ss_of_my_hand.show()
        # breakpoint()

    # in here num_list gets turned into integers
    num_list = convert_J_Q_K_A(num_list)
    num_list = sorted(num_list, key=int, reverse=True)

    # get the suit_list
    suit_list = generate_suit_list_from_my_hand()

    return num_list, suit_list


# num_list, suit_list = generate_num_list_from_my_hand()
# print(num_list, suit_list)


# MISDETECTS
# N.B. FIXED - WAY TO IT IS TO GIVE MORE SPACE AROUND THE NUMBER!!

# - 5 of clubs in 5th position misdetected as )
# - 5 of clubs in 3rd position
# - 5 of clubs in 6th position
# consider adding it manually, afyer checking its right cards lower than 5 and left cards higher

# - 5 of diamonds in 5th position misdectedted But after runnign second time it wasn't misdetected.
# - yepp did it a second time, 5 of diamonds in position 5 misdetected.
