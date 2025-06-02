"""
THE BELOW IS TO BE RUN ONCE PRE-FLOP.
Because this information doesn't change while we are in the same hand.

"""
import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import os
import pytesseract
import sys
from PIL import Image
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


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

def take_ss_and_determine_position():
    """
    This function takes a screenshot of the 6 different places the button can be,
    and determines what position we are in, relative to the button
    """
    # App coordinates
    big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
                                  region=(630, 448, 810, 1030))
    # big_ss.show()
    # breakpoint()

    # Grab stacks from each position in the ssAdd commentMore actions
    image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png")
    # (LEFT, UPPER, RIGHT, LOWER).

    # TODO: 4.84 was 484, but after adjusting it detected '.'
    stack_segments = [(193, 859, 224, 890),
                      (72, 713, 103, 742),
                      (115, 301, 147, 330),
                      (226, 59, 258, 90),
                      (471, 300, 503, 332),
                      (515, 713, 547, 743),
                      ]
    image_paths = []
    for pos,image_segment in enumerate(stack_segments, 1):
        # if pos == 6:
        cropped_im = image_all_stacks.crop(image_segment)
        # cropped_im.show()

        cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/button{pos}.png")
        cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/button{pos}.png"
        image_paths.append(cropped_im_path)

    # Return the player with the button
    for pos,image_path in enumerate(image_paths, 1):
        if determine_white_pixels(image_path):
            # Calculate which position the button is with
            # Remember, image_path1 is always me
            return 7 - pos

    return 'error_detecting_button'


# print(take_ss_and_determine_position())