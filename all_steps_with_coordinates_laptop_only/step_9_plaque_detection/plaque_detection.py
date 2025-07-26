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


def detect_colour_of_my_button(plaque_path):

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
    # breakpoint()
    allin_call_check_bet = [pixels_first_and_third_twice_as_big_as_middle,
                            pixels_second_always_twice_as_large_as_firs_and_third,
                            pixels_third_bigger_than_first_and_second,
                            pixels_first_is_twice_as_big_as_second_and_third]

    max_pixel_count = max(allin_call_check_bet)
    if max_pixel_count <= 70:  # grey
        return 'grey'
    else:
        index_of_max_pixel = allin_call_check_bet.index(max_pixel_count)
        index_to_colour = {0: 'pink', 1: 'green', 2: 'blue', 3: 'orange'}
        # edge case for avatar with green hair, it always detects orange,
        # so set it to none when the hair is being detected (i.e. no plaque in
        # from of the player.
        if pixels_second_always_twice_as_large_as_firs_and_third > 200 and \
            pixels_first_is_twice_as_big_as_second_and_third > 200:
            return 'grey'
        if pixels_all_three_numbers_are_close_to_each_other >= 500:
            return 'grey'
        else:
            return index_to_colour[index_of_max_pixel]


def get_plaques(my_position, chips_detection):
    """
    crop_rectangle tuple represents
    (LEFT, UPPER, RIGHT, LOWER).

    LATER ADDING chips_detection:
    - This will be set any 'orange' player plaques to blue if no chips detected in fron tof them.
    Because there are times when avatars have orange on them and this gets detected as an orange plaque, incorrectly.
    (LEFT, UPPER, RIGHT, LOWER).
    """

    big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/card1.png", region=(
        615, 302, 630, 1010))
    # big_ss.show()

    # Grab stacks from each position in the ss
    image_all_plaques = Image.open(f"{sys.path[0]}/photo_dump/card1.png")
    # (LEFT, UPPER, RIGHT, LOWER).
    stack_segments = [(220, 891,303, 918),  # my plaque
                      (3, 608,82, 633),  # guy to my left
                      (51, 225,124, 247),  # guy to his left going clockwise
                      (231, 1,302, 22),
                      (468, 225,541, 247),
                      (510, 608,589, 633),
                      ]
    pointer = my_position
    player_plaques = dict()
    for pos, plaque in enumerate(stack_segments):
        # if pos == 0:
        # start with my stack and go round clockwise
        cropped_im = image_all_plaques.crop(plaque)
        # cropped_im.show()
        # breakpoint()
        cropped_im.save(f"{sys.path[0]}/photo_dump/plaque{pos}.png")
        cropped_im_path = f"{sys.path[0]}/photo_dump/plaque{pos}.png"
        # cropped_im_path = f"{sys.path[0]}/photo_dump/plaque0.png"

        colour_of_plaque = detect_colour_of_my_button(cropped_im_path)

        player_plaques[pointer] = colour_of_plaque
        pointer += 1
        pointer %= 7
        if pointer == 0:
            pointer = 1

    # N.B. First index in colour_of_plaques is always my plaque, then it's
    # guy to my left, then two to my left, and so on going round clockwise
    # Below I detect any oranges where there are no chips in front of them
    for pos in player_plaques:
        # if player_plaque is orange, but no chips in front of them, set it to blue, and SAY SOMETHING OUT LOUD
        if player_plaques[pos] == 'orange' and not chips_detection.get(pos):
            player_plaques[pos] = 'blue'
            # TODO: think about removing below, dont need to say it out loud
            # os.system(f"echo 'AN orange player plaque was detected without chips in front of player {pos},"
            #           f"setting their plaque to blue.'")
            # os.system(f"say 'AN orange player plaque was detected without chips in front of player {pos},"
            #           f"setting their plaque to blue.'")

    return player_plaques


# Note that when running this script in isolation the below will set every stack that cannot be detected (i.e. an empty seat) it will set it to
# the value of an existing stack that is in the hand.
# player_plaques = get_plaques(3, {})
# print(detect_colour_of_my_button(player_plaques))
# print(player_plaques)
