import pyautogui
import time
import sys



from pynput.mouse import Button, Controller




def click_fold_call_bet(action): 
	"""
	'action' argument will be one of three input strings: 'CALL', "FOLD", 'BET'.

	Note that Call/check and bet/raise are the same button, so just use the same name. 

	This function will click on whatever 'action' tells us to click on.

	"""

	# Bet button position: (x=536, y=869)
	# Call button position: (x=379, y=868)
	# Fold button position: (x=213, y=866)

	# If the action is 'Fold' here,
	# Check here if there is a 'Check' button, because it means that we want to Fold even if checked behind us
	# Could be because of a misdetect, but we want to fold regardless
	# But it pops up with something saying 'are you sure you want to Fold'
	# Need to hit 'yes'/'confirm'
	# AFTER SOME THOUGHT, BETTER APPROACH - click on that button anyway! Even if there is no check options - no harm in doing this.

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
