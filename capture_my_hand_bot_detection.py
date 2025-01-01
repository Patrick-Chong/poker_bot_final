
import sys
from PIL import Image
import pytesseract
import pyautogui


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

    ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/my_hand_during_bot_detection.png",
                                         region=(509, 124, 148, 34))

    ss_of_my_hand.show()



generate_num_list_from_my_hand()
