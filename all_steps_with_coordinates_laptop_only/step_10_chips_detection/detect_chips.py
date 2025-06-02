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

        big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/card1.png", region=(
        640, 450, 570, 870))
        # big_ss.show()

        # Grab stacks from each position in the ss
        image_all_plaques = Image.open(f"{sys.path[0]}/photo_dump/card1.png")
        # (LEFT, UPPER, RIGHT, LOWER).
        stack_segments = [(254, 642,286, 675),  # my plaque
                          (87, 584,116, 610),  # guy to my left
                          (129, 191, 154, 212),  # guy to his left going clockwise
                          (343, 0,367, 20),
                          (385, 190, 412, 212),
                          (424, 586,449, 608),
                          ]
        pointer = my_position
        pointer %= 7
        if pointer == 0:
            pointer = 1
        for pos, plaque in enumerate(stack_segments, 1):
            # if pos == 6:
            # start with my stack and go round clockwise
            cropped_im = image_all_plaques.crop(plaque)
            # cropped_im.show()
            cropped_im.save(f"{sys.path[0]}/photo_dump/chips{pos}.png")
            cropped_im_path = f"{sys.path[0]}/photo_dump/chips{pos}.png"
            # cropped_im_path = f"{sys.path[0]}/photo_dump/plaque0.png"

            chips_detection[pointer] = CheckChips.determine_if_chips_detected(cropped_im_path)

            pointer += 1
            pointer %= 7
            if pointer == 0:
                pointer = 1

        return chips_detection




# CC = CheckChips()
# print(CC.detect_chips_in_front_of_players(6))
