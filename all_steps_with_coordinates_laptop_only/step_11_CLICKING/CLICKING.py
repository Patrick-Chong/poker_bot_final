import pyautogui
import time
import logging
import sys
import os
from PIL import Image
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')

from all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river import FlopTurnRiver

ftr = FlopTurnRiver()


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
        raise Exception('Bot detection has been hit in flop_turn_river.py')


def click_fold_call_bet(action, my_SPR_before_any_betting, my_position, player_plaques={},
                        check_raise_conditions_met=False, guy_to_right_bet_size=0,
                        expected_street=None, SPR_of_table_not_including_me={}
                        ):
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
    if action == 'FOLD':
        pyautogui.moveTo(320, 765)
        pyautogui.write('9')
        time.sleep(2)
        # Sometimes, we need to click an additional 'yes'/'confirm'
        pyautogui.moveTo(555, 587)  # coordinates are not right change it here
        time.sleep(1.3)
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
    else:

        if SPR_of_table_not_including_me:
            higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

        # if action == 'BET':
        #     os.system("echo 'BETTING please look!'")
        #     os.system("say 'BETTING please look'")
        # if guy_to_right_bet_size and action == 'CALL':
        #     os.system("echo 'Calling a BET please look!'")
        #     os.system("say 'Calling a BET please look'")

        # higest_SPR_of_other_players_in_pot use this and my_SPR_before_betting to make better decisions
        # As opp's SPR could be < 1, not just my SPR.
        if SPR_of_table_not_including_me:
            higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

        if action == 'BET' and check_raise_conditions_met:
            if my_SPR_before_any_betting <= 1.99 or higest_SPR_of_other_players_in_pot <= 1.99:
                # my_SPR is too low to CR, just bet, it is most likely going to go in
                action = 'BET'
            else:
                print('##### I AM CHECK RAISING, HENCE THE CHECK HERE######')
                logger.info('##### I AM CHECK RAISING, HENCE THE CHECK HERE ######')
                action = 'CALL'  # this is a CHECK

        # If my SPR or highest opp SPR is <= 2.2 and I BET and someone raised, just get it in, SPR too shallow.
        # If I don't add this, sometimes it will FOLD which is incorrect
        if my_SPR_before_any_betting <= 2.2 or higest_SPR_of_other_players_in_pot <= 2.2:
            if player_plaques[my_position] == 'orange':
                action = 'BET'

        elif action == 'CALL':
            pyautogui.moveTo(480, 775)
            pyautogui.write('9')
            time.sleep(2)
            pyautogui.write('9')

        elif action == 'BET':
            pyautogui.moveTo(610, 775)
            pyautogui.write('9')
            time.sleep(1.4)
            pyautogui.moveTo(600, 465)  # move top of the chips pile
            time.sleep(1.8)
            pyautogui.moveTo(610, 775)
            time.sleep(1.4)
            pyautogui.write('9')
            # Edge case: if someone is all-in for less than pot and it is just me and that player
            # Then only a 'call' button is present! And if code says BET it doesn't hit that call button
            # so adding this to click on that 'call' button
            # see bot_run83_scenario2 on turn
            if any(player_plaques[plaque]=='pink' for plaque in player_plaques):
                pyautogui.moveTo(480, 775)  # move to the CALL button
                pyautogui.write('9')
                time.sleep(1.2)
                pyautogui.write('9')

        else:
            print(f'# The action is {action}; BET, CALL or FOLD was not detected for some reason')
            breakpoint()

# click_fold_call_bet('BET', 10)

# helpers:
# print(pyautogui.position())
# pyautogui.moveTo(607, 460)
