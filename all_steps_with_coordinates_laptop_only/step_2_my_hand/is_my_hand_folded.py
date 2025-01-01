import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
import numpy as np
import os
from PIL import ImageChops, Image
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


def calcdiff(im1_path, im2_path):
    im1 = Image.open(im1_path)
    im2 = Image.open(im2_path)
    dif = ImageChops.difference(im1, im2)

    return np.mean(np.array(dif))

    # comparing blacked out and non-blacked out, difference = 78ish
    # comparing blacked out and blacked out, difference = 2ish

    # times when no cards in front of me, difference is 23ish


def check_bot_detection():
    """
    When bot detection is up, it blocks my cards with a yellow tick.
    My cards as in in the top bar where it shows the 4 tables.
    So I take a screenshot of that and do a comparison, and if that is identified,
    then I know bot detection is in place.
    """
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/my_hand.png",region=(509, 124, 148, 34))
    ss_of_my_hand = f"{sys.path[0]}/photo_dump/my_hand.png"
    ss_of_my_hand_with_bot_detection = f"{sys.path[0]}/photo_dump/my_hand_bot_detection.png"

    if calcdiff(ss_of_my_hand, ss_of_my_hand_with_bot_detection) >= 50:  # Need to change this 50 to something once I got the real picturee
        return True
    return False

def check_if_my_cards_are_live():
    """
    This function is simply to check whether my current hand is live - it will do
    this by looking at whether my cards are greyed out or not.
    It will return True if my hand is alive.

    To do this, take a pic of the non-blacked out hand and one of the blacked-out hand
    and do comparisons, just like with the button, can set a degree of accuracy.
    """
    # app coordinates
    ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_my_hand.png", region=(
        1020, 1275, 400, 400))
    # ss.show()
    ss_of_my_hand = f"{sys.path[0]}/photo_dump/ss_of_my_hand.png"
    my_hand_blacked_out = f"{sys.path[0]}/photo_dump/my_hand_blacked_out.png"
    # screenshot.show()

    if calcdiff(ss_of_my_hand, my_hand_blacked_out) >= 50: 
        return True
    else:
        # CHECK FOR BOT DETECTION  - not completed yet, after completed uncomment below
        # is_bot_detection_on = check_bot_detection()
        # if is_bot_detection_on:
        #     os.system("echo 'Bot detection has been hit, please solve the puzzle'")
        #     os.system("say 'Bot detection has been hit, please solve the puzzle'")
        #     logging.error(f'Bot detection has been hit flop_turn_river.py')
        #     print(f'Bot detection has been hit flop_turn_river.py')
        #     raise Exception('Bot detection has been hit in flop_turn_river.py')

        return False

# print(check_if_my_cards_are_live())
