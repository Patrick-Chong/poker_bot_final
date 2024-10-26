"""
EXTRA NOTES:
- Note the 'raise'/'bet' button always says 'bet' after the flop and 'raise' before the flop; but they represent the same thing.

"""

import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
from collections import defaultdict
from all_the_steps_with_coordinates.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
import cv2
import sys
from collections import Counter
from PIL import Image
import pytesseract
import pyautogui
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')



def read_white_text_on_image_my_button_bet_size(image_path, ss):
    # Grayscale, Gaussian blur, Otsu's threshold
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3,3), 0)
    thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

    # Morph open to remove noise and invert image
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
    invert = 255 - opening

    # Perform text extraction
    image_string_detected = pytesseract.image_to_string(invert, lang='eng', config='--psm 6')

    if not image_string_detected:
        # verify it was Checked by scanning the button; if it is a blue background it means it is a check.

        # crop the right side of the image so none of the white 'check' is in the picture, then detect blue colour
        im = Image.open(image_path)
        im.crop((120, 8, 200, 200))
        pixels = list(ss.getdata())
        total_pixels = len(pixels)
        num_of_blue_pixel = 0
        for pixel in pixels:
            R,G,B,C = pixel
            if B > 110:
                num_of_blue_pixel += 1
        if num_of_blue_pixel >= 0.8*total_pixels:
            # it was checked before me, so return 0 as bet size
            # This detection will never failed or hasn't in the past at least
            return 0
        else:
            print('ALERT!!!!!! Issue detecting amount on my button. Did not detect a Check nor a number'
                  'So I am returning 9, because this is the only number so far I have come across that could not be detected')
            ss.show()
            return 9
    else:
        # number_on_button looks something like Call 1:64 or Call 0.40 or Call'2:24 or Call'13.44
        # gather all the numbers into a string, then place decimal point
        bet_amount = ''
        for num in image_string_detected:
            try:
                curr_num = int(num)
                bet_amount = bet_amount + f'{curr_num}'
            except:
                pass

        # Determine if we need to add a decimal point; easy, if more than 3 numbers you need a decimal point
        # this will be true 99.9% of the time when playing 0.3/0.6 tables
        if len(bet_amount) >= 3:
            # Adding decimal point to third position from the right
            bet_amount = bet_amount[:len(bet_amount)-2] + '.' + bet_amount[len(bet_amount)-2:]
            try:
                final_bet_amount = float(bet_amount)
                return final_bet_amount
            except:
                print('ALERT!!!!!! Could not detect my call button amount pre_flop, so setting it to 9 because it is the only number I have come '
                      'across where it could not be detected')
                ss.show()
                return 9
        if not bet_amount:  # for testing, bet_amount will = ''
            return 0
        return float(bet_amount)


class PreFlopHandCombinations:
    """
    This class defined all the general functions that helps to build up the type of hand;
    e.g. singleSuitedAce, TwoPairedHighCard, etc.
    """

    def __init__(self, my_position, num_list, suit_list):
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list

        # suited
        self.single_suited_ace_f = self.single_suited_ace()
        self.single_suited_king_f = self.single_suited_king()
        self.double_suited_aces_f = self.double_suited_aces()
        self.double_suited_f = self.double_suited()
        self.triple_suited_f = self.triple_suited()

        # my new pre_flop strategy
        self.four_high_cards_above_10_with_an_ace_f = self.four_high_cards_above_10_with_an_ace()
        self.double_suited_ace_or_king_with_one_ace_suited_f = self.double_suited_ace_or_king_with_one_ace_suited()
        self.pair_of_kings_suited_generator = self.pair_of_kings_suited()
        self.single_suited_pair_of_kings = self.pair_of_kings_suited_generator[0]
        self.double_suited_pair_of_kings = self.pair_of_kings_suited_generator[1]
        self.triple_suited_to_ace_jack_f = self.triple_suited_to_ace_jack()
        self.double_suited_both_J_high_at_least_f = self.double_suited_both_J_high_at_least()
        self.no_of_pair_above_10_f = self.no_of_pair_above_10()  # returns an integer
        self.wrap_to_ace_f = self.wrap_to_ace()
        self.number_of_wraps_to_at_least_9_f = self.number_of_wraps_to_at_least_9()
        self.high_pair_at_least_Q_f = self.high_pair_at_least_Q()
        self.medium_pair_at_least_7_f = self.medium_pair_at_least_7()
        self.two_pair_at_least_10_f = self.two_pair_at_least_10()
        self.aces_in_my_hand_f = self.aces_in_my_hand()
        self.number_of_unique_nums_above_10_in_my_hand_f = self.number_of_cards_above_10_in_my_hand()

        # helper for extra_pre_flop_hand
        self.no_of_pairs_in_my_hand_f = self.no_of_pairs_in_my_hand()
        self.running_cards_with_pairs_generator = self.running_cards_with_pairs()
        self.three_running_cards_no_gap_two_pair = self.running_cards_with_pairs_generator[0]
        self.four_running_cards_no_gap_one_pair = self.running_cards_with_pairs_generator[1]
        self.five_running_cards_one_gap_one_pair = self.running_cards_with_pairs_generator[2]
        self.six_running_cards_at_most_two_gaps = self.running_cards_with_pairs_generator[3]

        # extra pre_flop hands helper functions
        self.four_running_cards_with_at_most_three_gap = self.four_running_cards_with_at_most_three_gap_generator()
        self.three_running_cards_with_at_most_three_gaps_f = self.three_running_cards_with_at_most_three_gaps()

        # four card wrap with at most one gap
        self.four_card_wrap_with_at_most_one_gap_f = self.four_card_wrap_with_at_most_one_gap()
        self.four_card_wrap_with_at_most_one_gap_with_pair_double_suited_f = self.four_card_wrap_with_at_most_one_gap_with_pair_double_suited()

        # 6 cards connected
        self.six_cards_connected = self.six_cards_connected_generator()

        # three card wrap plus pair
        self.three_card_wrap_plus_pair_generator = self.three_card_wrap_and_three_card_wrap_plus_pair()
        self.is_three_card_wrap_in_my_hand = self.three_card_wrap_plus_pair_generator[0]
        self.is_three_card_wrap_plus_pair_in_my_hand = self.three_card_wrap_plus_pair_generator[1]

        # all high cards in my hand
        self.all_six_cards_above_10_ds_f = self.all_six_cards_above_10_ds()
        self.all_six_cards_above_10_only_f = self.all_six_cards_above_10_only()

        # Hands to three-bet pre_flop from any position (very strong/potentially nutted hands)
        """
        Aces single suited, but double suited overall with:
        1) 3 other big cards (above 10) that are not paired, so something like AAKQJ or AAKQ10. 
        2) Have another pair that is 10 or higher and still have the double suited condition in place.
        """
        self.aces_with_other_high_cards_double_suited_f = self.aces_with_other_high_cards_double_suited()
        self.aces_with_one_other_high_pair_double_suited_f = self.aces_with_one_other_high_pair_double_suited()

    def four_high_cards_above_10_with_an_ace(self):
        """
        Returns True if:
        4 high cards with ace running. e.g. AKQ10 or AQJ10
        """
        num_list_set = set(self.num_list)
        num_high_cards_greater_than_10 = 0

        # check ace in my hand
        if 14 not in num_list_set:
            return False
        # check at least 4 cards higher than 10
        for card in num_list_set:
            if card >= 10:
                num_high_cards_greater_than_10 += 1
        return True if num_high_cards_greater_than_10 >= 4 else False

    def single_suited_ace(self):
        if self.num_list[0] == 14:
            first_ace_suit = self.suit_list[0]
            if any(suit == first_ace_suit for suit in self.suit_list[1:]):
                return True

        if self.num_list[1] == 14:
            second_ace_suit = self.suit_list[1]
            if any(suit == second_ace_suit for suit in self.suit_list[2:]):
                return True

        if self.num_list[2] == 14:
            second_ace_suit = self.suit_list[2]
            if any(suit == second_ace_suit for suit in self.suit_list[3:]):
                return True
        return False

    def single_suited_king(self):
        if self.num_list[0] == 13:
            first_ace_suit = self.suit_list[0]
            if any(suit == first_ace_suit for suit in self.suit_list[1:]):
                return True
        if self.num_list[1] == 13:
            second_ace_suit = self.suit_list[1]
            if any(suit == second_ace_suit for suit in self.suit_list[2:]):
                return True
        if self.num_list[2] == 13:
            second_ace_suit = self.suit_list[2]
            if any(suit == second_ace_suit for suit in self.suit_list[3:]):
                return True
        if self.num_list[3] == 13:
            second_ace_suit = self.suit_list[3]
            if any(suit == second_ace_suit for suit in self.suit_list[4:]):
                return True
        return False

    def double_suited(self):
        """
        Function returns True if we have double suited ANYTHING.

        Initially had double suited just Q or higher,  but often being double suited even if it is low suit can be
        extremely valuable.
        And given I only play solid pre_flop heands that are generally high, I think I can lax this requirement for
        double suited to be double suited anything.
        """
        count_of_suits = defaultdict(int)
        for i in self.suit_list:
            count_of_suits[i] += 1
        number_of_suited_cards = 0
        for suited in count_of_suits.values():
            if suited >= 2:
                number_of_suited_cards += 1
        return True if number_of_suited_cards >= 2 else False

    def triple_suited(self):
        """
        Same as above but triple suited.
        """
        count_of_suits = defaultdict(int)
        for i in self.suit_list:
            count_of_suits[i] += 1
        return True if all(suit_count == 2 or suit_count == 0 for suit_count in count_of_suits.values()) else False

    def double_suited_ace_or_king_with_one_ace_suited(self):
        """
        This function will return True if we are double suited and they are double suited to at least King AND
        one of the suit is Ace suited.

        Only possible scenarios are if we have AA or AK as the first cards. (Scenario 1)
        Or AKK. AKK because if AK, both could be suited the same suit. (Scenario 2)
        Or AAKK. Because could be single suited ace and single suited King, where middle AK is not suited! (Scenario 3)
        """
        # double suited aces
        if self.double_suited_aces_f:
            return True

        # Scenario 1: AK
        if self.num_list[0] == 14 and self.num_list[1] == 13:
            if self.suit_list[0] != self.suit_list[1]:
                if self.suit_list.count(self.suit_list[0]) >= 2 and self.suit_list.count(self.suit_list[1]) >= 2:
                    return True
        # Scenario 2: AKK or AAK
        if self.num_list[0] == 14 and self.num_list[2] == 13:
            if self.suit_list[0] != self.suit_list[2]:
                if self.suit_list.count(self.suit_list[0]) >= 2 and self.suit_list.count(self.suit_list[2]) >= 2:
                    return True
        # Scenario 3: AAKK
        if self.num_list[0] == 14 and self.num_list[3] == 13:
            if self.suit_list[0] != self.suit_list[3]:
                if self.suit_list.count(self.suit_list[0]) >= 2 and self.suit_list.count(self.suit_list[3]) >= 2:
                    return True
        return False

    def pair_of_kings_suited(self):
        """Returns true if we have double suited kings at least, so if one suit is ace then of course that
        qualifies"""
        # covers case where we have exactly double suited kings, which the above doesn't cover
        if not self.num_list.count(13) >= 2:
            return False
        index_of_kings = [pos for pos,i in enumerate(self.num_list) if i == 13]
        king_suits = [self.suit_list[pos] for pos in index_of_kings] if index_of_kings else []
        king_suits_set = set(king_suits)
        suited_kings_count = 0
        for suit in king_suits_set:
            if self.suit_list.count(suit) >= 2:
                suited_kings_count += 1

        single_suited_pair_of_kings = True if suited_kings_count >= 1 else False
        double_suited_pair_of_kings = True if suited_kings_count >= 2 else False

        return single_suited_pair_of_kings, double_suited_pair_of_kings


    def triple_suited_to_ace_jack(self):
        """
        This function will return True if we are triple suited and at least one suit is to ace and another
        is to jack.
        """
        # double suited aces
        if not self.triple_suited_f:
            return False

        suited_ace = False
        suited_jack_at_least = False

        # Just need to check AJ suited at least
        if self.num_list[0] == 14:
            if self.suit_list.count(self.suit_list[0]) >= 2:
                suited_ace = True
        if self.num_list[1] == 14:
            if self.suit_list.count(self.suit_list[1]) >= 2:
                suited_ace = True

        for num in self.num_list:
            if num == 14:
                continue
            if num < 11:  # all cards to the right will be lower
                break
            num_index = self.num_list.index(num)
            if self.suit_list.count(self.suit_list[num_index]) >= 2:
                suited_jack_at_least = True

        return suited_ace and suited_jack_at_least

    def double_suited_both_J_high_at_least(self):
        """
        returns True if double suited and both are J high suits at least
        """
        number_of_suited_J_high = 0
        for num in self.num_list:
            if num >= 11:
                num_index = self.num_list.index(num)
                curr_suit = self.suit_list[num_index]
                if self.suit_list.count(curr_suit) >= 2:
                    number_of_suited_J_high += 1
            else:
                break
        return True if number_of_suited_J_high >= 2 else False

    def no_of_pair_above_10(self):
        """
        I consider a high pair to be a pair that is 10 or above.
        """
        count_of_num = defaultdict(int)
        for i in self.num_list:
            count_of_num[i] += 1  # {'A': 2, 10: 1, 5: 1, 2: 2}
        number_of_high_pairs = 0
        for num in count_of_num:
            if int(num) >= 10 and count_of_num[num] > 1:
                number_of_high_pairs += 1
        return number_of_high_pairs

    def wrap_to_ace(self):
        """
        returns True if there is at least one wrap to the ace.
        N.B. if you have at least 3 cards higher or equal to 10, and one of them is an ace, then you have a wrap to ace.
        """
        num_list_set = set(self.num_list)
        count_number_higher_than_10 = 0
        if not 14 in num_list_set:
            return False
        for num in num_list_set:
            if num >= 10:
                count_number_higher_than_10 += 1
        if count_number_higher_than_10 >= 3:
            return True
        return False

    def number_of_wraps_to_at_least_9(self):
        """
        Helps that num_list is sorted, consider 3 cards at a time, if the gap between the first and third card
        is <= 4, then you have a potential wrap with the three cards.
        Must take the set of num_list to begin with though! to avoid paired cards.
        Then make it a list and sort it, to preserve the sorting.

        One issue with the above I didn't consider, is that you can make more wraps with like first, third and fourth
        cards! So cannot just consider consecutive three cards at a time, as you'll miss combis!
        10 9 8 7 6 5

        10 9 8
        10 9 7
        10 9 6
        also
        10 8 7
        etc
        """
        count_of_potential_wraps = 0
        num_list_set = set(self.num_list)  # removing paired cards
        num_list_list_no_dup = sorted(list(num_list_set), reverse=True)

        # careful, length of num_list_list may not be 6! after removing paired cards
        if len(num_list_list_no_dup) < 3:
            return 0

        final_list_of_3_integers = []
        for num in range(len(num_list_list_no_dup)-2):
            for num2 in range(num+1, len(num_list_list_no_dup)-1):
                for num3 in range(num2+1, len(num_list_list_no_dup)):
                    if num_list_list_no_dup[num] - num_list_list_no_dup[num3] <= 4:
                        if num_list_list_no_dup[num] >= 9:
                            final_list_of_3_integers.append([num_list_list_no_dup[num], num_list_list_no_dup[num2], num_list_list_no_dup[num3]])
                        else:
                            break
        return len(final_list_of_3_integers)

    def medium_pair_at_least_7(self):
        """
        returns True if I have a pair that is 7 or higher.
        """
        count_of_pairs = defaultdict(int)
        for i in self.num_list:
            count_of_pairs[i] += 1
        for num in count_of_pairs:
            if num >= 7 and count_of_pairs[num] >= 2:
                return True
        return False

    def two_pair_at_least_10(self):
        """
        Returns True if we have two pairs that are at least 10.
        """
        count_of_pairs = defaultdict(int)
        for i in self.num_list:
            count_of_pairs[i] += 1
        no_pairs_ten_or_above = 0
        for num in count_of_pairs:
            if num >= 10 and count_of_pairs[num] >= 2:
                no_pairs_ten_or_above += 1
        return no_pairs_ten_or_above >= 2

    def number_of_cards_above_10_in_my_hand(self):
        count_of_cards_10_or_higher_in_my_hand = 0
        num_list_set = set(self.num_list)
        for num in num_list_set:
            if num >= 10:
                count_of_cards_10_or_higher_in_my_hand += 1
        return count_of_cards_10_or_higher_in_my_hand

    def aces_in_my_hand(self):
        return True if self.num_list.count(14) >= 2 else False

    def no_of_pairs_in_my_hand(self):
        """
        Simply returns the number of pairs in my hand.
        """
        count_of_num_list = Counter(self.num_list)  # Counter(10: 2, 7: 1, 4: 1})
        number_of_pairs_in_my_hand = 0

        for num in count_of_num_list:
            if count_of_num_list[num] >= 2:
                number_of_pairs_in_my_hand += 1

        return number_of_pairs_in_my_hand

    def four_running_cards_with_at_most_three_gap_generator(self):
        """
        Will return True if we have 4 running cards in our hand with at most three gap between them.
        BUT the gaps cannot all 3 be together, at most 2 gaps together.

        I'll also add the condition that lowest card is a 4.
        """
        set_num_list = set(self.num_list)
        num_list_dupes_removed = list(sorted(set_num_list, reverse=True))

        if len(num_list_dupes_removed) >= 4:
            # total gap at most 3
            if (num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[0] - num_list_dupes_removed[1] <= 2 and num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 2 and num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 2:
                    if num_list_dupes_removed[3] >= 4:
                        return True
        if len(num_list_dupes_removed) >= 5:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 6) and \
                    (num_list_dupes_removed[0] - num_list_dupes_removed[1] <= 2 and num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 2 and num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 2:
                if num_list_dupes_removed[3] >= 4:
                    return True
            if (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 2 and num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 2 and num_list_dupes_removed[3] - num_list_dupes_removed[4] <= 2:
                    if num_list_dupes_removed[4] >= 4:
                        return True
        if len(num_list_dupes_removed) >= 6:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 6) and \
                    (num_list_dupes_removed[0] - num_list_dupes_removed[1] <= 2 and num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 2 and num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 2:
                if num_list_dupes_removed[3] >= 4:
                    return True
            if (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 2 and num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 2 and num_list_dupes_removed[3] - num_list_dupes_removed[4] <= 2:
                    if num_list_dupes_removed[4] >= 4:
                        return True
            if (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) + (num_list_dupes_removed[4] - num_list_dupes_removed[5]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 2 and num_list_dupes_removed[3] - num_list_dupes_removed[4] <= 2 and num_list_dupes_removed[4] - num_list_dupes_removed[5] <= 2:
                    if num_list_dupes_removed[5] >= 4:
                        return True
        return False

    def three_running_cards_with_at_most_three_gaps(self):
        """SEE extra pre_flop_hands; double suited kings with lower running cards"""
        set_num_list = set(self.num_list)
        num_list_dupes_removed = list(sorted(set_num_list, reverse=True))

        if len(num_list_dupes_removed) < 3:
            return False
        for i in range(len(num_list_dupes_removed)-2):
            if (num_list_dupes_removed[i] - num_list_dupes_removed[i+1]) + \
                    (num_list_dupes_removed[i+1] - num_list_dupes_removed[i+2]) <= 3:
                return True
        return False

    def running_cards_with_pairs(self):
        """
        Want to return True if the below is satisfied:

        1) Running 4 card running without gap + paired OR 5 running card one gap + paired OR
           Running 3 cards without gap double paired. (see screenshot 74 strong hand)

        N.B. I will only consider running cards where the lowest card is 4!
        """
        three_running_cards_no_gap_two_pair = False
        four_running_cards_no_gap_one_pair = False  # when I say one pair, I mean one pair at least
        five_running_cards_at_most_two_gaps_one_pair = False
        six_running_cards_at_most_two_gaps = False
        set_num_list = set(self.num_list)
        num_list_dupes_removed = sorted(set_num_list, reverse=True)  # N.B. sorted() spits out a list!

        # check if any three card running no gaps
        if len(num_list_dupes_removed) == 3:
            if (num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) == 2 and num_list_dupes_removed[2] >= 4:
                three_running_cards_no_gap_two_pair = True
        if len(num_list_dupes_removed) >= 4:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) == 2 and num_list_dupes_removed[2] >= 4) or \
                    ((num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) == 2 and num_list_dupes_removed[3] >= 4):
                three_running_cards_no_gap_two_pair = True
        if len(num_list_dupes_removed) >= 5:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) == 2 and num_list_dupes_removed[2] >= 4) or \
                    ((num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) == 2 and num_list_dupes_removed[3] >= 4) or \
                        ((num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) == 2 and num_list_dupes_removed[4] >= 4):
                if num_list_dupes_removed[3] >= 4:
                    three_running_cards_no_gap_two_pair = True
        if len(num_list_dupes_removed) >= 6:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2])) == 2 and num_list_dupes_removed[2] >= 4 or \
                    ((num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3])) == 2 and num_list_dupes_removed[3] >= 4 or \
                        ((num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4])) == 2 and num_list_dupes_removed[4] >= 4:
                three_running_cards_no_gap_two_pair = True

        # check if any 4 card running no gap
        # LFT OFF HERE, ADD CONDITION THAT SMALLEST RUNNING CARD IS AT LEAST 4.
        # Then look if six cards connected is sensible now.
        if len(num_list_dupes_removed) == 4:
            if (num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) == 3:
                four_running_cards_no_gap_one_pair = True
        if len(num_list_dupes_removed) == 5:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3])) == 3 or \
                    ((num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4])) == 3:
                four_running_cards_no_gap_one_pair = True
        if len(num_list_dupes_removed) == 6:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3])) == 3 or \
                    ((num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4])) == 3 or \
                        ((num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) + (num_list_dupes_removed[4] - num_list_dupes_removed[5])) == 3:
                four_running_cards_no_gap_one_pair = True

        # check if any 5 card running with one gap at most
        if len(num_list_dupes_removed) == 5:
            if (num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) <= 6:
                five_running_cards_at_most_two_gaps_one_pair = True
        if len(num_list_dupes_removed) == 6:
            if (num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) + (num_list_dupes_removed[4] - num_list_dupes_removed[5]) <= 7:
                six_running_cards_at_most_two_gaps = True

        if three_running_cards_no_gap_two_pair and self.no_of_pairs_in_my_hand_f >= 2:
            three_running_cards_no_gap_two_pair = True
        else:
            three_running_cards_no_gap_two_pair = False

        if four_running_cards_no_gap_one_pair and self.no_of_pairs_in_my_hand_f >= 1:
            four_running_cards_no_gap_one_pair = True
        else:
            four_running_cards_no_gap_one_pair = False

        if five_running_cards_at_most_two_gaps_one_pair and self.no_of_pairs_in_my_hand_f >= 1:
            five_running_cards_at_most_two_gaps_one_pair = True
        else:
            five_running_cards_at_most_two_gaps_one_pair = False

        return three_running_cards_no_gap_two_pair, four_running_cards_no_gap_one_pair, five_running_cards_at_most_two_gaps_one_pair, six_running_cards_at_most_two_gaps

    def six_cards_connected_generator(self):
        """
        Main points about 6 cards connected:
        - You want to see the flop with it as 'cheaply' as possible, or you don't want the
        pot to be too too big, becuase you will miss a lot of flops. You are looking for a very
        particular one or two.
        - You need to have connected with BOTH flops, otherwise you are likely getting rolled.
        - Suited is not as important, since cards will be 'lower'.

        Condition to meet:
        - All 6 cards running running with no more than two gaps.
        - No more than one pair, because the value is in the running straight.
        """
        if self.five_running_cards_one_gap_one_pair or self.six_running_cards_at_most_two_gaps:
            return True
        if self.four_card_wrap_with_at_most_one_gap_with_pair_double_suited_f:
            # e.g. KKQJ93 double suited to K and Q
            return True

        return False

    def high_pair_at_least_Q(self):
        """
        returns True if I have a pair that is at least Q high
        """
        count_of_pairs = defaultdict(int)
        for i in self.num_list:
            count_of_pairs[i] += 1
        for num in count_of_pairs:
            if num >= 12 and count_of_pairs[num] >= 2:
                return True
        return False

    def double_suited_aces(self):
        """
        Simply returns True if we have double suited aces!
        """
        number_of_suited_aces = 0
        if self.num_list[0] == 14:
            first_ace_suit = self.suit_list[0]
            if any(suit == first_ace_suit for suit in self.suit_list[1:]):
                number_of_suited_aces += 1
        if self.num_list[1] == 14:
            second_ace_suit = self.suit_list[1]
            if any(suit == second_ace_suit for suit in self.suit_list[2:]):
                number_of_suited_aces += 1
        if self.num_list[2] == 14:
            third_ace_suit = self.suit_list[2]
            if any(suit == third_ace_suit for suit in self.suit_list[3:]):
                number_of_suited_aces += 1

        return True if number_of_suited_aces >= 2 else False

    def three_card_wrap_and_three_card_wrap_plus_pair(self):
        """
        Look at the function running_cards_with_pairs() - it covers a lot of wrap stuff.

        This function returns if I have a 3 card wrap and if I have a 3 card wrap plus pair.
        N.B. For three_card_wrap_plus_pair the pair needs to be one of the three card wraps!
        This is more powerful than say if the pair was completely random.
        """
        # remove all paired cards from num_list before checking for wraps
        filtered_num_list_take_out_pairs = [self.num_list[0]]
        for i in range(1, 5):
            if self.num_list[i] == self.num_list[i-1] or self.num_list[i] == self.num_list[i+1]:
                if self.num_list[i] not in filtered_num_list_take_out_pairs:
                    filtered_num_list_take_out_pairs.append(self.num_list[i])
            else:
                filtered_num_list_take_out_pairs.append(self.num_list[i])
        if self.num_list[-1] != filtered_num_list_take_out_pairs[-1]:
            filtered_num_list_take_out_pairs.append(self.num_list[-1])
        if len(filtered_num_list_take_out_pairs) < 3:  # since I am considering 3 card wraps
            return False, False

        # split num_list into 3 card combis (should be 4 combo's of 3)
        all_combo_of_three = []
        for i in range(len(filtered_num_list_take_out_pairs)):
            all_combo_of_three.append(filtered_num_list_take_out_pairs[i:i+3])
            if i + 3 >= len(filtered_num_list_take_out_pairs):
                break
        # I need this to 'store' whether we have 3 card wrap combi, while checking if the paired card is in the 3 card wrap combi
        # trust me, leave the below any_three_card_wrap_combo in.
        any_three_card_wrap_combo = False

        # look if I have wrap and/or wrap plus pair in my hand
        is_three_card_wrap_plus_pair_in_my_hand = False
        for combo in all_combo_of_three:
            is_three_card_wrap_in_my_hand = False
            difference_first_two_cards = combo[0] - combo[1]
            difference_second_two_cards = combo[1] - combo[2]
            # 9 8 7 - no gap wrap
            if difference_first_two_cards == 1 and difference_second_two_cards == 1:
                is_three_card_wrap_in_my_hand = True
            # 9 7 6 - one gap wrap higher gap
            elif difference_first_two_cards == 2 and difference_second_two_cards == 1:
                is_three_card_wrap_in_my_hand = True
            # 9 8 6 - one gap wrap lower gap
            elif difference_first_two_cards == 1 and difference_second_two_cards == 2:
                is_three_card_wrap_in_my_hand = True
            # 9 6 5 - two gap wrap higher gap
            elif difference_first_two_cards == 3 and difference_second_two_cards == 1:
                is_three_card_wrap_in_my_hand = True
            # 9 8 5 - one gap wrap lower gap
            elif difference_first_two_cards == 1 and difference_second_two_cards == 3:
                is_three_card_wrap_in_my_hand = True

            if is_three_card_wrap_in_my_hand:
                any_three_card_wrap_combo = is_three_card_wrap_in_my_hand
                for num in combo:
                    if self.num_list.count(num) >= 2:
                        is_three_card_wrap_plus_pair_in_my_hand = True

        return any_three_card_wrap_combo, is_three_card_wrap_plus_pair_in_my_hand

    def four_card_wrap_with_at_most_one_gap(self):
        num_list_unique_nums = sorted(list(set(self.num_list)), reverse=True)
        if len(num_list_unique_nums) < 4:
            return False
        for i in range(len(num_list_unique_nums)):
            total_gap = 0
            if i + 4 > len(num_list_unique_nums)-1:
                break
            if num_list_unique_nums[i+4] < 4:
                # Limit it to 4-card wraps where lowest card is 4 at least
                break
            for j in range(i, i+4):
                total_gap += num_list_unique_nums[j] - num_list_unique_nums[j+1]
            if total_gap <= 5:
                return True
        return False

    def four_card_wrap_with_at_most_one_gap_with_pair_double_suited(self):
        num_list_unique_nums = sorted(list(set(self.num_list)), reverse=True)
        four_card_wraps = []
        if len(num_list_unique_nums) < 4:
            return False
        for i in range(len(num_list_unique_nums)):
            total_gap = 0
            if i + 4 > len(num_list_unique_nums)-1:
                break
            if num_list_unique_nums[i+4] < 4:
                # Limit it to 4-card wraps where lowest card is 4 at least
                break
            for j in range(i, i+4):
                total_gap += num_list_unique_nums[j] - num_list_unique_nums[j+1]
            if total_gap <= 5:
                four_card_wraps.append(num_list_unique_nums[i:i+4])

        # check if any of the four_card_wraps are paired
        if not four_card_wraps:
            return False
        if not self.double_suited_f:
            return False
        for four_cards in four_card_wraps:
            if self.num_list.count(four_cards) >= 2:
                return True
        return False

    def all_six_cards_above_10_ds(self):
        """
        If all 6 cards are above 10 and double suited.
        """
        if all([card >= 10 for card in self.num_list]) and self.double_suited_f:
            return True
        return False

    def all_six_cards_above_10_only(self):
        """
        If all 6 cards are above 10.
        """
        if all([card >= 10 for card in self.num_list]):
            return True
        return False

    def aces_with_other_high_cards_double_suited(self):
        """Returns True if I have aces in my hand, I am double suited with one suit ace, and have 3 other cards
        10 or above that are NOT paired.
        e.g. AAKQJ or AAKJ10
        """
        if self.aces_in_my_hand_f and self.single_suited_ace_f and self.double_suited_f:
            if self.number_of_unique_nums_above_10_in_my_hand_f >= 4:
                # need to factor the aces in my hand
                return True
        return False

    def aces_with_one_other_high_pair_double_suited(self):
        """Returns True if I have aces in my hand, I am double suited with one suit to ace, and on other high pair
        that is above 10.
        e.g. AAQQxx
        """
        if self.aces_in_my_hand_f and self.single_suited_ace_f and self.double_suited_f:
            if self.no_of_pair_above_10_f >= 2:
                return True
        return False


class ShouldWePlayThisPreFlopHand(PreFlopHandCombinations):

    def __init__(self, my_position, num_list, suit_list):
        PreFlopHandCombinations.__init__(self, my_position, num_list, suit_list)


    """
    Keep in mind I will play 99% of hands from positions 5 and 6.
    I think the most important thing is that the hand uses all 6 cards! - this constructs a high hand
    when we flop something. Of course a strong hand can miss the board completely too, but 
    when it hits you want ALL or most of the cards to play a part in the hand.
    
    Also remember I read that in Omaha, hands are made on the straight - so running cards are quite important - VERY! 
    
    I write these with DOMINATION in mind. 
    Having redraws to the nuts, and set over set, etc. 
    
    (R)!!! 
    Keep in mind what I read about being in position and playing less nutted hand because 
    you have the benefit of position, whereas if you play any hands OOP, you'll want to be nutted. 
    i.e. drawing to nut flush draw, as you don't have benefit of position and don't know as well 
    where you are vs. your opponent.
    """
    def my_turn_to_act(self):
        is_it_my_turn_to_act = IsItMyTurnToAct()
        return is_it_my_turn_to_act.is_it_my_turn_to_act()

    def does_my_hand_meet_5k_strat(self):
        """
        NEW £5k strategy options:
        self.four_high_cards_above_10_with_an_ace_f = self.four_high_cards_above_10_with_an_ace()
        self.double_suited_ace_or_king_with_one_ace_suited_f = self.double_suited_ace_or_king_with_one_ace_suited()
        self.triple_suited_to_ace_jack_f = self.triple_suited_to_ace_jack()
        self.double_suited_both_J_high_at_least_f = self.double_suited_both_J_high_at_least()
        self.wrap_to_ace_f = self.wrap_to_ace()
        self.number_of_wraps_to_at_least_9_f = self.number_of_wraps_to_at_least_9()
        self.high_pair_at_least_Q_f = self.high_pair_at_least_Q()
        self.no_of_pair_above_10_f = self.no_of_pair_above_10()  # returns an integer
        self.medium_pair_at_least_7_f = self.medium_pair_at_least_7()

        Combos (from screenshots directly):
        1) Double suited AK with:
            - 4 High running cards with ace
            - Two wraps one to ace + one high pair (10 or above)
            - One wrap to ace + one pair (Q high at least)
        2) Triple suited to AJ with:
            - One high pair (Q at least) + one wrap to ace
        3) Double suited A X (think if I want to make X suited to 10 high at least) with:
            - 4 High running cards with ace, one pair 10

        4)
        - Double suited to KJ, Two pair K J, 4 card wrap to Ace
        - Three pair K 10 9, double suited to K 10,

        Code the hands exactly as per above, then once you get the bot running you can consider lowering the
        threshold of hands to play.
        """
        # Combos of AK double suited
        if self.double_suited_ace_or_king_with_one_ace_suited_f:
            if self.wrap_to_ace_f and self.number_of_wraps_to_at_least_9_f >= 2 and self.no_of_pair_above_10_f >= 1:
                print('5k strat qualified: double suited AK + wrap to ace + no. of wrap to at least 9 high + one pair above 10')
                return True
            if self.wrap_to_ace_f and self.high_pair_at_least_Q_f:
                print('5k strat qualified: double suited AK + wrap to ace + one pair Q high')
                return True
        # Triple suited to AJ
        if self.triple_suited_to_ace_jack_f:
            if self.high_pair_at_least_Q_f and self.wrap_to_ace_f:
                print('5k strat qualified: triple suited to AJ + one pair Q high + wrap to ace')
                return True
        # Double suited to A X
        if self.single_suited_ace_f and self.double_suited_f:
            if self.four_high_cards_above_10_with_an_ace_f and self.medium_pair_at_least_7_f:
                print('5k strat qualified: Double suited one to ace + 4 cards above 10 + one pair 7 high')
                return True
        # Double suited to K J
        if self.single_suited_king_f and self.double_suited_both_J_high_at_least_f:
            if self.no_of_pair_above_10_f >= 2 and self.four_high_cards_above_10_with_an_ace_f:
                print('5k strat qualified: Double suited AJ + two pair above 10 + four high cards above 10')
                return True
        # three pair
        if self.no_of_pair_above_10_f >= 2 and (self.no_of_pair_above_10_f + self.medium_pair_at_least_7_f) >= 3:
            if self.double_suited_both_J_high_at_least_f:
                print('5k strat qualified: Two pair above 10 + one pair above 7 + double suited J high')
                return True
        # two pairs 10 or above double suited
        if self.no_of_pair_above_10_f >= 2 and \
                (self.double_suited_both_J_high_at_least_f or self.four_running_cards_with_at_most_three_gap or self.three_running_cards_with_at_most_three_gaps_f):
            print('5k strat qualified: Two pair above 10 + double suited J high or four_running_cards_with_at_most_three_gap or three_running_cards_with_at_most_three_gaps_f')

        return False

    def extra_pre_flop_hands_to_play(self):
        """
        1) Pair of kings, double suited with one suited to king + Four running cards to king with one gap

        2) four running cards, triple suited lowest card is 8

        3) Double suited AK with lower cards all running

        4) KK double suited with three lower running cards with a max gap of 2 between three cards.

        5) Suited ace with one high pair Q+

        6) Suited ace with two pair above 10

        8) Suited ace + pair + 3 card wrap that involves the pair (i.e. wrap plus pair!)

        These are hands I saw other pro's play like Vidi.
        x) AK Double suited with 4 medium running cards like 6 7 8 9, I think I'll make 5 the smallest card I'll play,
        ie 8 7 6 5 will be the smallest running 4 running combo I'll play.
        And I'll play it if it has at most 2 gaps between the running cards.
        (reference - see strong hands screenshots number 73)
        """
        # 1) Pair of kings, double suited with one suited to king + Four running cards to king with one gap
        if self.single_suited_pair_of_kings and self.four_running_cards_with_at_most_three_gap:
            print('extra_pre_flop_hand qualified: Scenario 1 Pair of kings, double suited with one suited to king + Four running cards to king with one gap')
            return True

        # REMOVED BELOW, it's too weak, can add back later if I change my mind
        # 2) four running cards, triple suited lowest card is 8
        # if self.four_running_cards_with_at_most_three_gap and self.triple_suited_f:
        #     print('extra_pre_flop_hand qualified: Scenario 2 four running cards, triple suited lowest card is 8')
        #     return True

        # 3) Double suited AK with lower cards all running
        extra_pre_flop_hand_to_play = False
        if self.single_suited_pair_of_kings and self.four_running_cards_with_at_most_three_gap:
            print('extra_pre_flop_hand qualified: Scenario 3) double suitedAK + 4 running cards in my hand')
            extra_pre_flop_hand_to_play = True

        # 4) KK double suited with three lower running cards with a max gap of 3 between three cards.
        if self.single_suited_pair_of_kings and self.three_running_cards_with_at_most_three_gaps_f:
            print('extra_pre_flop_hand qualified: Scenario 4) double suited kings with lower running cards')
            extra_pre_flop_hand_to_play = True

        # 5) # Suited ace with one high pair Q+
        if self.single_suited_ace_f and self.high_pair_at_least_Q_f:
            print('extra_pre_flop_hand qualified: Scenario 5) suited ace + one high pair Q high at least in my hand')
            extra_pre_flop_hand_to_play = True

        # 6) Suited ace with two pair above 10
        if self.single_suited_ace_f and self.two_pair_at_least_10_f:
            print('extra_pre_flop_hand qualified: Scenario 6) suited ace + two pair at least 10 high in my hand')
            extra_pre_flop_hand_to_play = True

        # 8) 
        # Suited ace + pair + 3 card wrap that involves the pair (i.e. wrap plus pair!)
        # e.g. A 10 10 9 7 2; flop 8 6 2 and 10 7 5
        # There is something stronger about having the pair in the wrap, than say having Q Q 10 9 7
        # Because more of the cards are taken! So the opp cannot have much of it, or if he does it's not as strong! at least on one of the boards
        if self.single_suited_ace_f and self.is_three_card_wrap_plus_pair_in_my_hand:
            print('extra_pre_flop_hand qualified: Scenario 8) suited ace + three card wrap plus pair in my hand')
            extra_pre_flop_hand_to_play = True

        # All 6 cards connected
        if self.six_cards_connected:
            # This condition is met if any of the three following are True:
            # self.five_running_cards_one_gap_one_pair or self.six_running_cards_at_most_two_gaps or
            # self.four_card_wrap_with_at_most_one_gap_with_pair_double_suited_
            print('extra_pre_flop_hand qualified: 6 running cards in my hand')
            extra_pre_flop_hand_to_play = True

        # AK suited with smaller cards that make a wrap with no more than one gap
        # eg AK 10 7 5 4 or AK 10 6 5 4
        if self.double_suited_ace_or_king_with_one_ace_suited_f and self.four_running_cards_with_at_most_three_gap:
            print('extra_pre_flop_hand qualified: double suited AK + three card wrap in my hand')
            extra_pre_flop_hand_to_play = True

        return extra_pre_flop_hand_to_play


def read_white_text_on_image(image_path, ss):
    # Grayscale, Gaussian blur, Otsu's threshold
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3,3), 0)
    thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]

    # Morph open to remove noise and invert image
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
    invert = 255 - opening

    image_string_detected = pytesseract.image_to_string(invert, lang='eng', config='--psm 6')

    # If number is successfully detected, then use it
    if not image_string_detected:
        # verify it was Checked by scanning the button; if it is a blue background it means it is a check.

        # crop the right side of the image so none of the white 'check' is in the picutre, then detect blue colour
        im = Image.open(image_path)
        cropped_image_for_blue = im.crop((120, 8, 200, 200))
        pixels = list(ss.getdata())
        total_pixels = len(pixels)
        num_of_blue_pixel = 0
        for pixel in pixels:
            r, g, b, c = pixel
            if b > 110:
                num_of_blue_pixel += 1
        if num_of_blue_pixel >= 0.8*total_pixels:
            return 0
        else:
            print('HITTING A BREAKPOINT!! no number detected on button and not enough blue on button detected')
            ss.show()
            breakpoint()
    # If number not
    else:
        # number_on_button looks something like Call 1:64 or Call 0.40 or Call'2:24 or Call'13.44
        # Gather all the numbers into a string
        bet_amount = ''
        for num in image_string_detected:
            try:
                print(f'num in try looks like: {num}')
                if num == 'i':
                    num = 1
                curr_num = int(num)
                bet_amount = bet_amount + f'{curr_num}'
            except:
                print(f'num in except looks like: {num}')
        # add decimal point to three spaces from the right
        if len(bet_amount) >= 3:
            bet_amount = bet_amount[:len(bet_amount)-2] + '.' + bet_amount[len(bet_amount)-2:]
        try:
            final_bet_amount = float(bet_amount)
            return final_bet_amount
        except:
            print(f'HITTING A BREAKPOINT!! bet amount looks like {bet_amount}')
            ss.show()
            breakpoint()

def scan_call_button_to_see_bet_amount():
    """
    This function simply scans my 'call' button at the bottom of the screen, which shows the
    largest bet amount that I need to call to continue the hand.

    (R)!!! Two things to note:
    1) The detector cannot detect 'checks', because of the blur background of the button.
    so when it is my turn and I want to see if it has been 'checked' - do two things 1) the detector is ''
    and 2) scan a bit of the background of the button and check that it is blue.

    2) Otherwise if there is an amount to call the background of the button is green and it detects fine.
    """
    # Take ss of the amount on my button
    ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/largest_bet_size_my_button.png", region=(892, 1607, 149, 41))
    # ss.show()

    image_path = f"{sys.path[0]}/photo_dump/largest_bet_size_my_button.png"
    final_bet_amount = read_white_text_on_image_my_button_bet_size(image_path, ss)

    return final_bet_amount


class RunPreFlop(PreFlopHandCombinations):

    def __init__(self, my_position, num_list, suit_list, big_blind):
        PreFlopHandCombinations.__init__(self, my_position, num_list, suit_list)
        self.big_blind = big_blind
        self.pre_flop_bet_amount = scan_call_button_to_see_bet_amount()

    def limped_or_3_bet_to_me_pre_flop(self):
        """
        This function tells us whether it has been limped to us or has been three_bet behind or more.

        The way to calculate is to scan my button and see what the amount is to call.

        Then there is a running 'pot' amount, and it includes the bet I am facing.
        So if you subtract the amount I need to call from the running bet, you get a good idea of whether it's been
        bet, 3-bet or more.
        """
        if self.pre_flop_bet_amount <= self.big_blind:
            return 'limped'
        elif self.big_blind < self.pre_flop_bet_amount <= 5 * self.big_blind:
            return 'bet'
        elif 5 * self.big_blind < self.pre_flop_bet_amount <= 10 * self.big_blind:
            return 'three_bet'
        else:
            return 'four_bet'

    def action_pre_flop(self, limped_or_3_bet_to_me_pre_flop, does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
        """
        N.B. I have given thought to playing in position pre_flop given my exploit and first_bettor rely on being in position.
        """
        premium_positions = (5, 6)
        # 1) Very strong hands- willing to get it all in pre_flop with these hands
        if self.double_suited_aces_f:
            print('I have double suited aces pre_flop!!!! BETTING')
            return 'BET'
        elif self.aces_with_other_high_cards_double_suited_f:
            print('I have aces double suited with only one suit to ace but with three other high unpaired cards in my hand, BETTING')
            return 'BET'
        elif self.double_suited_ace_or_king_with_one_ace_suited_f:
            if self.four_high_cards_above_10_with_an_ace_f:
                print('5k strat qualified: double suited AK + four cards above 10 with an ace')
                return True

        # 2) 5k strat hands
        elif does_my_hand_meet_5k_strat or self.aces_with_one_other_high_pair_double_suited_f:
            # I have thought about including my_position to this play, but I would act the same in position or OOP.
            print('my hand met one of the pre_flop 5k strat')
            logger.info('my hand met one of the pre_flop 5k strat')

            if limped_or_3_bet_to_me_pre_flop == 'limped':
                return 'BET'  # I am betting
            elif limped_or_3_bet_to_me_pre_flop == 'BET':
                # TO DO: add here if I am in position to three-bettor call,
                # or if there are other players who have called, then call,
                # otherwise consider foldinig, being hu OOP is not ideal.
                return 'CALL'
            elif limped_or_3_bet_to_me_pre_flop == 'three_bet':
                return 'CALL'
            elif limped_or_3_bet_to_me_pre_flop == 'four_bet':
                # TO DO: FOLD HERE, ADD SPR consideration, if I've put more than 40% of
                # my stack in then just go with it.
                return 'FOLD'

        elif extra_pre_flop_hands_to_play:
            print('my hand met the extra_hands to play pre_flop')
            logger.info('my hand met the extra_hands to play pre_flop')
            if self.my_position in premium_positions:
                if limped_or_3_bet_to_me_pre_flop == 'limped':
                    return 'BET'
                elif limped_or_3_bet_to_me_pre_flop == 'BET':
                    # TO DO: FOLD HERE, ADD SPR consideration, if I've put more than 40% of
                    # my stack in then just go with it.
                    return 'CALL'
            else:
                if limped_or_3_bet_to_me_pre_flop == 'limped':
                    return 'CALL'

        print('my hand did not meet criteria for 5k strat or extra_hands strat pre_flop, so folding')
        logger.info('my hand did not meet 5k strat or extra_hands strat pre_flop, so folding')
        return 'FOLD'

    def pre_flop_action(self, does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
        limped_or_3_bet_to_me_pre_flop = self.limped_or_3_bet_to_me_pre_flop()

        pre_flop_action = self.action_pre_flop(limped_or_3_bet_to_me_pre_flop, does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)
        extra_information = dict()
        extra_information['opp_bet_pre_flop'] = False
        extra_information['opp_three_bet_pre_flop'] = False
        extra_information['i_bet_pre_flop'] = False

        # Record the action pre_flop in extra_information
        if pre_flop_action == 'BET':
            extra_information['i_bet_pre_flop'] = True

        if pre_flop_action == 'CALL':
            if limped_or_3_bet_to_me_pre_flop == 'bet':
                extra_information['opp_bet_pre_flop'] = True
            elif limped_or_3_bet_to_me_pre_flop in ('three_bet', 'four_bet'):
                extra_information['opp_three_bet_pre_flop'] = True
            else:  # limped_or_3_bet_to_me_pre_flop == limped
                extra_information['limped_pre_flop'] = True

        if self.pre_flop_bet_amount == 0 and pre_flop_action == 'FOLD':
            # EDGE CASE: everyone checked to me, and I am big blind
            pre_flop_action = 'CALL'
        return pre_flop_action, extra_information

# x = RunPreFlop()
# print(scan_call_button_to_see_bet_amount())
# print(x.pre_flop_action())
