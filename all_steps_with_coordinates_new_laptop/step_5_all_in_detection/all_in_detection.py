import time
import os
import pyautogui
import sys
from PIL import Image

from all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river import determine_on_what_street
from all_steps_with_coordinates_new_laptop.step_7_detect_whos_turn_to_act.whos_turn_to_act import is_it_my_turn_to_act

import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


def all_in_white_card_detection():
	"""
	Easiest way is to scan myself, because on other people's cards, their cards before all-in has some white,
	so may not detect properly, but on me there is NO white if I am not all-in.
	"""
	# (LEFT, UPPER, RIGHT, LOWER).

	my_cards_white_detect_image_path = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/big_ss.png",
			region=(858, 1303, 155, 90))
	# my_cards_white_detect_image_path.show()
	my_cards_white_detect_image_path = f"{sys.path[0]}/photo_dump/big_ss.png"

	image = Image.open(my_cards_white_detect_image_path)
	pixels = list(image.getdata())
	individual_white_pix_count = 0
	for pixel in pixels:
		if all(pxl > 200 for pxl in pixel):
			individual_white_pix_count += 1
	if individual_white_pix_count >= 2500:
		return True
	return False


def all_in_white_card_stop_being_detection():
	"""
	Similar to function above, I use this to check when the all-in has finished.
	"""
	# (LEFT, UPPER, RIGHT, LOWER).

	my_cards_white_detect_image_path = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/big_ss.png",
			region=(858, 1303, 155, 90))
	# my_cards_white_detect_image_path.show()
	my_cards_white_detect_image_path = f"{sys.path[0]}/photo_dump/big_ss.png"

	image = Image.open(my_cards_white_detect_image_path)
	pixels = list(image.getdata())
	individual_white_pix_count = 0
	for pixel in pixels:
		if all(pxl > 200 for pxl in pixel):
			individual_white_pix_count += 1
	if individual_white_pix_count < 300:
		return True
	return False


def all_in_detection(stack_tracker_my_turn_on_flop, biggest_bet, my_position, guy_to_right_bet_size,
                     has_it_been_three_bet, my_action, street_we_are_on, streets_completed, fold_tracker, pot_size):
    """
    Two cases to cover: 
    1) IF I AM ALL-IN:
        it is my turn and I am calling or betting, and the call/bet amount is equal to or greater than my stack.
        Should go into a loop to simply wait until num/suit list is different, i.e. we are on next hand.
        Note that other players may not be all in yet, so you cannot rely on running any detection.

    2) OPPONENT IS ALL-IN
    """
    if street_we_are_on == 'on_river':
        return all_in_likely_detected(streets_completed, street_we_are_on)
    
    pos_of_players_not_folded = [pos for pos in fold_tracker if not fold_tracker[pos]]

    # When I am likely all-in
    if has_it_been_three_bet and biggest_bet > stack_tracker_my_turn_on_flop.get(my_position):
        return all_in_likely_detected(streets_completed, street_we_are_on)
    if guy_to_right_bet_size:
        if my_action == 'CALL':
            if biggest_bet * 1.5 > stack_tracker_my_turn_on_flop.get(my_position):
                return all_in_likely_detected(streets_completed, street_we_are_on)
        if my_action == 'BET':
            if biggest_bet * 4 > stack_tracker_my_turn_on_flop.get(my_position):
                return all_in_likely_detected(streets_completed, street_we_are_on)
    else:
        if my_action == 'BET':
            # TODO: See in old bot run 23; below was not being detected when it should have been;
            #   I changed the below a bit
            if all(pot_size * 3 >= stack_tracker_my_turn_on_flop[opp_pos] for opp_pos in
                   pos_of_players_not_folded):
                return all_in_likely_detected(streets_completed, street_we_are_on)
            elif all(biggest_bet >= stack_tracker_my_turn_on_flop[opp_pos] for opp_pos in
                     pos_of_players_not_folded):
                return all_in_likely_detected(streets_completed, street_we_are_on)
    return False


def all_in_likely_detected(streets_completed, street_we_are_on):
    """
    ****
    REMINDER: we only need to run this on flop and turn?

    Because on river it will just go into the next street, I THINK.
    It's on flop and turn where cards run out that misdetection happens.
    ****

    We are in here after I have acted, and determine on the most recent street that we are likely
    in a an all-in situation, i.e. either myself or everyone else in the pot or both.

    So every few seconds, scam for all-in;
    - CRUCIALLY, way I will detect is to take a screenshot and check if all but one stack for players not folded is 0.
    Then we know we are all in.
    This works because I've checked even if we are on turn, it takes ages for next street to come up, i.e. I have a lot
    of time.
    """
    # SPECIAL PROVISION ON RIVER, simply check if we are on flop,
    # if not and it is my turn to act, then break out.
    # This has been causing issues with the next hand quite often; where it would break so handling it here better.
    been_on_river = False
    count_log_river = 0
    while street_we_are_on == 'on_river':
        been_on_river = True
        if is_it_my_turn_to_act():
            # FIXED - what if it moves to the flop,
            # and it is my turn to act without finishing hand? it has happened recently
            street_we_are_on = determine_on_what_street()
            if street_we_are_on == 'on_flop':
                return True
            return False
        street_we_are_on = determine_on_what_street()
        if street_we_are_on == 'on_flop':
            return True
        if count_log_river == 0:
            print('On river, waiting for flop or my turn to act')
            logging.info('On river, waiting for flop or my turn to act')
        count_log_river += 1
        time.sleep(0.5)
    if been_on_river:
        count_log = 0
        while street_we_are_on == 'on_river':
            if count_log == 0:
                print('River has ended Waiting for flop')
                logging.info('River has ended Waiting for flop')
            street_we_are_on = determine_on_what_street()
            time.sleep(0.2)
            count_log += 1
        return True

    # So we remain in this loop to check if all-in has been detected until either it is my turn to act again (on current street)
    # Or the next street has been detected.
    while streets_completed[street_we_are_on]:
        if is_it_my_turn_to_act():
            # if we are all in, it will never be my turn to act, as there won't be
            # that yellow countdown running down.
            # Adding this in case we are NOT all in and it is my turn to act again.
            return False
        if all_in_white_card_detection():
            # CARDS are turned over here on flop or turn, so we wait until new hand detected based on same white detection
            print('All in white card has been detected, moving to detect NOT white right after')
            logging.info('All in white card has been detected, moving to detect NOT white right after')

            # Wait until new hand detected based on same white detection NOT being detected, and then simply move to new hand
            while not all_in_white_card_stop_being_detection():
                print('Waiting for all-in to be over by detecting NON WHITE on my hand')
                logging.info('Waiting for all-in to be over by detecting NON WHITE on my hand')
                time.sleep(1.5)
            return True
        time.sleep(2)
