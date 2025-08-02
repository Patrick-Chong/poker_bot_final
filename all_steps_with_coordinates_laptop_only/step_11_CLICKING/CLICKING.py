import pyautogui
import time
import logging
import sys
import os
from PIL import Image

from all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act import is_it_my_turn_to_act
from all_steps_with_coordinates_laptop_only.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live

logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


def bot_detection(top_left_image_path, top_right_image_path):
    pixels_top_left = list(top_left_image_path.getdata())
    pixels_top_right = list(top_right_image_path.getdata())
    black_left_detection = 0
    black_right_detection = 0

    for pixel in pixels_top_left:
        r, g, b, c = pixel
        # black pixels will have first three numbers all very low (less than 10, but > 0)
        if 0<r<10 and 0<g<10 and 0<b<10:
            black_left_detection += 1

    for pixel in pixels_top_right:
        r, g, b, c = pixel
        # black pixels will have first three numbers all very low (less than 10, but > 0)
        if 0<r<10 and 0<g<10 and 0<b<10:
            black_right_detection += 1

    if black_left_detection >= 800 or black_right_detection >= 800 :
        os.system("echo 'Bot detection has been hit, please solve the puzzle'")
        os.system("say 'Bot detection has been hit, please solve the puzzle'")
        logging.error(f'Bot detection has been hit flop_turn_river.py')
        print(f'Bot detection has been hit flop_turn_river.py')
        breakpoint()


def all_in_checker():
    """
    This is to capture instances where we are in the pot and it has gone all in, and the cards are being run out.

    The purpose is to avoid it complaining and saying out loud 'error has been hit, folding hand and moving onto next street'
    because there has been no error, and we should just wait for next hand.

    N.B. This can only happen if the action is a BET or a CALL.

    All possible scenarios:
    1) You go all-in yourself,
    2) Everyone has gone all in (N.B. there may be players behind you not all in yet)

    N.B. this may not capture ALL the scenarios, but will minimise it. And should capture most of it in theory.
    """


def click_fold_call_bet(action, my_SPR_before_any_betting, my_position, stack_tracker_my_turn,
                        check_raise_conditions_met=False, guy_to_right_bet_size=0,
                        expected_street=None, SPR_of_table_not_including_me={}, it_is_my_turn=False,
                        biggest_bet=0, pot_size=0, fold_tracker={}):
    """
    'action' argument will be one of three input strings: 'CALL', "FOLD", 'BET'.
    Note that Call/check and bet/raise are the same button, so just use the same name.
    This function will click on whatever 'action' tells us to click on.

    (R)!!
    An important note on check raise conditions.
    If I am check raising, it means I want to get it in.
    In check_raise_conditions_met I look at whether someone has bet, if they have, then I set check-raise
    to False, because it means I will be raising their bet anyway.
    And whether someone bets behind me or in front of me, the computer treats it the same.
    """

    # higest_SPR_of_other_players_in_pot use this and my_SPR_before_betting to make better decisions
    # As opp's SPR could be < 1, not just my SPR.
    if SPR_of_table_not_including_me:
        higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

    #### Consider changing action from BET to CHECK if check raise conditions are met.
    if action == 'BET' and check_raise_conditions_met:
        print('##### I AM CHECK RAISING, my_action set to CALL ######')
        logger.info('##### I AM CHECK RAISING, my_action set to CALL ######')
        action = 'CALL'  # this is a CHECK

    #### ONLY here if it is FOLDING because we have moved to older street OR something went wrong in detection
    if not it_is_my_turn:
        while not is_it_my_turn_to_act():
            if not check_if_my_cards_are_live():
                # Means I have folded! So nothing to click. Wait for next hand to start
                return
            print('#### click_fold_call_bet entered NOT from street analysis; waiting for my turn, then clicking CHECK or FOLD depending if someone has BET! #####')
            logger.info('#### click_fold_call_bet entered NOT from street analysis; waiting for my turn, then clicking CHECK or FOLD depending if someone has BET! #####')
            time.sleep(1)

        # Check if someone has BET, if they have, then FOLD. Otherwise, CALL/CHECK
        from all_steps_with_coordinates_laptop_only.step_3_stack_sizes.my_stack import get_stack_sizes_and_pot_size_and_fold_tracker
        (stack_tracker_start_of_street, pot_size, fold_tracker,
         is_pot_size_same_as_total_pot_size) = get_stack_sizes_and_pot_size_and_fold_tracker(my_position, first_run_stacks=None,
												                                             first_time_on_street=False)
        # N.B. if total_pot_size can't be detected then is_pot_size_same_as_total_pot_size defaults to False and we FOLD, which is a fail safe.
        if is_pot_size_same_as_total_pot_size:  # no one has BET
            print('#### click_fold_call_bet entered NOT from street analysis; no BETS detected so checking #####')
            logger.info('#### click_fold_call_bet entered NOT from street analysis; no BETS detected so checking #####')
            action = 'CALL'

    ### Run the clicking of whatever the action is determined to be
    if action == 'FOLD':
        pyautogui.moveTo(320, 790)
        pyautogui.write('9')
        time.sleep(2)
        # Sometimes, we need to click an additional 'yes'/'confirm'
        # pyautogui.moveTo(555, 605)  # coordinates are not right change it here
        # time.sleep(1.3)
        pyautogui.write('9')
        # check for bot detection - previously it ALWAYS popped up after I clicked fold
        # TODO: add it for new laptop; coordinates are same as old laptop,
        # but perhaps it works as is!
        top_left = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/top_left_bot_detect.png", region=(
            570, 280, 50, 50))
        top_right = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/top_right_bot_detect.png", region=(
            1200, 280, 50, 50))
        top_left_image_path = Image.open(f"{sys.path[0]}/photo_dump/top_left_bot_detect.png")
        top_right_image_path = Image.open(f"{sys.path[0]}/photo_dump/top_right_bot_detect.png")

        bot_detection(top_left_image_path, top_right_image_path)

    elif action == 'CALL':
        pyautogui.moveTo(480, 800)
        pyautogui.write('9')
        time.sleep(2)
        pyautogui.write('9')
        all_in_checker()

    elif action == 'BET':
        pyautogui.moveTo(610, 800)
        pyautogui.write('9')
        time.sleep(1.2)
        pyautogui.moveTo(610, 485)  # move to the POT button
        time.sleep(1.2)
        pyautogui.moveTo(610, 800)
        time.sleep(1.2)
        pyautogui.write('9')
        if not any(stack_tracker_my_turn[opp] for opp in stack_tracker_my_turn if not fold_tracker[opp]):
            # IF someone bets and it is less than pot, and your action is BET, it won't click CALL button!
            # TODO: this didn't work because stack_tracker_my_turn not detected correctly;
            # TODO: see dr18 14:39; add more scenarios here until it works!
            pyautogui.moveTo(480, 800)
            pyautogui.write('9')
            time.sleep(1.2)
            pyautogui.write('9')
        elif biggest_bet < pot_size:
            # The same scenario as above dr16 10:06
            pyautogui.moveTo(480, 800)
            pyautogui.write('9')
            time.sleep(1.2)
            pyautogui.write('9')
        # dr16_turn_scenario1 0:15; if action is BET and guy_to_right_bet_size=True => CLICK on the ALL-IN button (which is where the CALL button is)
        # N.B. initially I thought it might call instead of raise, but it won't, because above it is moving like it is betting first!
        elif guy_to_right_bet_size:
            pyautogui.moveTo(480, 800)
            pyautogui.write('9')
            time.sleep(1.2)
            pyautogui.write('9')
        all_in_checker()
    else:
        print(f'# The action is {action}; BET, CALL or FOLD was not detected for some reason')
        breakpoint()

# click_fold_call_bet('BET', 10)

# helpers:
# print(pyautogui.position())
# pyautogui.moveTo(555, 560)
