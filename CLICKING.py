import pyautogui
import time



# print(pyautogui.position()) # tells you the position of where your mouse currently is on screen.

# pyautogui.moveTo(536, 869) # used to move the mouse to this point, the third arg is the number of second to get to that position, 
#                            # nothing is passed, the mouse moves there instantaneously.

# pyautogui.dragTo(100, 200, button='left') # drag mouse to X of 100, Y of 200 while holding down left mouse button

# pyautogui.click() # click the mouse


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
		pyautogui.click(x=320, y=815, clicks=2, interval=0.5)
		# Sometimes, we need to click an additional 'yes'/'confirm'
		pyautogui.click(x=593, y=591, clicks=2, interval=0.5)

	elif action == 'CALL': 
		pyautogui.moveTo(495, 815)
		pyautogui.click(x=495, y=815, clicks=2, interval=0.5)

	elif action == 'BET': 
		pyautogui.moveTo(635, 815)
		pyautogui.moveTo(635, 815)
		time.sleep(0.5)
		pyautogui.click(x=635, y=815, clicks=2, interval=0)  # only can click on this one time
		time.sleep(0.5)
		pyautogui.moveTo(535, 815)  # move to the POT button
		pyautogui.moveTo(535, 815)
		pyautogui.moveTo(535, 815)
		pyautogui.click(x=535, y=815, clicks=2, interval=0)
		time.sleep(0.5)
		pyautogui.moveTo(635, 815)
		pyautogui.click(x=635, y=815, clicks=2, interval=0)

	else: 
		print(f'the action is {action}; BET, CALL or FOLD was not detected for some reason')
		breakpoint()

# print(click_fold_call_bet('BET'))
