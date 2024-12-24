import pyautogui
import time
import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')

from poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river import FlopTurnRiver

ftr = FlopTurnRiver()


def click_fold_call_bet(action, my_SPR_before_any_betting,
                        check_raise_conditions_met=False, guy_to_right_bet_size=0,
                        expected_street=None):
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
    # ADD BELOW BACK OR ADD IT SOMEWHERE ELSE, IT IS A BIT AWKWARD HERE
    # COMMENTING IT OUT FOR NOW
    # final check to see we are on expected street before taking action
    # if expected_street != ftr.determine_on_what_street():
    #     print(f'expected_street looks liek: {expected_street}')
    #     print(f'ftr.determine_on_what_street() looks liek: {ftr.determine_on_what_street()}')
    #     # FOLDING
    #     pyautogui.moveTo(320, 815)
    #     pyautogui.write('9')
    #     time.sleep(1.3)
    #     # Sometimes, we need to click an additional 'yes'/'confirm'
    #     pyautogui.moveTo(578, 588)  # coordinates are not right change it here
    #     pyautogui.write('9')
    #     raise Exception("We were about to click FOLD/CALL/BET but street_we_are_on != ftr.determine_on_what_street()")

    if action == 'BET' and check_raise_conditions_met:
        if my_SPR_before_any_betting <= 1.99:  # my_SPR is too low to CR, just bet, it is most likely going to go in
            action = 'BET'
        else:
            print('CHECK RAISING!!!')
            logger.info('CHECK RAISING!!!')
            action = 'CALL'  # this is a CHECK

    if action == 'FOLD':
        pyautogui.moveTo(320, 765)
        pyautogui.write('9')
        time.sleep(1.3)
        # Sometimes, we need to click an additional 'yes'/'confirm'
        pyautogui.moveTo(555, 560)  # coordinates are not right change it here
        time.sleep(1.3)
        pyautogui.write('9')

    elif action == 'CALL':
        pyautogui.moveTo(480, 775)
        pyautogui.write('9')
        time.sleep(1.3)
        pyautogui.write('9')

    elif action == 'BET':
        pyautogui.moveTo(610, 775)
        pyautogui.write('9')
        time.sleep(1.3)
        pyautogui.moveTo(480, 775)  # move to the POT button
        time.sleep(1.3)
        pyautogui.moveTo(610, 775)
        time.sleep(1.3)
        pyautogui.write('9')

    else:
        print(f'the action is {action}; BET, CALL or FOLD was not detected for some reason')
        breakpoint()

# click_fold_call_bet('BET', 10)
# print(99pyautogui.position())

# pyautogui.moveTo(555, 560)
