"""
THE BELOW IS TO BE RUN ONCE PRE-FLOP.
Because this information doesn't change while we are in the same hand.

"""
import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import os
import sys
from PIL import Image
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


class CheckChips:

    @staticmethod
    def determine_if_chips_detected(pos):
        """
        R G B values compared to each other very similar between blue chips and dark/black felt.

        However, blue chips values are much higher R G B compared to black.
        """
        image = Image.open(pos)
        # image.show()
        pixels = list(image.getdata())

        # breakpoint()
        all_colour_high_val = 0
        for pixel in pixels:
            # R,G,B
            # breakpoint()
            R,G,B,T = pixel
            if B >= 70 and G >= 70 and R >= 70:
                all_colour_high_val += 1
        # breakpoint()
        if all_colour_high_val >= 200:
            return True

        return False

    @staticmethod
    def detect_chips_in_front_of_players(my_position):
        """
        Function will simply return True if there are chips
        in front of the player else False.

        crop_rectangle tuple represents
        (LEFT, UPPER, RIGHT, LOWER).
        """
        chips_detection = dict()

        # my position
        pos1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos1.png", region=(
            893, 1094, 33, 32))
        pos1_path = f"{sys.path[0]}/photo_dump/pos1.png"
        # guy one to my left
        pos2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos2.png", region=(
            726, 1035, 33, 29))
        pos2_path = f"{sys.path[0]}/photo_dump/pos2.png"
        # guy two to my left
        pos3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos3.png", region=(
            768, 640, 30, 30))
        pos3_path = f"{sys.path[0]}/photo_dump/pos3.png"
        # guy top of screen
        pos4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos4.png", region=(
            985, 447, 27, 27))
        pos4_path = f"{sys.path[0]}/photo_dump/pos4.png"
        # guy top of screen + 1
        pos5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos5.png", region=(
            1027, 644, 29, 25))
        pos5_path = f"{sys.path[0]}/photo_dump/pos5.png"
        # guy top of screen + 2
        pos6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos6.png", region=(
            1062, 1038, 29, 28))
        pos6_path = f"{sys.path[0]}/photo_dump/pos6.png"
        pos_path = [pos1_path, pos2_path, pos3_path, pos4_path, pos5_path, pos6_path]

        # pos1.show()
        # pos2.show()
        # pos3.show()
        # pos4.show()
        # pos5.show()
        # pos6.show()

        # for debugging single path
        # pos_path = [pos4_path]

        pointer = my_position
        pointer %= 7
        if pointer == 0:
            pointer = 1
        for pos in pos_path:
            # pos1 will always be me
            chips_detection[pointer] = CheckChips.determine_if_chips_detected(pos)
            pointer = pointer % 7

            # To adjust for the fact that modulo has 0 but my positions start from 1
            pointer += 1
            pointer %= 7
            if pointer == 0:
                pointer = 1

        return chips_detection




# CC = CheckChips()
# print(CC.detect_chips_in_front_of_players(6))
