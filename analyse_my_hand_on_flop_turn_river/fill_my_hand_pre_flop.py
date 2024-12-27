"""
EXTRA NOTES:
- Note the 'raise'/'bet' button always says 'bet' after the flop and 'raise' before the flop; but they represent the same thing.

"""

import logging
logging.getLogger('PIL').setLevel(logging.ERROR)
from collections import defaultdict
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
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


class PreFlopHandCombinations:
    """
    This class defined all the general functions that helps to build up the type of hand;
    e.g. singleSuitedAce, TwoPairedHighCard, etc.
    """

    def __init__(self, my_position, num_list, suit_list):
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list

        # special hand from play in December 2024 - Four high cards above 10 double suited with ace
        self.four_high_cards_above_10_with_ace_double_suited_f = self.four_high_cards_above_10_with_ace_double_suited()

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

        # three card wrap plus pair (smallest card is >= 7)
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

    def four_high_cards_above_10_with_ace_double_suited(self):
        num_list_set = list(set(self.num_list))
        if self.num_list[0] == 14:
            if sum(num for num in num_list_set if num >= 10) >=4:  # 4 high running cards
                # Check that we are double suited to any of the four cards
                index_of_num_higher_than_10 = [self.num_list.index(num) for num in self.num_list if num >= 10]
                all_four_suits = ['S', 'C', 'H' 'D']
                suited_higher_than_10 = 0
                for index in index_of_num_higher_than_10:
                    curr_suit = self.suit_list[index]
                    if curr_suit in all_four_suits:
                        if self.suit_list.count(curr_suit) >= 2:
                            suited_higher_than_10 += 1
                            all_four_suits.remove(curr_suit)
                if suited_higher_than_10 >= 2:
                    return True
        return False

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
        """Returns True if we have double suited kings at least, so if one suit is ace then that
        qualifies too of course"""
        # covers case where we have exactly double suited kings, which the above doesn't cover
        if not (self.num_list.count(13) +  self.num_list.count(14))>= 2:
            return False, False
        index_of_kings = [pos for pos,i in enumerate(self.num_list) if i in(13, 14)]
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
        This function will retur True if we are triple suited and at least one suit is to ace and another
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
        if len(num_list_dupes_removed) == 4:
            # total gap at most 3
            if (num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 6:
                # no gap of 3 btw any two cards
                if num_list_dupes_removed[0] - num_list_dupes_removed[1] <= 3 and num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 3 and num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 3:
                    if num_list_dupes_removed[3] >= 4:
                        return True
        if len(num_list_dupes_removed) == 5:
            # check first four card combi
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 6) and \
                    (num_list_dupes_removed[0] - num_list_dupes_removed[1] <= 3 and num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 3 and num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 3:
                if num_list_dupes_removed[3] >= 4:
                    return True
            # check second four card combi
            if (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 3 and num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 3 and num_list_dupes_removed[3] - num_list_dupes_removed[4] <= 3:
                    if num_list_dupes_removed[4] >= 4:
                        return True
        if len(num_list_dupes_removed) == 6:
            if ((num_list_dupes_removed[0] - num_list_dupes_removed[1]) + (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 6) and \
                    (num_list_dupes_removed[0] - num_list_dupes_removed[1] <= 3 and num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 3 and num_list_dupes_removed[2] - num_list_dupes_removed[3]) <= 3:
                if num_list_dupes_removed[3] >= 4:
                    return True
            if (num_list_dupes_removed[1] - num_list_dupes_removed[2]) + (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[1] - num_list_dupes_removed[2] <= 3 and num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 3 and num_list_dupes_removed[3] - num_list_dupes_removed[4] <= 3:
                    if num_list_dupes_removed[4] >= 4:
                        return True
            if (num_list_dupes_removed[2] - num_list_dupes_removed[3]) + (num_list_dupes_removed[3] - num_list_dupes_removed[4]) + (num_list_dupes_removed[4] - num_list_dupes_removed[5]) <= 6:
                # go gap of 3 btw any two cards
                if num_list_dupes_removed[2] - num_list_dupes_removed[3] <= 3 and num_list_dupes_removed[3] - num_list_dupes_removed[4] <= 3 and num_list_dupes_removed[4] - num_list_dupes_removed[5] <= 3:
                    if num_list_dupes_removed[5] >= 4:
                        return True
        return False

    def three_running_cards_with_at_most_three_gaps(self):
        """SEE extra pre_flop_hands; double suited kings with lower running cards.
        Three gaps, but the three gaps cannot be between two of the cards!"""
        set_num_list = set(self.num_list)
        num_list_dupes_removed = list(sorted(set_num_list, reverse=True))

        if len(num_list_dupes_removed) < 3:
            return False
        for i in range(len(num_list_dupes_removed)-2):
            if (num_list_dupes_removed[i] - num_list_dupes_removed[i+1]) + \
                    (num_list_dupes_removed[i+1] - num_list_dupes_removed[i+2]) <= 5:  # 10 8 5 for example
                # check no three gaps between any two of the nums
                if num_list_dupes_removed[i] - num_list_dupes_removed[i+1] <= 3 and num_list_dupes_removed[i+1] - num_list_dupes_removed[i+2] <= 3:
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
            # 10 9 8 7 6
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

        return (three_running_cards_no_gap_two_pair, four_running_cards_no_gap_one_pair,
                five_running_cards_at_most_two_gaps_one_pair, six_running_cards_at_most_two_gaps)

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

        N.B. Only considering three card wraps higher than 7.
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
            # if the lowest card is lower than 7, then don't play it, could be dominated
            if combo[2] < 7:
                continue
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
            if i + 3 > len(num_list_unique_nums)-1:
                # there is no more 4 card combis from index 'i'
                break
            if num_list_unique_nums[i+3] < 4:
                # Limit it to 4-card wraps where lowest card is 4 at least
                break
            for j in range(i, i+3):
                total_gap += num_list_unique_nums[j] - num_list_unique_nums[j+1]
            if total_gap <= 4:  # at most 1 gap between the 4 running cards
                return True
        return False

    def four_card_wrap_with_at_most_one_gap_with_pair_double_suited(self):
        """
        N.B. Initially I thought that the pair should be among the 4 card wrap, but when I think about
        it, I don't think it makes a difference, so just check that there is a pair.
        """
        # four card wrap with at most one gap
        if not self.four_card_wrap_with_at_most_one_gap_f:
            return False
        # check that we have at least a pair - so len of num_list should be less than 6.
        if len(set(self.num_list)) == 6:
            return False
        if not self.double_suited_f:
            return False
        return True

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
