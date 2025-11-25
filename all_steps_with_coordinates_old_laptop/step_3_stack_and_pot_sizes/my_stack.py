import os, pytesseract, pyautogui, logging

logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image, ImageChops
import numpy as np
from pytesseract import pytesseract
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


def calcdiff(im1_path, im2_path):
	"""
	Difference in image of cards vs. no cards.
	If two images have cards, the difference is 28, if one has cards and the other doesn't, difference is 91.
	"""

	im1 = Image.open(im1_path)
	im2 = Image.open(im2_path)
	dif = ImageChops.difference(im1, im2)
	return np.mean(np.array(dif))

def detect_if_cards_in_hand(my_position):
	"""
	The below 'fold_tracker' checks if there are cards in a players' hand.
	If someone has folded there is never cards in their hand.
	(LEFT, UPPER, RIGHT, LOWER).
	"""
	# App coordinates
	big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/big_ss.png",
		region=(535, 375, 815, 1030))
	# big_ss.show()

	# Grab stacks from each position in the ssAdd commentMore actions
	image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/big_ss.png")
	# (LEFT, UPPER, RIGHT, LOWER).

	stack_segments = [(0, 618, 72, 665),
					  (46, 224, 121, 274),
					  (393, 0, 472, 50),
					  (637, 228, 704, 270),
					  (680, 620, 758, 673),
					  ]
	image_paths = []
	for pos, image_segment in enumerate(stack_segments, 1):
		# if pos == 3:
		cropped_im = image_all_stacks.crop(image_segment)
		# cropped_im.show()
		# breakpoint()
		cropped_im.save(f"{sys.path[0]}/photo_dump/not_folded{pos}.png")
		cropped_im_path = f"{sys.path[0]}/photo_dump/not_folded{pos}.png"
		image_paths.append(cropped_im_path)

	# Add my position
	# Don't add my path to below, just set mine directly - it is just before returning
	fold_tracker = dict()
	pointer = my_position + 1
	pointer %= 7
	if pointer == 0:
		pointer = 1
	for image in image_paths:
		# Player has folded
		if calcdiff(image, f"{sys.path[0]}/photo_dump/not_folded.png") > 65 and \
				calcdiff(image, f"{sys.path[0]}/photo_dump/folded.png") < 45:
			# breakpoint()
			fold_tracker[pointer] = True
			pointer += 1
			pointer %= 7
			if pointer == 0:
				pointer = 1
		else:
			# breakpoint()
			# player has not folded
			fold_tracker[pointer] = False
			pointer += 1
			pointer %= 7

			if pointer == 0:
				pointer = 1
	# No harm in always setting myself to not folded.
	# But it created loads of issues with SPR and betting when
	# I set my_SPR to 0 or even sometimes, so ALWAYS SET MY POSITION TO FALSE.
	fold_tracker[my_position] = False

	return fold_tracker


def get_total_pot_including_bets(image_all_stacks, big_blind):
    """
        crop_rectangle tuple represents
        (LEFT, UPPER, RIGHT, LOWER).
        """
    total_pot_size_segment = (282, 205, 364, 230)
    # image_all_stacks.show()
    cropped_im = image_all_stacks.crop(total_pot_size_segment)
    # cropped_im.show()
    # breakpoint()
    cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/total_pot_size.png")
    cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/total_pot_size.png"
    im = Image.open(cropped_im_path)
    new_im = im.resize((135, 45))
    # new_im.show()
    # breakpoint()

    total_pot_size = pytesseract.image_to_string(new_im, config='--psm 6')
    total_pot_size = total_pot_size[:len(total_pot_size) - 1]  # remove \n at the end

    total_pot_size = total_pot_size.replace(":", ".")

    if total_pot_size == 'i)':
        total_pot_size = '5'
    elif total_pot_size == 'i}':
        total_pot_size = '3'
    try:
        total_pot_size = float(total_pot_size)
        # been instances when total_pot_size is detected 790.0 when it's 7.9, then
        # pot_size is assigned to total_pot_size (in a 0.2 BB game)
        # Then I go all in because my stack is < 20% of pot size
        # One check worth doing is if total_pot_size is > all stack put together OR
        # total_pot_size is > 200X big_blind then breakpoint and say something
        # TODO: only coding 1000X big blind, can add all stacks later if this doesn't work, it should
        if total_pot_size >= 1000* big_blind:
            total_pot_size = total_pot_size / 100
        print(f'total_pot_size looks like {total_pot_size}')
        logging.info(f'total_pot_size looks like {total_pot_size}')
        return total_pot_size
    except:
        os.system(f"echo 'total_pot_size could not be detected, please look at what it is detected as in logs'")
        os.system(f"say 'total_pot_size could not be detected, please look at what it is detected as in logs'")

        print(f'total_pot_size detected as {total_pot_size}')
        logging.info(f'total_pot_size detected as {total_pot_size}')

        return 9


def get_pot_size(image_all_stacks):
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

    (LEFT, UPPER, RIGHT, LOWER).
    """
    pot_size_segment = (289, 150, 361, 180)

    # image_all_stacks.show()
    cropped_im = image_all_stacks.crop(pot_size_segment)
    # cropped_im.show()
    # breakpoint()
    cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/pot_size.png")
    cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/pot_size.png"
    im = Image.open(cropped_im_path)
    # new_im = im.resize((140, 45))
    # im.show()
    # breakpoint()

    pot_size = pytesseract.image_to_string(cropped_im, config='--psm 6')
    pot_size = pot_size[:len(pot_size)-1]  # remove \n at the end
    if pot_size == 'i)':
        pot_size = '5'

    final_pot_size = [char for char in pot_size if char.isdigit()]
    final_pot_size = ''.join(final_pot_size)  # it is a string here
    if final_pot_size:
        if final_pot_size[0] == '0' and len(final_pot_size) >= 2:
            return float(final_pot_size[0] + '.' + final_pot_size[1:])

    # TODO: monitor: I am going to assume that decimal place is always detected.
    # If not, then need to think of a way around knowing when it is actually there and when it is not.
    if '.' in pot_size:
        if len(final_pot_size) == 3:
            return float(final_pot_size[0] + '.' + final_pot_size[1:])
        elif len(final_pot_size) == 4:
            return float(final_pot_size[:2] + '.' + final_pot_size[2:])
        elif len(final_pot_size) == 5:
            return float(final_pot_size[:3] + '.' + final_pot_size[3:])
        else:
            raise Exception(
                f'More than 5 digits detected for final_pot_size, final_pot_size looks like {final_pot_size}')
    else:
        if final_pot_size:
            return float(final_pot_size)
        else:
            im.show()
            raise ('pot size detected as empty string')


def adjust_pot_size(stack_tracker, pot_size, total_pot_incl_bets):
	"""Often the '.' is missed when detecting pot size, so compare it against stacks - it should never be
	more than any stack, and if it is, check if it is bigger than 10x a few of the stacks, if so
	then divide it by 100."""
	if stack_tracker:
		pot_bigger_than_stack_count = any([stack for stack in stack_tracker if pot_size > stack * 10])
		if pot_bigger_than_stack_count:
			return pot_size / 100

	# see new_bot_run14_scenario3
	if pot_size * 80 <= total_pot_incl_bets:
		pot_size = pot_size * 100
	return pot_size


def back_up_stack_detection(stack_tracker, current_pos, fold_tracker, my_position, big_blind):
    back_up_stacks = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss_back_up.png"
    image_all_stacks = Image.open(back_up_stacks)
    stack_segments = [(285, 993, 390, 1026),
                      (0, 690, 93, 721),
                      (47, 283, 143, 308),
                      (299, 40, 382, 69),
                      (546, 283, 630, 309),
                      (584, 690, 689, 721),
                      ]
    first_run_stacks = []
    for pos, stack_position in enumerate(stack_segments, 1):
        # if pos == 1:
        # start with my stack and go round clockwise
        cropped_im = image_all_stacks.crop(stack_position)
        # cropped_im.show()

        cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
        cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
        im = Image.open(cropped_im_path)
        new_im = im.resize((140, 45))
        current_stack = pytesseract.image_to_string(new_im, config='--psm 6')

        if current_stack:
            current_stack = current_stack[:len(current_stack) - 1]
        else:
            current_stack = ''
        first_run_stacks.append(current_stack)

    current_pos = my_position
    for current_stack in first_run_stacks:
        fold_tracker_pos = current_pos
        if fold_tracker[fold_tracker_pos]:  # N.B. because of indexing, fold_tracker's pos is one behind
            stack_tracker[current_pos] = 0
        else:
            if current_stack:
                # Edge case, people with 0 in stack because they've gone all in seems to be detected as (@) always
                if ('@' in current_stack) or (('(' and ')') in current_stack):
                    stack_tracker[current_pos] = 0
                else:
                    print(f'current_stack first time on street: {current_stack}')

                    # Adding decimal if needed, and cleanup non-numerical char detected
                    current_stack = screenshot_to_float(current_stack, first_run_stacks, big_blind)
                    try:
                        stack_tracker[current_pos] = float(current_stack)
                    except:
                        print(f'tried detecting stack in pos {current_pos} looks like {current_stack} twice but failed, setting it to 0')
                        logger.info(f'tried detecting stack in pos {current_pos} looks like {current_stack} twice but failed, setting it to 0')
                        raise Exception(f'tried detecting stack in position {current_pos} twice, it looks like this the second time {current_stack}')
            else:
                # Note that I set stacks = '' in app.py if an empty is found; i.e. empty seat for example
                # So set the stack to 0 here
                stack_tracker[current_pos] = 0
        current_pos += 1  # moving current_pos clockwise starting from my position (as this is how the screenshot collects stacks!)
        current_pos = current_pos % 7
        if current_pos == 0:
            current_pos = 1

    return stack_tracker


def screenshot_to_float(screenshot_stack, first_run_stacks, big_blind):
    """
    Take the stack that is detected by the screenshot, and remove any non-numerical chars.
    And do some cleanup, potentially adding a decimal place if needed.

    Food for thought: ignore the '.' and place it myself after collecting all the digits?
    """

    # Very often a weird char is detected in stack, but the numbers are all correct,
    # so what I'll do is keep all the numbers and remove everything else, and
    # if 4-digit number I'll place decimal in the middle.
    # if 5-digit number, I'll place it after the third number: 543.21
    cleaned_stack = ''
    decimal_added = False
    for potential_num in screenshot_stack:
        if potential_num.isdigit():
            cleaned_stack += potential_num
        if potential_num == '.':
            if '.' not in cleaned_stack:  # just add one decimal; sometimes two detected in screenshot stack
                cleaned_stack += potential_num

    # Adding decimal if screenshot stack is missing it- though sometimes the whole number is correct;
    # I deal with this below just after logic of adding missing decimal.
    if '.' not in cleaned_stack:
        if len(cleaned_stack) == 1:
            # Initial worry with 1 or 2 char is that 87 is actually 0.87, however
            # then it will usually detect 087, so no worries here :)
            pass
        if len(cleaned_stack) == 2:
            pass
        if len(cleaned_stack) == 3 and '.' not in cleaned_stack:
            cleaned_stack = cleaned_stack[:1] + '.' + cleaned_stack[1:]
            decimal_added = True
        if len(cleaned_stack) == 4 and '.' not in cleaned_stack:
            cleaned_stack = cleaned_stack[:2] + '.' + cleaned_stack[2:]
            decimal_added = True
        elif len(cleaned_stack) == 5 and '.' not in cleaned_stack:
            cleaned_stack = cleaned_stack[:3] + '.' + cleaned_stack[3:]
            decimal_added = True

    # As per comment above, we know 86 vs. 0.86 if 0 is leading digit, then we know stack is < 0 is correct
    if cleaned_stack:
        if cleaned_stack[0] == '0':
            cleaned_stack = cleaned_stack[0] + '.' + cleaned_stack[1:3]
        else:
            if big_blind <= 0.1:
                # unlikely to have stacks in the 100's, so dividing by 100 likely right
                pass
            else:
                if decimal_added:
                    # Sometimes the stack is exactly a whole number, and adding a decimal towards the top of this function
                    # is not correct and causes issues, since we use stack diff to calculate biggest_bet
                    # - see new_bot_run37_scenario4
                    # So putting provisions in to check whether we want to add decimal or if likely the whole number stack is correct
                    if float(cleaned_stack) < 1:
                        cleaned_stack = cleaned_stack.replace('.', '')
                    else:
                        stack_before_adding_decimal = int(cleaned_stack.replace('.', ''))
                        stacks_greater_10x_stack_before_adding_decimal = 0
                        for stack in first_run_stacks:
                            try:
                                pot_stack = float(stack)
                                if pot_stack >= stack_before_adding_decimal / 10:
                                    stacks_greater_10x_stack_before_adding_decimal += 1
                            except:
                                pass
                        if stacks_greater_10x_stack_before_adding_decimal >= 2:
                            cleaned_stack = cleaned_stack.replace('.', '')

    # Rounding stack to 2 decimal places
    if '.' in cleaned_stack:
        decimal_index = cleaned_stack.index('.')
        cleaned_stack = cleaned_stack[:decimal_index + 3]
    return cleaned_stack


def get_stack_sizes_and_pot_size_and_fold_tracker(my_position, big_blind, first_run_stacks=None, first_time_on_street=False,
                                                  chips_detection={}, stack_tracker_start_of_street={}, second_attempt=False,
                                                  extra_information={}, street_we_are_on=None):
    """
    crop_rectangle tuple represents
    (LEFT, UPPER, RIGHT, LOWER).

    first_run_stacks will hold the stacks if it was run the first time we are on a street,
    and is being passed into this function, or will be empty and we fill it when it is my
    turn to act.

    As a reminder, everytime you use pytesseract to read numbers from image, it will add a /n to the end of the string.
    """
    fold_tracker = detect_if_cards_in_hand(my_position)
    stack_tracker = dict()

    # When first_run_stacks is passed into this function, it looks like;
    # first_run_stacks = ['88.54', '27.66', '69.55', '68.99', '37.24', '27.50']

    image_all_stacks = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
                                            region=(588, 448, 810, 1030))

    # We ENTER HERE IF it is MY TURN TO ACT and someone has bet
    # (if no one bet stack_tracker on my turn is set to same as at start of street)
    if not any(chips_detection.values()) and stack_tracker_start_of_street:
        stack_tracker = stack_tracker_start_of_street
        first_run_stacks = []  # setting this here so that we don't go through assigning stacks to player pos below
    else:
        if not first_run_stacks:
            # We ENTER HERE IF it is MY TURN TO ACT and someone has bet (if no one bet stack_tracker on my turn
            # is same as at start of street)
            first_run_stacks = []
            # (LEFT, UPPER, RIGHT, LOWER).
            stack_segments = [(278, 934, 362, 965),
                              (0, 644, 78, 670),
                              (47, 248, 118, 273),
                              (286, 14, 358, 39),
                              (526, 248, 598, 273),
                              (572, 643, 647, 672),
                              ]
            image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png")
            for pos, stack_position in enumerate(stack_segments, 1):
                # if pos == 1:
                # start with my stack and go round clockwise
                cropped_im = image_all_stacks.crop(stack_position)
                # cropped_im.show()

                cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
                cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
                im = Image.open(cropped_im_path)
                new_im = im.resize((140, 45))
                current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
                # new_im.show()

                if current_stack:
                    # Everytime pytesseract is used to read numbers from image, it will add a /n to the end
                    current_stack = current_stack[:len(current_stack) - 1]
                else:
                    # Need to fill each place in current stack with something because I rely on it
                    # when filling in the stacks of each player later
                    current_stack = ''
                first_run_stacks.append(current_stack)

            # In the first attempt at getting the stacks sometimes it detects something completely gibberish, but
            # it is always full of Letters when this happens and no numbers detected
            # If more than 2 chars detected or no numbers detected, re-do detection a second time, then raise error
            # TODO: N.B. we don't have access to fold_tracker, so any stacks detected as '' is someone folded, so allow it
            for pos, stack in enumerate(first_run_stacks):
                if stack == '':
                    first_run_stacks[pos] = 0
                    continue
                if not any([char.isnumeric() for char in stack]):
                    first_run_stacks[pos] = 0
                    continue
                # sometimes there is somthing extra like '63.64-' ; so change it to '63.64'
                one_to_nine_string_and_dec = '1234567890.'
                if not all([char in one_to_nine_string_and_dec for char in stack]) and any(
                        [char in one_to_nine_string_and_dec for char in stack]):
                    stack = [char for char in stack if char in one_to_nine_string_and_dec]
                    stack = ''.join(stack)

                if sum([char != '.' and not char.isnumeric() for char in stack]) >= 2 or not any(
                        [char.isnumeric() for char in stack]):
                    if not second_attempt:
                        print(f'first_street_stacks could not be detected first time, looks '
                              f'like this the FIRST time: {first_run_stacks}, trying to detect a second time')
                        logging.info(f'first_street_stacks could not be detected first time, looks '
                                     f'like this the FIRST time: {first_run_stacks}, trying to detect a second time')
                        first_run_stacks = get_stack_sizes_and_pot_size_and_fold_tracker(my_position, big_blind,second_attempt=True)
                        break
                    else:
                        print(f'tried to detect first_street_stacks twice but could not, looks '
                              f'like this the second time: {first_run_stacks}, raising exception')
                        logging.info(f'tried to detect first_street_stacks twice but could not, looks '
                                     f'like this the second time: {first_run_stacks}, raising exception')
                        raise Exception(f'tried to detect first_street_stacks twice but could not, looks '
                                        f'like this the second time: {first_run_stacks}, raising exception')

            print(f'stacks from MY TURN TO ACT looks like:\n'
                  f'{first_run_stacks}')
            logging.info(f'stacks from MY TURN TO ACT looks like:\n'
                        f'{first_run_stacks}')

    # Assigning stacks to each player position;
    # ONLY need to do this if someone has BET OR first time on street
    current_pos = my_position
    if first_run_stacks:
        for current_stack in first_run_stacks:
            # fold_tracker has pos 1 to 6, but first_run_stacks worth with indexes, so the adjustment is;
            # fold_tracker_pos = current_pos + 1 if current_pos < 6 else 1
            if fold_tracker[current_pos]:
                stack_tracker[current_pos] = 0
            else:
                if current_stack:
                    current_stack = current_stack.replace("..", ".")
                    one_to_nine_string_and_dec = '1234567890.'
                    # Edge case, people with 0 in stack because they've gone all in seems to be detected as (@) always
                    if ('@' in current_stack) or (('(' and ')') in current_stack) or (not current_stack):
                        stack_tracker[current_pos] = 0
                    # sometimes it detects extra stuff like '_99.92&'
                    elif not all([char in one_to_nine_string_and_dec for char in current_stack]) and any([char in one_to_nine_string_and_dec for char in current_stack]):
                        current_stack = [char for char in current_stack if char in one_to_nine_string_and_dec]
                        current_stack = ''.join(current_stack)
                        stack_tracker[current_pos] = float(current_stack)
                    else:
                        current_stack = screenshot_to_float(current_stack, first_run_stacks, big_blind)

                        try:
                            stack_tracker[current_pos] = float(current_stack)
                        except:
                            # Try detecting stacks a second time
                            print(f'stack in pos {current_pos} could not be detected, looks like {current_stack},'
                                  f'trying to detect it a second time')
                            logging.info(
                                f'stack in pos {current_pos} could not be detected, looks like {current_stack},'
                                f'trying to detect it a second time')

                            # Below we try to detect all the stacks again, so after finished if it worked, break out of the for loop we are in
                            stack_tracker = back_up_stack_detection(stack_tracker, current_pos, fold_tracker,
                                                                    my_position, big_blind)
                            # If we are here, second detection must have worked, so break out of for loop
                            break
                else:
                    stack_tracker[current_pos] = 0

            current_pos += 1  # moving current_pos clockwise starting from my position (as this is how the screenshot collects stacks!)
            current_pos = current_pos % 7
            if current_pos == 0:
                current_pos = 1

    if not first_time_on_street:
        # If no one bet on previous street, and no one has bet when it is my turn to act, then set pot_size and total_pot_size to whatever it was on previous street
        if not any(chips_detection.values()) and street_we_are_on=='on_turn' and extra_information.get('checked_on_flop'):
            pot_size = extra_information.get('pot_size_on_flop')
            total_pot_incl_bets = extra_information.get('total_pot_incl_bets_on_flop')
        elif not any(chips_detection.values()) and street_we_are_on=='on_river' and extra_information.get('checked_on_turn'):
            pot_size = extra_information.get('pot_size_on_turn')
            total_pot_incl_bets = extra_information.get('total_pot_incl_bets_on_turn')
        else:
            pot_size = get_pot_size(image_all_stacks)
            total_pot_incl_bets = pot_size if not any(chips_detection.values()) else get_total_pot_including_bets(image_all_stacks, big_blind)
            pot_size = adjust_pot_size(stack_tracker, pot_size, total_pot_incl_bets)

    else:
        # If first time on street, I am running this detection before anyone has acted, so can set pot_size and total_pot_size the
        # same as it shouldn't be used for anything
        pot_size = None
        total_pot_incl_bets = None
    return stack_tracker, pot_size, fold_tracker, total_pot_incl_bets


# Stack_tracker and pot_size and fold_tracker
# print(get_stack_sizes_and_pot_size_and_fold_tracker(
# 	5, chips_detection={1:True}))

# Test just get_total_pot_including_bets
# image_all_stacks = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
# 											region=(588, 448, 810, 1030))
# big_blind = 0.2
# get_total_pot_including_bets(image_all_stacks, big_blind)
