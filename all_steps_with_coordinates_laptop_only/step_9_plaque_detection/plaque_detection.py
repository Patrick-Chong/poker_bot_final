import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
from PIL import Image
import pytesseract
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')


def detect_colour_of_my_button(all_plaque_paths):
    colour_of_plaques = []
    for plaque_path in all_plaque_paths:
        # image_path = f"{sys.path[0]}/photo_dump/all_in.png"

        # im = Image.open(image_path)
        # im.show()
        ss = Image.open(plaque_path)

        pixels = list(ss.getdata())
        pixels_first_and_third_twice_as_big_as_middle = 0  # all_in (pink)
        pixels_second_always_twice_as_large_as_firs_and_third = 0  # call (green)
        pixels_second_and_third_twice_as_big_as_first = 0  # check (blue)
        pixels_first_is_twice_as_big_as_second_and_third = 0  # bet/raise (orange)

        for pixel in pixels:
            R,G,B,C = pixel
            if R > G*2 and B > G* 2:
                pixels_first_and_third_twice_as_big_as_middle += 1
            if G > R*2 and G > B*2:
                pixels_second_always_twice_as_large_as_firs_and_third += 1
            if G > R*2 and B > R*2:
                pixels_second_and_third_twice_as_big_as_first += 1
            if R > G and R > B:
                pixels_first_is_twice_as_big_as_second_and_third += 1

        allin_call_check_bet = [pixels_first_and_third_twice_as_big_as_middle,
                                pixels_second_always_twice_as_large_as_firs_and_third,
                                pixels_second_and_third_twice_as_big_as_first,
                                pixels_first_is_twice_as_big_as_second_and_third]

        max_pixel_count = max(allin_call_check_bet)
        index_of_max_pixel = allin_call_check_bet.index(max_pixel_count)
        index_to_colour = {0: 'pink', 1: 'green', 2: 'blue', 3: 'orange'}
        colour_of_plaques.append(index_to_colour[index_of_max_pixel])
        return colour_of_plaques


def get_plaques():
    """
    crop_rectangle tuple represents
    (LEFT, UPPER, RIGHT, LOWER).
    """
    stack_tracker = dict()
    # App coordinates

    # my stack
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque1.png", region=(875, 1383, 77, 30))
    plaque1_path = f"{sys.path[0]}/photo_dump/plaque1.png"
    # guy to my left
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque2.png", region=(618, 910, 79, 25))
    plaque2_path = f"{sys.path[0]}/photo_dump/plaque2.png"
    # guy two to my left
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque3.png", region=(665, 528, 77, 21))  # to do
    plaque3_path = f"{sys.path[0]}/photo_dump/plaque3.png"
    # guy top of screen
    # two ss for guy top of screen as detection fails only on this seat, sometimes
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque4.png", region=(846, 302, 71, 22))
    plaque4_path = f"{sys.path[0]}/photo_dump/plaque4.png"
    # top of screen + 1
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque5.png", region=(1082, 528, 76, 23))
    plaque5_path = f"{sys.path[0]}/photo_dump/plaque5.png"
    # top of screen + 2
    pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque6.png", region=(1125, 910, 76, 21))
    plaque6_path = f"{sys.path[0]}/photo_dump/plaque6.png"

    # plaque1.show() my plaque
    # plaque2.show()  # done
    # plaque3.show()  # done
    # plaque4.show()
    # plaque5.show()  # done
    # plaque6.show()  # done

    all_plaque_paths = [plaque1_path, plaque2_path, plaque3_path, plaque4_path, plaque5_path, plaque6_path]

    # this function will return the colour, e.g. orange, green, blue, grey, etc.
    # of each plaque, in the same order that it is passed in
    colour_of_plaques = detect_colour_of_my_button(all_plaque_paths)
    player_plaques = dict()

    # Add my plaque to my position
    player_plaques[my_position] = colour_of_plaques[0]

    pointer = my_position + 1  # points to guy to my left!
    pointer %= 7
    if pointer == 0:
        pointer = 1
    # N.B. First index in colour_of_plaques is always my plaque, then it's
    # guy to my left, then two to my left, and so on going round clockwise
    for colour in colour_of_plaques[1:]:
        player_plaques[pointer] = colour
        pointer += 1
        pointer %= 7
        if pointer == 0:
            pointer = 1

    return player_plaques


# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# print(get_plaques(4, {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 6))

# print(detect_colour_of_my_button())
