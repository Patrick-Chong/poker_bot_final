"""
THE BELOW IS TO BE RUN ONCE PRE-FLOP.
Because this information doesn't change while we are in the same hand.

"""
import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
from poker_bot_final.get_static_info_pre_flop import MyPositionClass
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


class MyPositionClass:
    """
    All this class does is identify my position.
    """

    @staticmethod
    def determine_white_pixels(pos):
        image = Image.open(pos)
        pixels = list(image.getdata())
        white_pix_count = 0

        for pixel in pixels:
            # if more than 2 of RGB are greater than 245, then it is a white pix
            individual_white_pix_count = 0
            for individual_pixel in pixel:
                if individual_pixel >= 245:
                    individual_white_pix_count += 1
            if individual_white_pix_count >= 3:
                white_pix_count += 1
            if white_pix_count >= 100:
                # this is the button image, we have found the button
                return True
        return False

    @staticmethod
    def take_ss_and_determine_position():
        """
        This function takes a screenshot of the 6 different places the button can be,
        and determines what position we are in, relative to the button
        """
        # my position
        pos1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos1.png", region=(798, 1251, 32, 32))
        pos1_path = f"{sys.path[0]}/photo_dump/pos1.png"
        # guy one to my left
        pos2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos2.png", region=(
            681, 1109, 32, 32))
        pos2_path = f"{sys.path[0]}/photo_dump/pos2.png"
        # guy two to my left
        pos3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos3.png", region=(723, 710, 32, 32))
        pos3_path = f"{sys.path[0]}/photo_dump/pos3.png"
        # guy top of screen
        pos4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos4.png", region=(830, 478, 32, 32))
        pos4_path = f"{sys.path[0]}/photo_dump/pos4.png"
        # guy top of screen + 1
        pos5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos5.png", region=(1068, 711, 32, 32))
        pos5_path = f"{sys.path[0]}/photo_dump/pos5.png"
        # guy top of screen + 2
        pos6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/pos6.png", region=(1109, 1109, 32, 32))
        pos6_path = f"{sys.path[0]}/photo_dump/pos6.png"
        pos_path = [pos1_path, pos2_path, pos3_path, pos4_path, pos5_path, pos6_path]

        # pos1.show()
        # pos2.show()
        # pos3.show()
        # pos4.show()
        # pos5.show()
        # pos6.show()
        button_with = None
        for pos in pos_path:
            if MyPositionClass.determine_white_pixels(pos):
                button_with = pos
        if not button_with:
            os.system("echo 'Button was not detected please look'")
            os.system("say 'Button was not detected please look'")
            raise Exception('Button was not detected, it could be because someone left table - '
                            'but button should only be misdetected one time in this case the '
                            'very next hand')
        if button_with == pos1_path:
            return 6
        elif button_with == pos2_path:
            return 5
        elif button_with == pos3_path:
            return 4
        elif button_with == pos4_path:
            return 3
        elif button_with == pos5_path:
            return 2
        elif button_with == pos6_path:
            return 1


# MPC = MyPositionClass()
# print(MPC.take_ss_and_determine_position())
