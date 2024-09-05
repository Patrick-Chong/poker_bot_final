import pyautogui
import time


def click_fold_call_bet(action, check_raise_hand_condition=False, check_raise_spr_conditions=False, guy_to_right_bet_size=0):
    """
    'action' argument will be one of three input strings: 'CALL', "FOLD", 'BET'.
    Note that Call/check and bet/raise are the same button, so just use the same name.
    This function will click on whatever 'action' tells us to click on.

    If check_raise flag is True.
    """
    if action == 'BET' and check_raise_hand_condition and check_raise_spr_conditions and not guy_to_right_bet_size:
        action = 'CALL'
    if action == 'BET' and guy_to_right_bet_size and check_raise_hand_condition and check_raise_spr_conditions:
        # this is if I check and someone bets, then I raise, which is the check-raise plan!
        action = 'BET'

    if action == 'FOLD':
        pyautogui.moveTo(320, 815)
        pyautogui.write('9')
        time.sleep(1.3)
        # Sometimes, we need to click an additional 'yes'/'confirm'
        pyautogui.moveTo(578, 588)  # coordinates are not right change it here
        pyautogui.write('9')

    elif action == 'CALL':
        pyautogui.moveTo(495, 815)
        pyautogui.write('9')

    elif action == 'BET':
        pyautogui.moveTo(635, 815)
        pyautogui.write('9')
        time.sleep(1.3)
        pyautogui.moveTo(535, 815)  # move to the POT button
        pyautogui.write('9')
        time.sleep(1.3)
        pyautogui.moveTo(635, 815)
        pyautogui.write('9')

    else:
        print(f'the action is {action}; BET, CALL or FOLD was not detected for some reason')
        breakpoint()

# click_fold_call_bet('BET')
# print(pyautogui.position())
