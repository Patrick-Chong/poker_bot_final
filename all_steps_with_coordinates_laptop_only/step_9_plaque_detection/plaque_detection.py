import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
import sys
import os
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
        # breakpoint()
        # image_path = f"{sys.path[0]}/photo_dump/all_in.png"

        # im = Image.open(image_path)
        # im.show()
        ss = Image.open(plaque_path)

        pixels = list(ss.getdata())
        pixels_first_and_third_twice_as_big_as_middle = 0  # all_in (pink)
        pixels_second_always_twice_as_large_as_firs_and_third = 0  # call (green)
        pixels_third_bigger_than_first_and_second = 0  # check (blue)
        pixels_first_is_twice_as_big_as_second_and_third = 0  # bet/raise (orange)
        pixels_all_three_numbers_are_close_to_each_other = 0

        for pixel in pixels:
            R,G,B,C = pixel
            if R > G*2 and B > G* 2:
                pixels_first_and_third_twice_as_big_as_middle += 1
            if G > R*2 and G > B*2:
                pixels_second_always_twice_as_large_as_firs_and_third += 1
            if G > R*2 and B > R*2:
                pixels_third_bigger_than_first_and_second += 1
            if R > G and R > B and abs(R-G) > 4 and abs(G-B) > 4:
                pixels_first_is_twice_as_big_as_second_and_third += 1
            if abs(R-G) <= 20 and abs(G-B) <= 20:
                pixels_all_three_numbers_are_close_to_each_other += 1

        allin_call_check_bet = [pixels_first_and_third_twice_as_big_as_middle,
                                pixels_second_always_twice_as_large_as_firs_and_third,
                                pixels_third_bigger_than_first_and_second,
                                pixels_first_is_twice_as_big_as_second_and_third]

        max_pixel_count = max(allin_call_check_bet)
        if max_pixel_count <= 70:  # grey
            colour_of_plaques.append('grey')
        else:
            index_of_max_pixel = allin_call_check_bet.index(max_pixel_count)
            index_to_colour = {0: 'pink', 1: 'green', 2: 'blue', 3: 'orange'}
            # edge case for avatar with green hair, it always detects orange,
            # so set it to none when the hair is being detected (i.e. no plaque in
            # from of the player.
            if pixels_second_always_twice_as_large_as_firs_and_third > 200 and \
                pixels_first_is_twice_as_big_as_second_and_third > 200:
                colour_of_plaques.append('grey')
                continue
            if pixels_all_three_numbers_are_close_to_each_other >= 500:
                colour_of_plaques.append('grey')
            else:
                colour_of_plaques.append(index_to_colour[index_of_max_pixel])

    return colour_of_plaques


def get_plaques(my_position, chips_detection):
    """
    crop_rectangle tuple represents
    (LEFT, UPPER, RIGHT, LOWER).

    LATER ADDING chips_detection:
    - This will be set any 'orange' player plaques to blue if no chips detected in fron tof them.
    Because there are times when avatars have orange on them and this gets detected as an orange plaque, incorrectly.
    """
    stack_tracker = dict()
    # App coordinates

    # my plaque
    plaque1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque1.png", region=(838, 1193, 77, 26))
    plaque1_path = f"{sys.path[0]}/photo_dump/plaque1.png"
    # guy to my left
    plaque2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque2.png", region=(618, 910, 78, 24))
    plaque2_path = f"{sys.path[0]}/photo_dump/plaque2.png"
    # guy two to my left
    plaque3 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque3.png", region=(665, 528, 74, 21))  # to do
    plaque3_path = f"{sys.path[0]}/photo_dump/plaque3.png"
    # guy top of screen
    # two ss for guy top of screen as detection fails only on this seat, sometimes
    plaque4 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque4.png", region=(846, 302, 71, 22))
    plaque4_path = f"{sys.path[0]}/photo_dump/plaque4.png"
    # top of screen + 1
    plaque5 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque5.png", region=(1082, 528, 76, 23))
    plaque5_path = f"{sys.path[0]}/photo_dump/plaque5.png"
    # top of screen + 2
    plaque6 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/plaque6.png", region=(1125, 910, 76, 21))
    plaque6_path = f"{sys.path[0]}/photo_dump/plaque6.png"

    # plaque1.show()
    # plaque2.show()
    # plaque3.show()
    # plaque4.show()
    # plaque5.show()
    # plaque6.show()

    # plaque1_path = f"{sys.path[0]}/photo_dump/check.png"
    # plaque2_path = f"{sys.path[0]}/photo_dump/fold.png"
    # plaque3_path = f"{sys.path[0]}/photo_dump/all_in.png"
    # plaque4_path = f"{sys.path[0]}/photo_dump/call.png"
    # plaque5_path = f"{sys.path[0]}/photo_dump/bet.png"
    # plaque6_path = f"{sys.path[0]}/photo_dump/fold.png"
    all_plaque_paths = [plaque1_path, plaque2_path, plaque3_path, plaque4_path, plaque5_path, plaque6_path]
    # all_plaque_paths = [plaque3_path]  # for debugging individual plaques

    # this function will return the colour, e.g. orange, green, blue, grey, etc.
    # of each plaque, in the same order that it is passed in
    # e.g. ['blue', 'grey', 'pink', 'green', 'orange', 'grey']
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
        # if player_plaque is orange, but no chips in front of them, set it to blue, and SAY SOMETHING OUT LOUD
        if colour == 'orange' and not chips_detection.get(pointer):
            player_plaques[pointer] = 'blue'
            # os.system("echo 'AN orange player plaque was detected without chips in front of player'")
            # os.system("say 'AN orange player plaque was detected without chips in front of player'")

        pointer += 1
        pointer %= 7
        if pointer == 0:
            pointer = 1

    return player_plaques


# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# player_plaques = get_plaques(2)
# print(detect_colour_of_my_button(player_plaques))
# print(player_plaques)
