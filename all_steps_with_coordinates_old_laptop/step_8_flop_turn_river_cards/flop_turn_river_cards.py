import logging
import sys
from PIL import Image
import pytesseract
import pyautogui
import time
import os
from pytesseract import pytesseract

from all_steps_with_coordinates_old_laptop.step_5_all_in_detection.all_in_detection import all_in_white_card_detection

logging.basicConfig(filename='../../test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


class TheFlop:

    def __init__(self, flop1=None, flop2=None):
        if flop1 is not None and flop2 is not None:
            self.flop1 = flop1
            self.flop2 = flop2
        else:
            self.flop1, self.flop2 = self.organise_flop()

    def organise_flop(self):
        """
        flop_nums = [[13, 2, 6], [14, 12, 8]]
        flop_suits = [['H', 'H', 'C'], ['D', 'D', 'C']]

        we are returning:
        flop1 = [[13, 'H'], [6, 'C'], [2, 'H']]
        flop2 = [[14, 'D'], [12, 'D'], [8, 'C']]
        """
        flop1, flop2 = TheFlop.detect_flop_nums_and_suit()
        flop1 = list(map(list,sorted(flop1, key=lambda x: x[0], reverse=True)))  # Sorting from largest to smallest, hence reverse=True
        flop2 = list(map(list,sorted(flop2, key=lambda x: x[0], reverse=True)))  # Sorting from largest to smallest, hence reverse=True
        return flop1, flop2

    @staticmethod
    def number_corrector(num_list_or_turn_or_river_num):
        """
        Sometimes the number recogniser reads the number slightly wrong and takes it as a letter.
        I'll map some of the common examples here so that we can correct it, and add to it as I run it on
        many different scenarios.
        """
        misdetected_board = False
        valid_nums = {'1', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'}
        corrector = {'T': '7', '1': '10', 'v': '7', 'g': '9', 'c': '9', 'S': '6', 'f': '9', 'a': '7', '&': '8',
                     'i': '6', 'Ty': '7', 're':'7', 'v4':'7', 'V4':'7', 've':'7', 'if':'7', 'vA':'7', 't':'7',
                     'rs':'7', 'ri':'7'}
        # flop
        if isinstance(num_list_or_turn_or_river_num, list):
            for pos, i in enumerate(num_list_or_turn_or_river_num):
                if i not in valid_nums:
                    if i in corrector:
                        num_list_or_turn_or_river_num[pos] = corrector[i]
                    else:
                        if i not in valid_nums:
                            misdetected_board = True
                            break
        # turn and river card
        else:
            if num_list_or_turn_or_river_num in corrector:
                num_list_or_turn_or_river_num = corrector[num_list_or_turn_or_river_num]
            elif num_list_or_turn_or_river_num not in valid_nums:
                misdetected_board = True
        return num_list_or_turn_or_river_num, misdetected_board

    @staticmethod
    def convert_j_q_k_a(num_list_or_turn_or_river_card):
        """
        I will catch any misdetection in this function, for the flop, turn and river.

        N.B. I cannot raise an Exception or just try/except because this breaks the flow of the code.
        """
        j_q_k_a_converter = {'J': '11', 'Q': '12', 'K': '13', 'A': '14'}
        all_acceptable_nums = ['2', '3', '4', '5', '6', '7', '8', '9', '10']
        misdetected_card = False

        # We go into this if statement if we are on the flop
        if isinstance(num_list_or_turn_or_river_card, list):
            for pos, i in enumerate(num_list_or_turn_or_river_card):
                if i in j_q_k_a_converter:
                    num_list_or_turn_or_river_card[pos] = j_q_k_a_converter.get(i)
                elif i in all_acceptable_nums:
                    pass
                else:
                    misdetected_card = True
        # We are in this else statement if we are on the turn
        else:
            if num_list_or_turn_or_river_card in j_q_k_a_converter:
                num_list_or_turn_or_river_card = j_q_k_a_converter.get(num_list_or_turn_or_river_card)
            elif num_list_or_turn_or_river_card in all_acceptable_nums:
                pass
            else:
                misdetected_card = True

        return num_list_or_turn_or_river_card, misdetected_card

    @staticmethod
    def determine_suit_clubs_hearts_diamonds(cropped_im_path):
        image = Image.open(cropped_im_path, "r")
        pixels = list(image.getdata())
        r_pixels = []
        g_pixels = []
        b_pixels = []
        for pixel in pixels:
            r, g, b, c = pixel
            if r > 180 or r == 0:
                continue
            elif g > 180 or g == 0:
                continue
            elif b > 180 or b == 0:
                continue
            else:
                r_pixels.append(r)
                g_pixels.append(g)
                b_pixels.append(b)

        r_average = sum(r_pixels) / len(r_pixels)
        g_average = sum(g_pixels) / len(g_pixels)
        b_average = sum(b_pixels) / len(b_pixels)

        if r_average > g_average and r_average > b_average:
            return 'H'
        elif g_average > r_average and g_average > b_average:
            return 'C'
        elif b_average > r_average and b_average > g_average:
            return 'D'
        else:
            print(f'cropped image path is:{cropped_im_path}, r_average: {r_average}, g_average:{g_average}, b_average:{b_average}')
            raise Exception('something wrong with suit detection')

    @staticmethod
    def determine_black_spades(cropped_im_path):
        image = Image.open(cropped_im_path, "r")
        pixels = list(image.getdata())
        differences = []

        for pixel in pixels:
            current_h_a_d = 0
            r, g, b, c = pixel
            current_h_a_d += abs(r - g)
            current_h_a_d += abs(g - b)
            differences.append(current_h_a_d)
        differences = list(filter(lambda x: (x > 60), differences))

        # Not a black suit
        if len(differences) > 150:
            return TheFlop.determine_suit_clubs_hearts_diamonds(cropped_im_path)
        else:
            return 'S'

    @staticmethod
    def detect_flop_nums_and_suit():
        # (R)!!!! NOTE THAT FOR NUMBER OF LETTER DETECTION, THE MORE YOU CENTRALISE!! THE CARD THE BETTER IT DETECTS!
        # IT'S NOT ABOUT ENLARGING THE IMAGE, IT'S ABOUT MAKING IT MORE CENTAL, SO IF IT LOOKS TOO FAR TO THE LEFT, THE EXTEND THE
        # IMAGE LEFT A BIT SO THAT THE NUMBER ITSELF IS MORE IN THE CENTER OF THE OVERALL IMAGE!

        # (LEFT, UPPER, RIGHT, LOWER)

        flop1_num = []
        flop1_suit = []
        flop2_num = []
        flop2_suit = []

        # REAL APP COORDINATES
        pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop1.png", region=(
            685, 744, 220, 28))
        pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_flop2.png", region=(
            691, 859, 213, 28))
        image_of_flop1_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop1.png")
        image_of_flop2_cards = Image.open(f"{sys.path[0]}/photo_dump/ss_of_flop2.png")
        # image_of_flop1_cards.show()
        # image_of_flop2_cards.show()

        # Get the three individual nums and suits from the TWO separate flop cards
        # FLOP1 IS THE LOWER FLOP ON SCREEN AND FLOP2 IS THE HIGHER FLOP ON SCREEN
        crop_coordinates_of_flop1_cards = \
            [(1, 0, 29, 70),
           (94, 0, 125, 67),
           (186, 0, 221, 65)]
        crop_coordinates_of_flop2_cards = \
            [(0, 0, 29, 46),
           (90, 0, 122, 46),
           (182, 0, 214, 64)]
        two_flop_coordinates = [crop_coordinates_of_flop1_cards, crop_coordinates_of_flop2_cards]
        for pos, curr_flop in enumerate(two_flop_coordinates):
            for flop_coord in curr_flop:
                if pos == 0:  # flop1
                    cropped_im = image_of_flop1_cards.crop(flop_coord)
                    cropped_im.save(f"{sys.path[0]}/photo_dump/flop1_card.png")
                    cropped_im_path = f"{sys.path[0]}/photo_dump/flop1_card.png"
                    new_im = Image.open(cropped_im_path)
                    # new_im.show()
                    current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
                    flop1_num.append(current_num)
                    # get suit of the card
                    flop1_suit.append(TheFlop.determine_black_spades(cropped_im_path))
                if pos == 1:  # flop2
                    cropped_im = image_of_flop2_cards.crop(flop_coord)
                    cropped_im.save(f"{sys.path[0]}/photo_dump/flop2_card.png")
                    cropped_im_path = f"{sys.path[0]}/photo_dump/flop2_card.png"
                    new_im = Image.open(cropped_im_path)
                    # new_im.show()
                    current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
                    flop2_num.append(current_num)
                    # get suit of the card
                    flop2_suit.append(TheFlop.determine_black_spades(cropped_im_path))
        # FLOP 1 ANALYSIS
        flop1_num = [i[:len(i)-1] for i in flop1_num]  # screenshot has additional chars, so only choose the number

        # TODO: add more to this in the future, [A, 9, ''] detected where '' is 7 of diamonds
        # it is always 7 of D misdetected in the LAST position on the flop, so hard-code it
        if not flop1_num[2]:
            flop1_num[2] = 7
            print(f'flop1_num[2] was misdetected as empty string, usually this is 7 of DIAMONDS so hard-coding it')
            logging.info(
                f'flop1_num[2] was misdetected as empty string, usually this is 7 of DIAMONDS so hard-coding it')

        # See dr21_detection_test_run_logs
        if flop1_num[2] in ('=)', '2)', 'o)', 'e)'):
            print(f'third flop card detected as {flop1_num[2]}, setting it to 5')
            logging.info(f'third flop card detected as {flop1_num[2]}, setting it to 5')
            flop1_num[2] = '5'
        elif ')' in flop1_num[2]:
            print('third flop card detected as ")", setting it to 5')
            logging.info('third flop card detected as ")", setting it to 5')
            flop1_num[2] = '5'
        flop1_num = list(map(lambda x: 'J' if x == 'd' else x, flop1_num))
        flop1_num = list(map(lambda x: x.replace('‘', ''), flop1_num))

        flop1_num, misdetected_flop = TheFlop.number_corrector(flop1_num)
        if misdetected_flop:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                raise Exception(f'misdetected flop1_num could not recognise num, flop1_num looks like: {flop1_num}'
                                f'For reference, flop2_num looks like: {flop2_num}')

        for pos, num in enumerate(flop1_num):
            if len(num) != 1 and num != '10':
                raise Exception(f'misdetected flop1_num, len of num is not one and num is not 10, flop1_num looks like: {flop1_num}')

        # FLOP 2 ANALYSIS
        flop2_num = [i[:len(i)-1] for i in flop2_num]  # screenshot has additional chars, so only choose the number

        # TODO: add more to this in the future, [A, 9, ''] detected where '' is 7 of diamonds
        # it is always 7 of D misdetected in the LAST position on the flop, so hard-code it
        if not flop2_num[2]:
            flop2_num[2] = 7
            print(f'flop2_num[2] was misdetected as empty string, usually this is 7 of DIAMONDS so hard-coding it')
            logging.info(
                f'flop2_num[2] was misdetected as empty string, usually this is 7 of DIAMONDS so hard-coding it')

        # See dr21_detection_test_run_logs
        if flop2_num[2] in ('=)', '2)', 'o)', 'e)'):
            print('third flop card detected as something I am mapping to 5')
            logging.info('third flop card detected as something I am mapping to 5')
            flop2_num[2] = '5'
        elif ')' in flop2_num[2]:
            print('third flop card detected as something I am mapping to 5')
            logging.info('third flop card detected as something I am mapping to 5')
            flop2_num[2] = '5'
        flop2_num = list(map(lambda x: 'J' if x == 'd' else x, flop2_num))
        flop2_num = list(map(lambda x: x.replace('‘', ''), flop2_num))

        flop2_num, misdetected_flop = TheFlop.number_corrector(flop2_num)
        if misdetected_flop:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                raise Exception(f'misdetected flop2_num could not recognise num, flop2_num looks like: {flop2_num}')

        for pos, num in enumerate(flop2_num):
            if len(num) != 1 and num != '10':
                raise Exception(f'misdetected flop2_num, len of num is not one and num is not 10, flop2_num looks like: {flop2_num}')

        # converting J Q K A to -> 11, 12, 13, 14 ; it also turns all the values into an integer
        flop1_num, misdetected_num_on_flop1 = TheFlop.convert_j_q_k_a(flop1_num)
        flop2_num, misdetected_num_on_flop2 = TheFlop.convert_j_q_k_a(flop2_num)

        flop1_num = list(map(int, flop1_num))
        flop2_num = list(map(int, flop2_num))

        flop1 = list(zip(flop1_num, flop1_suit))
        flop2 = list(zip(flop2_num, flop2_suit))

        # Misdetected card
        if misdetected_num_on_flop1:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                raise Exception(f'misdetected flop1_num when trying to convert AKQJ to numbers: flop1_num looks like: {flop1_num}')
        if misdetected_num_on_flop2:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                raise Exception(f'misdetected flop2_num when trying to convert AKQJ to numbers: flop2_num looks like: {flop2_num}')

        return flop1, flop2


class TheTurn(TheFlop):
    def __init__(self, flop1, flop2, turn1=None, turn2=None):
        super().__init__(flop1, flop2)
        if turn1 is not None and turn2 is not None:
            self.turn1 = turn1
            self.turn2 = turn2
        else:
            self.turn1, self.turn2 = self.organise_turn()

    def detect_turn_nums_and_suit(self):
        """
        This function will simply take a picture of the two turn cards, and return them in
        two lists, so that they can be easily added to self.flop.

        Detects perfectly, only thing it misreads is the 7 (that is non-black)

        (LEFT, UPPER, RIGHT, LOWER)
        """
        turn1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn1.png", region=(
            966, 743, 29, 30))
        turn2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_turn2.png", region=(
            964, 858, 28, 30))
        turn1_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn1.png"
        turn2_image_path = f"{sys.path[0]}/photo_dump/ss_of_turn2.png"
        # turn1_image.show()
        # turn2_image.show()

        # turn card num and suit detection
        turn1_string = pytesseract.image_to_string(turn1_image_path, config='--psm 6')
        turn2_string = pytesseract.image_to_string(turn2_image_path, config='--psm 6')

        try:
            # here it looks like '6\n' or '10\n'
            if turn1_string[:2] == '10':
                turn1_num = '10'
            else:
                turn1_num = turn1_string[0]
            if turn2_string[:2] == '10':
                turn2_num = '10'
            else:
                turn2_num = turn2_string[0]
        except:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                os.system("echo 'Turn misdetected, someone could be all in, please have a look'")
                os.system("say 'Turn misdetected, someone could be all in, please have a look'")
                raise Exception('Turn misdetected, someone could be all in, please have a look')

        # get suit of the card
        turn1_suit = TheFlop.determine_black_spades(turn1_image_path)
        turn2_suit = TheFlop.determine_black_spades(turn2_image_path)

        # common number recognition problems, try correct
        turn1_num, misdetected_turn_num1 = TheFlop.number_corrector(turn1_num)
        turn2_num, misdetected_turn_num2 = TheFlop.number_corrector(turn2_num)
        if misdetected_turn_num1:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                turn1_image.show()
                raise Exception(f'misdetected turn1_num when trying to correct numbers: turn1_num looks like: {turn1_num}')
        if misdetected_turn_num2:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                turn2_image.show()
                raise Exception(f'misdetected turn2_num when trying to correct numbers: turn2_num looks like: {turn2_num}')

        # convert the turn num to number if it is a face card
        turn1_num, misdetected_turn1_num = self.convert_j_q_k_a(turn1_num)
        turn2_num, misdetected_turn2_num = self.convert_j_q_k_a(turn2_num)

        turn1_card = [turn1_num, turn1_suit]
        turn2_card = [turn2_num, turn2_suit]

        # misdetected card, save image of board to misdetected_hand and raise Exception so we fold our current hand
        if misdetected_turn_num1:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                turn1_image.show()
                raise Exception(f'misdetected turn1_num when trying to correct numbers: turn1_num looks like: {turn1_num}')
        if misdetected_turn_num2:
            if all_in_white_card_detection():
                raise ValueError('We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                turn2_image.show()
                raise Exception(f'misdetected turn2_num when trying to correct numbers: turn2_num looks like: {turn2_num}')

        return turn1_card, turn2_card

    def organise_turn(self):
        """
        self.flop looks like: [[13, 'S'], [10, 'C'], [9, 'S']]
        turn will look like: [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C']] ; after we sort it.
        """
        turn1_card, turn2_card = self.detect_turn_nums_and_suit()

        turn1_card[0] = int(turn1_card[0])
        turn2_card[0] = int(turn2_card[0])
        turn1 = self.flop1 + [turn1_card]
        turn2 = self.flop2 + [turn2_card]

        # Sort the turn cards with flop so everything is in descending order
        turn1 = sorted(turn1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
        turn2 = sorted(turn2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
        # print(f'turn1 = {turn1}, '
        # 	  f'\n turn2 = {turn2}')
        # logging.info(f'turn1, turn2 = {turn1}, {turn2}')
        return turn1, turn2


class TheRiver(TheTurn):

    def __init__(self, flop1=None, flop2=None, turn1=None, turn2=None):
        super().__init__(flop1=flop1, flop2=flop2, turn1=turn1, turn2=turn2)
        self.river1, self.river2 = self.organise_river()

    def detect_river_nums_and_suit(self):
        """
        Basically the same as the turn function above.

        (LEFT, UPPER, RIGHT, LOWER)
        """
        river1_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river1.png", region=(
            1060, 742, 28, 32))
        river2_image = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/ss_of_river2.png", region=(
            1057, 859, 28, 29))
        river1_image_path = f"{sys.path[0]}/photo_dump/ss_of_river1.png"
        river2_image_path = f"{sys.path[0]}/photo_dump/ss_of_river2.png"
        # river1_image.show()
        # river2_image.show()

        # river card num and suit detection
        river1_string = pytesseract.image_to_string(river1_image_path, config='--psm 6')
        river2_string = pytesseract.image_to_string(river2_image_path, config='--psm 6')

        # here it looks like '6\n' or '10\n'
        try:
            if river1_string[:2] == '10':
                river1_num = '10'
            else:
                river1_num = river1_string[0]
            if river2_string[:2] == '10':
                river2_num = '10'
            else:
                river2_num = river2_string[0]
        except:
            if all_in_white_card_detection():
                raise ValueError(
                    'We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                os.system("echo 'River misdetected, someone could be all in, please have a look'")
                os.system("say 'River misdetected, someone could be all in, please have a look'")
                logging.info(f'river1_num looks like: {river1_string}')
                logging.info(f'river2_num looks like: {river2_string}')
                raise Exception('River misdetected, someone could be all in, please have a look')

        # get suit of the card
        river1_suit = TheFlop.determine_black_spades(river1_image_path)
        river2_suit = TheFlop.determine_black_spades(river2_image_path)

        # common number recognition problems, try correct
        river1_num, misdetected_river1 = TheFlop.number_corrector(river1_num)
        river2_num, misdetected_river2 = TheFlop.number_corrector(river2_num)
        if misdetected_river1:
            river1_image.show()
            raise Exception(f'misdetected river1_num when trying to correct numbers: river1_num looks like: {river1_num}')
        if misdetected_river2:
            river2_image.show()
            raise Exception(f'misdetected river2_num when trying to correct numbers: river2_num looks like: {river2_num}')

        if misdetected_river2 and river2_suit == 'C':
            # twice 9 of 'C' misdetected on second river nums, so set it
            river2_num = '9'
            os.system("echo 'Misdetected second river nums, it is a club, setting it to 9 of clubs'")
            os.system("say 'Misdetected second river nums, it is a club, setting it to 9 of clubs'")
        elif misdetected_river2:
            river2_image.show()
            raise Exception(f'misdeteected river2_num when trying to correct numbers: river2_num looks like: {river2_num}')

        # convert the river num to number if it is a face card
        river1_num, misdetected_river1_num = self.convert_j_q_k_a(river1_num)
        river2_num, misdetected_river2_num = self.convert_j_q_k_a(river2_num)
        if misdetected_river1_num:
            if all_in_white_card_detection():
                raise ValueError(
                    'We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                river1_image.show()
                raise Exception(f'misdetected river1_num when trying to convert AKQJ to nums: river1_num looks like: {river1_num}')
        if misdetected_river2_num:
            if all_in_white_card_detection():
                raise ValueError(
                    'We are in an all in situation, card is being misdetected as expected, nothing to do, move to next hand after this')
            else:
                river2_image.show()
                raise Exception(f'misdetected river2_num when trying to convert AKQJ to nums: river2_num looks like: {river2_num}')

        river1_num = int(river1_num)
        river2_num = int(river2_num)

        river1_card = [river1_num, river1_suit]
        river2_card = [river2_num, river2_suit]
        # breakpoint()
        return river1_card, river2_card

    def organise_river(self):
        """
        river will look like: [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C'], [2, 'C] ; after we sort it.
        """

        river1_card, river2_card = self.detect_river_nums_and_suit()

        # breakpoint()
        river1 = self.turn1 + [river1_card]
        river2 = self.turn2 + [river2_card]

        # inspo: new_bot_run20_scenario2 same Q of clubs on turn and river, but one was misdetected as 2 of clubs,
        # throw an error.
        num_suit_river1 = list(zip(river1[0], river1[1]))
        duplicates = len(num_suit_river1) != len(set(num_suit_river1))
        if duplicates:
            raise Exception(
                f'Two river cards on river1 detected as the same, river1 looks like : {river1}')
        num_suit_river2 = list(zip(river2[0], river2[1]))
        duplicates = len(num_suit_river2) != len(set(num_suit_river2))
        if duplicates:
            raise Exception(
                f'Two river cards on river2 detected as the same, river2 looks like : {river2}')

        # Sort the turn cards with flop so everything is in descending order
        river1 = sorted(river1, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
        river2 = sorted(river2, key=lambda x: x[0], reverse=True)  # Sorting from largest to smallest, hence reverse=True
        return river1, river2


# x = TheFlop()
# print(x.detect_flop_nums_and_suit())

# y = TheTurn()
# print(y.detect_turn_nums_and_suit())
#
# z = TheRiver()
# print(z.detect_river_nums_and_suit())
