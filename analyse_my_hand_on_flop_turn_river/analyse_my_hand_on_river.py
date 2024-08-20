"""
Information I need to make best river decision possible:
1. Do I have the nuts on either/both board (absolute coconuts vs. nuts)?
Two people can have nut straight but two people cannot have nut flush; the latter is absolute coconuts.
2. Was I last aggressor on turn?
3. Did nuts change on either board with the river card?
4. Any draws (especially flush draws) on the turn that missed?/ got there
5. What is the SPR of those still in pot?
6. Anyone ahead of me to act / are we heads up?
"""
from collections import Counter
import logging
from exploit import possible_exploit_on_river
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


class AnalyseMyHandOnRiver:
    def __init__(self, num_list, suit_list, river1, river2):
        # As a learning point, the order that you initialize attribute matters; you cannot reference an attribute inside another if you have not initialized it.
        self.num_list = num_list
        self.suit_list = suit_list

        self.river1 = river1
        self.river2 = river2
        self.river1_nums = [card[0] for card in self.river1]
        self.river2_nums = [card[0] for card in self.river2]

        # Check what is available to hit on the river - copied the below straight from the turn
        # Did board pair
        self.did_board_pair_on_river_generator = self.did_board_pair_on_river()
        self.did_board_pair_on_river1 = self.did_board_pair_on_river_generator[0]
        self.board_pair_top_card_river1 = self.did_board_pair_on_river_generator[1]
        self.count_of_each_nums_on_river1 = self.did_board_pair_on_river_generator[2]  # a dictionary Counter from collections
        self.did_board_pair_on_river2 = self.did_board_pair_on_river_generator[3]
        self.board_pair_top_card_river2 = self.did_board_pair_on_river_generator[4]
        self.count_of_each_nums_on_river2 = self.did_board_pair_on_river_generator[5]
        # Did flush complete
        self.flush_complete_on_river = self.flush_completed_on_river()
        self.did_flush_completed_on_river1 = self.flush_complete_on_river[0]
        self.nut_flush_nums_river1 = self.flush_complete_on_river[1]
        self.nut_flush_suit_river1 = self.flush_complete_on_river[2]
        self.did_flush_completed_on_river2 = self.flush_complete_on_river[3]
        self.nut_flush_nums_river2 = self.flush_complete_on_river[4]
        self.nut_flush_suit_river2 = self.flush_complete_on_river[5]
        # Did straight complete
        self.any_straight_completed_on_river_generator = self.any_straight_completed_on_river()
        self.did_straight_complete_on_river1 = self.any_straight_completed_on_river_generator[0]
        self.two_card_combi_completing_straight_on_river1 = self.any_straight_completed_on_river_generator[1]
        self.did_straight_complete_on_river2 = self.any_straight_completed_on_river_generator[2]
        self.two_card_combi_completing_straight_on_river2 = self.any_straight_completed_on_river_generator[3]
        # Did straight flush complete
        self.two_card_straight_flush_on_river_combis = self.two_card_straight_flush_combis_on_river_generator()

    def did_board_pair_on_river(self):
        """
        This function returns:
        1) If the board paired
        2) If the board paired the highest card.
        3) Count of each river nums using Counter from collections library
        """
        river1_nums = [card[0] for card in self.river1]
        river2_nums = [card[0] for card in self.river2]
        board_paired_highest_card_river1 = False
        board_paired_highest_card_river2 = False

        count_of_each_nums_on_river1 = Counter(river1_nums)  # Counter(10: 2, 7: 1, 4: 1})
        count_of_each_nums_on_river2 = Counter(river2_nums)
        board_paired_river1 = True if any(count_of_each_nums_on_river1[num] >=2 for num in count_of_each_nums_on_river1) else False
        board_paired_river2 = True if any(count_of_each_nums_on_river2[num] >=2 for num in count_of_each_nums_on_river2) else False

        if len(set(river1_nums)) <= 4:
            if count_of_each_nums_on_river1[self.river1[0][0]] >= 2:
                board_paired_highest_card_river1 = True
        if len(set(river2_nums)) <= 4:
            if count_of_each_nums_on_river2[self.river2[0][0]] >= 2:
                board_paired_highest_card_river2 = True

        return board_paired_river1, board_paired_highest_card_river1, count_of_each_nums_on_river1, board_paired_river2, board_paired_highest_card_river2, count_of_each_nums_on_river2

    def flush_completed_on_river(self):
        """
        This function will return:
        1) if there is a flush completed on river
        2) What the nut flush nums card is
        3) What the nut flush suit card is

        Before, I did not check if the nut flush nums is on the other board, but now I do check in the logic below.
        """
        river1_suit = [card[1] for card in self.river1]
        river2_suit = [card[1] for card in self.river2]

        suit_counter_river1 = Counter(river1_suit)  # Counter({'C': 2, 'S': 1, 'H': 2})
        suit_counter_river2 = Counter(river2_suit)  # Counter({'C': 2, 'S': 1, 'H': 2})

        is_flush_completed_river1 = True if any(suit_counter_river1[count] >= 3 for count in suit_counter_river1) else False
        is_flush_completed_river2 = True if any(suit_counter_river2[count] >= 3 for count in suit_counter_river2) else False
        nut_flush_nums_river1 = None
        nut_flush_nums_river2 = None
        nut_flush_suit_river1 = None
        nut_flush_suit_river2 = None

        if is_flush_completed_river1:
            for suit in suit_counter_river1:
                if suit_counter_river1[suit] >= 3:
                    nut_flush_suit_river1 = suit
            # Look for the nut flush nums - check on other board too, as it could be there
            potential_nut_flush_nums_river1 = 14
            while potential_nut_flush_nums_river1 >= 2:
                if [potential_nut_flush_nums_river1, nut_flush_suit_river1] not in self.river1 and \
                   [potential_nut_flush_nums_river1, nut_flush_suit_river1] not in self.river2:
                    nut_flush_nums_river1 = potential_nut_flush_nums_river1
                    break
                else:
                    potential_nut_flush_nums_river1 -= 1

        if is_flush_completed_river2:
            for suit in suit_counter_river2:
                if suit_counter_river2[suit] >= 3:
                    nut_flush_suit_river2 = suit
            # Look for the nut flush nums - check on other board too, as it could be there
            potential_nut_flush_nums_river2 = 14
            while potential_nut_flush_nums_river2 >= 2:
                if [potential_nut_flush_nums_river2, nut_flush_suit_river2] not in self.river1 and \
                   [potential_nut_flush_nums_river2, nut_flush_suit_river2] not in self.river2:
                    nut_flush_nums_river2 = potential_nut_flush_nums_river2
                    break
                else:
                    potential_nut_flush_nums_river2 -= 1

        # Nullify if board paired
        if self.did_board_pair_on_river1:
            is_flush_completed_river1, nut_flush_nums_river1, nut_flush_suit_river1 = False, None, None
        if self.did_board_pair_on_river2:
            is_flush_completed_river2, nut_flush_nums_river2, nut_flush_suit_river2 = False, None, None

        return is_flush_completed_river1, nut_flush_nums_river1, nut_flush_suit_river1, is_flush_completed_river2, nut_flush_nums_river2, nut_flush_suit_river2

    def any_straight_completed_on_river(self):
        """
        This function will return:
        1) If there is a made straight on the river
        2) A list of two card combis that complete the straight

        self.river1 looks like [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C'], [2, 'S']

        N.B. For there to be a straight, there must be at most 2 'gaps' between 3 cards.
        Check this first.
        THen get the combi of two cards that complete this straight;
        can do this easily by checking how many gaps are between the 3 cards,
        e.g. 9 6 5 if two gaps then only one combi
        e.g. 9 7 6 if one gap, then two combis
        e.g. 9 8 7 if three gaps, then three combis
        There are the only possibilities.
        """
        two_card_completing_straights_river_1 = []
        two_card_completing_straights_river_2 = []
        river1_numbers = [card[0] for card in self.river1]
        river2_numbers = [card[0] for card in self.river2]

        if river1_numbers[0] == 14:
            river1_numbers += [1]
        if river2_numbers[0] == 14:
            river2_numbers += [1]

        # river 1
        # N.B. we don't care about edge case going over 14, because later on I will just never have it, so no issue here if I don't code
        # something separate for it.
        for i in range(len(river1_numbers)-2):
            curr_three = [river1_numbers[i], river1_numbers[i+1], river1_numbers[i+2]]
            total_gap = (river1_numbers[i] - river1_numbers[i+1]) + (river1_numbers[i+1] - river1_numbers[i+2])
            if total_gap == 4:  # 9 6 5
                two_card_completing_straights_river_1.append(sorted([num for num in range(river1_numbers[i+2], river1_numbers[i]) if num not in curr_three], reverse=True))
            if total_gap == 3:  # 9 7 6
                if river1_numbers[i] - river1_numbers[i+1] == 2:  # 9 7 6
                    two_card_completing_straights_river_1.append([river1_numbers[i]+1, river1_numbers[i]-1])
                    two_card_completing_straights_river_1.append([river1_numbers[i]-1, river1_numbers[i+2]-1])
                elif river1_numbers[i] - river1_numbers[i+1] == 1:  # 9 8 6
                    two_card_completing_straights_river_1.append([river1_numbers[i]+1, river1_numbers[i+1]-1])
                    two_card_completing_straights_river_1.append([river1_numbers[i+1]-1, river1_numbers[i+2]-1])
            if total_gap == 2:  # 9 8 7
                two_card_completing_straights_river_1.append([river1_numbers[i]+2, river1_numbers[i]+1])
                two_card_completing_straights_river_1.append([river1_numbers[i]+1, river1_numbers[i+2]-1])
                two_card_completing_straights_river_1.append([river1_numbers[i+2]-1, river1_numbers[i+2]-2])

        # river 2
        for i in range(len(river2_numbers)-2):
            curr_three = [river2_numbers[i], river2_numbers[i+1], river2_numbers[i+2]]
            total_gap = (river2_numbers[i] - river2_numbers[i+1]) + (river2_numbers[i+1] - river2_numbers[i+2])
            if total_gap == 4:  # 9 6 5
                two_card_completing_straights_river_2.append(sorted([num for num in range(river2_numbers[i+2], river2_numbers[i]) if num not in curr_three], reverse=True))
            if total_gap == 3:  # 9 7 6
                if river2_numbers[i] - river2_numbers[i+1] == 2:  # 9 7 6
                    two_card_completing_straights_river_2.append([river2_numbers[i]+1, river2_numbers[i]-1])
                    two_card_completing_straights_river_2.append([river2_numbers[i]-1, river2_numbers[i+2]-1])
                elif river2_numbers[i] - river2_numbers[i+1] == 1:  # 9 8 6
                    two_card_completing_straights_river_2.append([river2_numbers[i]+1, river2_numbers[i+1]-1])
                    two_card_completing_straights_river_2.append([river2_numbers[i+1]-1, river2_numbers[i+2]-1])
            if total_gap == 2:  # 9 8 7
                two_card_completing_straights_river_2.append([river2_numbers[i]+2, river2_numbers[i]+1])
                two_card_completing_straights_river_2.append([river2_numbers[i]+1, river2_numbers[i+2]-1])
                two_card_completing_straights_river_2.append([river2_numbers[i+2]-1, river2_numbers[i+2]-2])

        # Sort the two_card_combis
        two_card_completing_straights_river_1 = sorted(two_card_completing_straights_river_1, reverse=True)
        two_card_completing_straights_river_2 = sorted(two_card_completing_straights_river_2, reverse=True)

        # Nullification - if board paired of flush completed
        if self.did_flush_completed_on_river1 or self.did_board_pair_on_river1:
            two_card_completing_straights_river_1 = []
        if self.did_flush_completed_on_river2 or self.did_board_pair_on_river2:
            two_card_completing_straights_river_2 = []

        straight_completed_on_river1 = True if two_card_completing_straights_river_1 else False
        straight_completed_on_river2 = True if two_card_completing_straights_river_2 else False

        # Any not real combis in two_card_completing_straights_river_1, remove, because I reference two_card_completing_straights_river_1[0] in other functions
        final_two_card_completing_straights_river_1 = []
        if two_card_completing_straights_river_1:
            for enum,combi in enumerate(two_card_completing_straights_river_1):
                if any(card > 14 for card in combi):
                    pass
                else:
                    final_two_card_completing_straights_river_1.append(combi)
        final_two_card_completing_straights_river_2 = []
        if two_card_completing_straights_river_2:
            for enum,combi in enumerate(two_card_completing_straights_river_2):
                if any(card > 14 for card in combi):
                    pass
                else:
                    final_two_card_completing_straights_river_2.append(combi)

        return straight_completed_on_river1, final_two_card_completing_straights_river_1, straight_completed_on_river2, final_two_card_completing_straights_river_2

    def two_card_straight_flush_combis_on_river_generator(self):
        """
        Returns all two card straight flush combis.
        Just like on the turn the way to detect is to filter by flush draws, there can only ever
        be one set of flush cards that make a straight flush!
        """
        river1_suit = [card[1] for card in self.river1]
        river2_suit = [card[1] for card in self.river2]
        suit_counter_river1 = Counter(river1_suit)  # Counter({'C': 3, 'S': 1, 'H': 1})
        suit_counter_river2 = Counter(river2_suit)
        flush_suit_river1 = None
        flush_suit_river2 = None

        for suit in suit_counter_river1:
            if suit_counter_river1[suit] >= 3:
                flush_suit_river1 = suit
        for suit in suit_counter_river2:
            if suit_counter_river2[suit] >= 3:
                flush_suit_river2 = suit

        two_card_straight_flush_combis_on_river = []
        # river1_nums will be of length 0, 3, 4 or 5 (5 if all cards on river are of the same suit)
        river1_nums = [card[0] for card in self.river1 if card[1] == flush_suit_river1]
        river2_nums = [card[0] for card in self.river2 if card[1] == flush_suit_river2]

        if self.did_flush_completed_on_river1:
            if river1_nums:
                for i in range(3):  # consider first to third cards, then second to fourth card then third to fifth
                    # No need to considered paired cards because river1_nums and river2_nums consist of cards of the same suit
                    if i == 0:
                        highest_turn_num = river1_nums[0]
                        lowest_turn_num = river1_nums[2]
                    elif i == 1 and len(river1_nums) == 4:
                        highest_turn_num = river1_nums[1]
                        lowest_turn_num = river1_nums[3]
                    elif i == 2 and len(river1_nums) == 5:
                        highest_turn_num = river1_nums[1]
                        lowest_turn_num = river1_nums[3]
                    else:
                        break

                    # Check for straight flush combis
                    if highest_turn_num - lowest_turn_num > 4:
                        # no straight flush, cards are too far apart
                        pass
                    else:
                        # one gapper 9 7 6
                        if highest_turn_num - lowest_turn_num == 3:
                            gap_card = None
                            for gap in range(lowest_turn_num, highest_turn_num + 1):
                                if gap not in river1_nums:
                                    gap_card = gap
                                    break
                            # 10, 8
                            two_card_straight_flush_combis_on_river.append([[highest_turn_num + 1, flush_suit_river1], [gap_card, flush_suit_river1]])
                            # 8 5
                            two_card_straight_flush_combis_on_river.append([[gap_card, flush_suit_river1], [lowest_turn_num - 1, flush_suit_river1]])

                        # two gapper 9 6 5
                        if highest_turn_num - lowest_turn_num == 4:
                            two_straight_num_card = []  # 7 8
                            for gap in range(lowest_turn_num, highest_turn_num):
                                if gap not in river1_nums:
                                    two_straight_num_card.append(gap)
                            two_straight_num_card = two_straight_num_card
                            two_card_straight_flush_combis_on_river.append([[two_straight_num_card[1], flush_suit_river1], [two_straight_num_card[0], flush_suit_river1]])

                        # no gapper 9 8 7
                        if highest_turn_num - lowest_turn_num == 2:
                            two_card_straight_flush_combis_on_river.append([[highest_turn_num+2, flush_suit_river1], [highest_turn_num+1, flush_suit_river1]])
                            two_card_straight_flush_combis_on_river.append([[highest_turn_num+1, flush_suit_river1], [lowest_turn_num-1, flush_suit_river1]])
                            two_card_straight_flush_combis_on_river.append([[lowest_turn_num-1, flush_suit_river1], [lowest_turn_num-2, flush_suit_river1]])

        if self.did_flush_completed_on_river2:
            if river2_nums:
                for i in range(3):  # consider first to third cards, then second to fourth card then third to fifth
                    # No need to considered paired cards because river1_nums and river2_nums consist of cards of the same suit
                    if i == 0:
                        highest_turn_num = river2_nums[0]
                        lowest_turn_num = river2_nums[2]
                    elif i == 1 and len(river2_nums) == 4:
                        highest_turn_num = river2_nums[1]
                        lowest_turn_num = river2_nums[3]
                    elif i == 2 and len(river2_nums) == 5:
                        highest_turn_num = river2_nums[1]
                        lowest_turn_num = river2_nums[3]
                    else:
                        break

                    # Check for straight flush combis
                    if highest_turn_num - lowest_turn_num > 4:
                        # no straight flush, cards are too far apart
                        pass
                    else:
                        # one gapper 9 7 6
                        if highest_turn_num - lowest_turn_num == 3:
                            gap_card = None
                            for gap in range(lowest_turn_num, highest_turn_num + 1):
                                if gap not in river2_nums:
                                    gap_card = gap
                                    break
                            # 10, 8
                            two_card_straight_flush_combis_on_river.append([[highest_turn_num + 1, flush_suit_river2], [gap_card, flush_suit_river2]])
                            # 8 5
                            two_card_straight_flush_combis_on_river.append([[gap_card, flush_suit_river2], [lowest_turn_num - 1, flush_suit_river2]])

                        # two gapper 9 6 5
                        if highest_turn_num - lowest_turn_num == 4:
                            two_straight_num_card = []  # 7 8
                            for gap in range(lowest_turn_num, highest_turn_num):
                                if gap not in river2_nums:
                                    two_straight_num_card.append(gap)
                            two_straight_num_card = two_straight_num_card
                            two_card_straight_flush_combis_on_river.append([[two_straight_num_card[1], flush_suit_river2], [two_straight_num_card[0], flush_suit_river2]])

                        # no gapper 9 8 7
                        if highest_turn_num - lowest_turn_num == 2:
                            two_card_straight_flush_combis_on_river.append([[highest_turn_num+2, flush_suit_river2], [highest_turn_num+1, flush_suit_river2]])
                            two_card_straight_flush_combis_on_river.append([[highest_turn_num+1, flush_suit_river2], [lowest_turn_num-1, flush_suit_river2]])
                            two_card_straight_flush_combis_on_river.append([[lowest_turn_num-1, flush_suit_river2], [lowest_turn_num-2, flush_suit_river2]])

        return two_card_straight_flush_combis_on_river

    def did_i_river_quads_or_house_on_river(self):
        """
        Check to see if I have
        - quads
        - nut house; 10 10 4 and I have 10 4
        - any house; 10 10 4 2 and I have 10 2
        - overhouse; 10 4 4 and I have 10 10
        - underhouse; 10 10 4 and I have 4 4
        - trips; 10 10 3 and I have 10 but no 3 (reminder - need to add trips to flop and turn consideration)

        nuttish house with overhouse available I will consider just as house, not nut house.
        e.g. 10 4 4 and I have 10 4 => 'some house'
        """
        what_house_did_i_hit_river1 = None
        what_house_did_i_hit_river2 = None
        paired_cards_in_my_hand = set(card for card in self.num_list if self.num_list.count(card) >= 2)
        paired_cards_on_river1 = set(card for card in self.count_of_each_nums_on_river1 if self.count_of_each_nums_on_river1[card] >= 2)
        paired_cards_on_river2 = set(card for card in self.count_of_each_nums_on_river2 if self.count_of_each_nums_on_river2[card] >= 2)
        unpaired_cards_on_river1 = set(card for card in self.count_of_each_nums_on_river1 if self.count_of_each_nums_on_river1[card] == 1)
        unpaired_cards_on_river2 = set(card for card in self.count_of_each_nums_on_river2 if self.count_of_each_nums_on_river2[card] == 1)
        paired_cards_on_river1_list = list(paired_cards_on_river1)  # need it in list form for indexing below
        paired_cards_on_river2_list = list(paired_cards_on_river2)  # need it in list form for indexing below

        if paired_cards_on_river1:
            # river 1:
            # check for quads
            for card in self.count_of_each_nums_on_river1:
                if self.count_of_each_nums_on_river1[card] == 2:
                    if self.num_list.count(card) == 2:
                        what_house_did_i_hit_river1 = 'quads'
                elif self.count_of_each_nums_on_river1[card] == 3:
                    if card in self.num_list:
                        what_house_did_i_hit_river1 = 'quads'
            # Consider the quads case where three of a nums is on the flop and the 4th is in my hand
            if (self.river1_nums[0] == self.river1_nums[1] == self.river1_nums[2] and self.river1_nums[0] in self.num_list) \
                or (self.river1_nums[1] == self.river1_nums[2] == self.river1_nums[3] and self.river1_nums[1] in self.num_list) \
                    or (self.river1_nums[2] == self.river1_nums[3] == self.river1_nums[4] and self.river1_nums[2] in self.num_list):
                what_house_did_i_hit_river1 = 'quads'

            if not what_house_did_i_hit_river1:
                # check for nut house / any house (top card paired)
                if self.board_pair_top_card_river1:
                    unpaired_cards_descending = [card[0] for card in self.river1 if card[0] != self.river1[0][0]]  # do not delete this, above unpaired card is not descending
                    if paired_cards_on_river1_list[0] in self.num_list:
                        if unpaired_cards_descending[0] in self.num_list:
                            what_house_did_i_hit_river1 = 'nut_house'
                        elif any(card in self.num_list for card in unpaired_cards_descending):
                            what_house_did_i_hit_river1 = 'some_house'
                else:
                    # (non-top card paired): any house / overhouse
                    my_hand = set(self.num_list)
                    if any([card in unpaired_cards_on_river1 for card in (paired_cards_in_my_hand & unpaired_cards_on_river1) if card > paired_cards_on_river1_list[0]]):
                        what_house_did_i_hit_river1 = 'over_house'
                    elif len(my_hand & paired_cards_on_river1) >= 1:
                        what_house_did_i_hit_river1 = 'some_house' if len(my_hand & paired_cards_on_river1) + len(my_hand & unpaired_cards_on_river1) >= 2 else None
                    elif self.river1_nums.count(self.river1_nums[1]) >= 2 and self.river2_nums.count(self.river1_nums[0]) >= 1:
                        # special case, e.g. 10 7 7 6 4, and I have 10, 7 in my hand and there is a 10 on other river
                        if self.num_list.count(self.river1_nums[0]) >= 1 and self.num_list.count(self.river1_nums[1]) >= 1:
                            what_house_did_i_hit_river1 = 'nut_house'
                # underhouse
                if not what_house_did_i_hit_river1:
                    for card in unpaired_cards_on_river1:
                        if self.num_list.count(card) >= 2:
                            # you know it is not overhouse here otherwise it would have fallen into above overhouse logic
                            what_house_did_i_hit_river1 = 'some_house'
            if not what_house_did_i_hit_river1:
                # check for trips either paired card in my hand with a card on river or paired card on river matches any card in my hand
                for card in paired_cards_on_river1_list:
                    if card in self.num_list:
                        what_house_did_i_hit_river1 = 'trips'

        # river 2
        # check for quads
        if paired_cards_on_river2:
            for card in self.count_of_each_nums_on_river2:
                if self.count_of_each_nums_on_river2[card] == 2:
                    if self.num_list.count(card) == 2:
                        what_house_did_i_hit_river2 = 'quads'
                elif self.count_of_each_nums_on_river2[card] == 3:
                    if card in self.num_list:
                        what_house_did_i_hit_river2 = 'quads'
            # Consider the quads case where three of a nums is on the flop and the 4th is in my hand
            if (self.river2_nums[0] == self.river2_nums[1] == self.river2_nums[2] and self.river2_nums[0] in self.num_list) \
                or (self.river2_nums[1] == self.river2_nums[2] == self.river2_nums[3] and self.river2_nums[1] in self.num_list) \
                    or (self.river2_nums[2] == self.river2_nums[3] == self.river2_nums[4] and self.river2_nums[2] in self.num_list):
                what_house_did_i_hit_river2 = 'quads'
            if not what_house_did_i_hit_river2:
                # check for nut house / any house (top card paired)
                if self.board_pair_top_card_river2:
                    unpaired_cards_descending = [card[0] for card in self.river2 if card[0] != self.river2[0][0]]  # do not delete this, above unpaired card is not descending
                    if paired_cards_on_river2_list[0] in self.num_list:
                        if unpaired_cards_descending[0] in self.num_list:
                            what_house_did_i_hit_river2 = 'nut_house'
                        elif any(card in self.num_list for card in unpaired_cards_descending):
                            what_house_did_i_hit_river2 = 'some_house'
                # any house (non-top card paired) / overhouse
                else:
                    my_hand = set(self.num_list)
                    if any([card in unpaired_cards_on_river2 for card in (paired_cards_in_my_hand & unpaired_cards_on_river2) if card > paired_cards_on_river2_list[0]]):
                        what_house_did_i_hit_river2 = 'over_house'
                    elif len(my_hand & paired_cards_on_river2) >= 1:
                        what_house_did_i_hit_river2 = 'some_house' if len(my_hand & paired_cards_on_river2) + len(my_hand & unpaired_cards_on_river2) >= 2 else None
                    elif self.river2_nums.count(self.river2_nums[1]) >= 2 and self.river1_nums.count(self.river2_nums[0]) >= 1:
                        # special case, e.g. 10 7 7 6 4, and I have 10, 7 in my hand and there is a 10 on other river
                        if self.num_list.count(self.river2_nums[0]) >= 1 and self.num_list.count(self.river2_nums[1]) >= 1:
                            what_house_did_i_hit_river2 = 'nut_house'
                # underhouse
                if not what_house_did_i_hit_river2:
                    for card in unpaired_cards_on_river2:
                        if self.num_list.count(card) >= 2:
                            # you know it is not overhouse here otherwise it would have fallen into above overhouse logic
                            what_house_did_i_hit_river2 = 'some_house'
            if not what_house_did_i_hit_river2:
                # check for trips either paired card in my hand with a card on river or paired card on river matches any card in my hand
                for card in paired_cards_on_river2_list:
                    if card in self.num_list:
                        what_house_did_i_hit_river2 = 'trips'

        return what_house_did_i_hit_river1, what_house_did_i_hit_river2

    def did_i_river_flush_on_river(self):
        """
        Check to see if I have nut flush or any flush on the river.
        """
        did_i_river_any_flush_river1 = None
        did_i_river_any_flush_river2 = None
        my_hand = list(zip(self.num_list, self.suit_list))
        if self.did_flush_completed_on_river1:
            if self.suit_list.count(self.nut_flush_suit_river1)>=2:
                if (self.nut_flush_nums_river1, self.nut_flush_suit_river1) in my_hand:
                    did_i_river_any_flush_river1 = 'nut'
                elif self.suit_list.count(self.nut_flush_suit_river1) >= 2:
                    did_i_river_any_flush_river1 = 'some'
        if self.did_flush_completed_on_river2:
            if self.suit_list.count(self.nut_flush_suit_river2)>=2:
                if (self.nut_flush_nums_river2, self.nut_flush_suit_river2) in my_hand:
                    did_i_river_any_flush_river2 = 'nut'
                elif self.suit_list.count(self.nut_flush_suit_river2) >= 2:
                    did_i_river_any_flush_river2 = 'some'
        # Nullification done in did_flush_completed_on_river1
        return did_i_river_any_flush_river1, did_i_river_any_flush_river2

    def did_i_river_straight_on_river(self):
        """
        Check to see if I hit any straights; as usual I'll list out all the straights available in list format
        to include combinations of pairs. e.g. [(10, 9), (8,7), ...]

        Way to check is to split river into combi of 3 cards, then there is a straight if distance between the three cards is
        at most 4; e.g. 10 8 6, 10 7 6
        """
        did_i_river_any_straight_on_river1 = None
        did_i_river_any_straight_on_river2 = None
        # if 14 is in my hand - add a 1 to self.num_list temporarily and remove at the end of function
        if self.num_list[0] == 14:
            self.num_list += [1]
        if self.two_card_combi_completing_straight_on_river1:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river1[0]):
                did_i_river_any_straight_on_river1 = 'nut_straight'
            elif any(all(card in self.num_list for card in combi) for combi in self.two_card_combi_completing_straight_on_river1):
                did_i_river_any_straight_on_river1 = 'some_straight'

        if self.two_card_combi_completing_straight_on_river2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river2[0]):
                did_i_river_any_straight_on_river2 = 'nut_straight'
            elif any(all(card in self.num_list for card in combi) for combi in self.two_card_combi_completing_straight_on_river2):
                did_i_river_any_straight_on_river2 = 'some_straight'

        if 1 in self.num_list:
            self.num_list.remove(1)

        # Nullification
        did_i_river_any_straight_on_river1 = False if self.did_flush_completed_on_river1 or self.did_board_pair_on_river1 else did_i_river_any_straight_on_river1
        did_i_river_any_straight_on_river2 = False if self.did_flush_completed_on_river2 or self.did_board_pair_on_river2 else did_i_river_any_straight_on_river2

        return did_i_river_any_straight_on_river1, did_i_river_any_straight_on_river2

    def did_i_river_set_on_river(self):
        """
        The first card I'll consider top set, second card, middle set and anything else bottom set.
        This applies to river_nums where I have removed any duplicate nums.
        """
        which_set_in_my_hand_river1 = None
        which_set_in_my_hand_river2 = None
        river1_nums = sorted(list(set(card[0] for card in self.river1)), reverse=True)  # set to remove duplicates
        river2_nums = sorted(list(set(card[0] for card in self.river2)), reverse=True)

        # river1
        if self.num_list.count(river1_nums[0]) >= 2:
            which_set_in_my_hand_river1 = 'top'
        elif self.num_list.count(river1_nums[1]) >= 2:
            which_set_in_my_hand_river1 = 'middle'
        elif len(river1_nums) > 2 and any([self.num_list.count(card) >= 2 for card in river1_nums[2:]]):
            which_set_in_my_hand_river1 = 'bottom'
        # river2
        if self.num_list.count(river2_nums[0]) >= 2:
            which_set_in_my_hand_river2 = 'top'
        elif self.num_list.count(river2_nums[1]) >= 2:
            which_set_in_my_hand_river2 = 'middle'
        elif len(river2_nums) > 2 and any([self.num_list.count(card) >= 2 for card in river2_nums[2:]]):
            which_set_in_my_hand_river2 = 'bottom'

        return which_set_in_my_hand_river1, which_set_in_my_hand_river2

    def did_i_river_straight_flush_on_river(self):
        """
        Returns True if I have straight flush on either rivers.
        """
        num_suit_list_combined = list(map(list, zip(self.num_list, self.suit_list)))
        for two_card_combi in self.two_card_straight_flush_on_river_combis:  # [[8, 'C'], [7, 'C']]
            if all(combi in num_suit_list_combined for combi in two_card_combi):
                return True, True

        return False, False


class AnalyseRiverDecision(AnalyseMyHandOnRiver):

    def __init__(self, guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2):
        AnalyseMyHandOnRiver.__init__(self, num_list, suit_list, river1, river2)
        self.num_list = num_list
        self.suit_list = suit_list

        self.pot_size = pot_size
        self.guy_to_right_bet_size = guy_to_right_bet_size

        self.did_i_river_quads_or_house_on_river1, self.did_i_river_quads_or_house_on_river2 = self.did_i_river_quads_or_house_on_river()
        self.did_i_river_flush_on_river1, self.did_i_river_flush_on_river2 = self.did_i_river_flush_on_river()
        self.did_i_river_straight_on_river1, self.did_i_river_straight_on_river2 = self.did_i_river_straight_on_river()
        self.did_i_river_set_on_river1, self.did_i_river_set_on_river2 = self.did_i_river_set_on_river()
        # Nullify set if we hit any sort of house
        self.did_i_river_set_on_river1 = None if self.did_i_river_quads_or_house_on_river1 else self.did_i_river_set_on_river1
        self.did_i_river_set_on_river2 = None if self.did_i_river_quads_or_house_on_river2 else self.did_i_river_set_on_river2

        self.did_i_river_straight_flush_river1, self.did_i_river_straight_flush_river2 = self.did_i_river_straight_flush_on_river()

    def analyse_my_hand_against_river(self, fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me):
        """
        Absolute coconuts is like nut flush, NOT nut straight. Anything where pot cannot be split. (unless nut straight on both boards and nothing copleted on both)
        - did_i_river_flush_on_river: 'nut' / 'some'
        - did_i_river_quads_or_house_on_river : 'trips' / 'some_house' / 'over_house' / 'under_house' / 'nut_house' / 'quads'
        - did_i_river_straight_on_river : 'nut_straight' / 'some_straight'
        - did_i_river_set_on_river : 'top' / 'middle' / 'bottom'

        When deciding what to do, an important consideration,e specially if I DO NOT have the coconuts, is whether
        I am heads up or multiple people in the pot.
        And if I am in position, this is crucial too.

        I WILL BREAK IT DOWN INTO HANDS WHERE I WILL 'BET' AND HANDS WHERE I WILL 'CALL' A BET.
        this will make things much clearer to read.
        """
        has_it_been_three_bet = True if self.guy_to_right_bet_size > self.pot_size else False
        exploit_on_river = possible_exploit_on_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information, AMHOF, AMHOT, AMHOR, self)

        what_I_hit_on_river_for_logger_only = {
            # river1
            'did_i_river_quads_or_house_on_river1': self.did_i_river_quads_or_house_on_river1 if self.did_i_river_quads_or_house_on_river1 else False,
            'did_i_river_flush_on_river1': self.did_i_river_flush_on_river1 if self.did_i_river_flush_on_river1 else False,
            'did_i_river_straight_on_river1': self.did_i_river_straight_on_river1 if self.did_i_river_straight_on_river1 else False,
            'did_i_river_set_on_river1': self.did_i_river_set_on_river1 if self.did_i_river_set_on_river1 else False,
            'did_i_river_straight_flush_river1': self.did_i_river_straight_flush_river1 if self.did_i_river_straight_flush_river1 else False,
            # river2
            'did_i_river_quads_or_house_on_river2': self.did_i_river_quads_or_house_on_river2 if self.did_i_river_quads_or_house_on_river2 else False,
            'did_i_river_flush_on_river2': self.did_i_river_flush_on_river2 if self.did_i_river_flush_on_river2 else False,
            'did_i_river_straight_on_river2': self.did_i_river_straight_on_river2 if self.did_i_river_straight_on_river2 else False,
            'did_i_river_set_on_river2': self.did_i_river_set_on_river2 if self.did_i_river_set_on_river2 else False,
            'did_i_river_straight_flush_river2': self.did_i_river_straight_flush_river2 if self.did_i_river_straight_flush_river2 else False,
        }

        if not any([hand for hand in what_I_hit_on_river_for_logger_only]):
            print('I hit nothing on river')
            logger.info('I hit nothing on river')
        else:
            for hand in what_I_hit_on_river_for_logger_only:
                if what_I_hit_on_river_for_logger_only[hand]:
                    print(f'I hit the following on the river: {hand} with value: {what_I_hit_on_river_for_logger_only[hand]}')
                    logger.info(f'I hit the following on the river: {hand} with value: {what_I_hit_on_river_for_logger_only[hand]}')

        # The second thing I return below is 'first_bettor'

        # Cases where I have absolute nuts (ie. not shared nuts) on one board - of course BET
        # rivered nut flush - coconuts
        if not self.did_board_pair_on_river1:
            if self.did_i_river_flush_on_river1 == 'nut':
                print(f'BETTING on river I hit nut flush')
                logger.info(f'BETTING on river I hit nut flush')
                return 'BET', False, exploit_on_river
        if not self.did_board_pair_on_river2:
            if self.did_i_river_flush_on_river2 == 'nut':
                print(f'BETTING on river I hit nut flush')
                logger.info(f'BETTING on river I hit nut flush')
                return 'BET', False, exploit_on_river

        # Rivered straight flush on one board
        if self.did_i_river_straight_flush_river1 or self.did_i_river_straight_flush_river2:
            print(f'BETTING on river I hit straight flush on one board')
            logger.info(f'BETTING on river I hit straight flush on one board')
            return 'BET', False, exploit_on_river

        # rivered quads or overhouse (not sure overhouse, leave for now) - coconuts
        if self.did_i_river_quads_or_house_on_river1 in ('quads', 'over_house'):
            print(f'BETTING on river I hit overhouse or quads')
            logger.info(f'BETTING on river I hit overhouse or quads')
            return 'BET', False, exploit_on_river
        if self.did_i_river_quads_or_house_on_river2 in ('quads', 'over_house'):
            print(f'BETTING on river I hit overhouse or quads')
            logger.info(f'BETTING on river I hit overhouse or quads')
            return 'BET', False, exploit_on_river

        # rivered top set, no flush, board pair or made straight on board - coconuts
        if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1 and not self.did_straight_complete_on_river1:
            if self.did_i_river_set_on_river1 == 'top':
                print(f'BETTING on river I hit top set nothing completed')
                logger.info(f'BETTING on river I hit top set nothing completed')
                return 'BET', False, exploit_on_river
        if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2 and not self.did_straight_complete_on_river2:
            if self.did_i_river_set_on_river2 == 'top':
                print(f'BETTING on river I hit top set nothing completed')
                logger.info(f'BETING on river I hit top set nothing completed')
                return 'BET', False, exploit_on_river

        # Nut straight on one or both boards
        nut_straight_no_flush_no_paired_board_river1 = None
        nut_straight_no_flush_no_paired_board_river2 = None
        if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1:
            if self.did_i_river_straight_on_river1 == 'nut_straight':
                nut_straight_no_flush_no_paired_board_river1 = True
        if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2:
            if self.did_i_river_straight_on_river2 == 'nut_straight':
                nut_straight_no_flush_no_paired_board_river2 = True
        # nut straight + nut straight - i.e. absolute nuts
        if nut_straight_no_flush_no_paired_board_river1 and nut_straight_no_flush_no_paired_board_river2:
            print(f'BETTING on river I hit nut straight both boards')
            logger.info(f'BETTING on river I hit nut straight both boards')
            return 'BET', False, exploit_on_river


        # Special case, where it was checked around on the turn or I was aggressor on the turn
        # And I have position on the river and it is checked to me again
        # And I have something decent -> BET
        # Consider adding the below, it is very helpful in many situations, leaving it out for now
        # if extra_information['i_bet_on_turn'] or extra_information['checked_on_turn']:
        #     if no_players_to_act_ahead_of_me == 0:

        # MULTI - WAY
        # any nut straight, and it has not been 3-bet, call it from any position
        if self.did_i_river_straight_on_river1 == 'nut_straight' or self.did_i_river_straight_on_river2 == 'nut_straight':
            if not has_it_been_three_bet:
                print(f'CALLING, I hit nut straight on one board and it was not three bet before me')
                logger.info(f'CALLING, I hit nut straight on one board and it was not three bet before me')
                return 'CALL', True, exploit_on_river

        # flush flush (call if at most 'bet' before me and no one else to act ahead of me)
        if self.did_i_river_flush_on_river1 == 'some' and self.did_i_river_flush_on_river2 == 'some':
            # TO DO: Add here some logic: either the flushes completed on the river.
            # OR it I was bettor on the turn or it was checked around on the turn

            if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                print(f'BETTING, I am last to act and it was checked to me and I have flushes on both boards')
                logger.info(f'BETTING, I am last to act and it was checked to me and I have flushes on both boards')
                return 'BET', True, exploit_on_river

            if not has_it_been_three_bet:
                print(f'CALLING, I hit flushes on both boards and no one three-bet')
                logger.info(f'CALLING, I hit flushes on both boards and no one three-bet')
                return 'CALL', True, exploit_on_river

        # any set with no made flush, straight, pair board; and it has not been 3-bet, call it from any position
        if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1 and not self.did_straight_complete_on_river1:
            if self.did_i_river_set_on_river1:
                if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    print(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    logger.info(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    return 'BET', True, exploit_on_river
                elif not no_players_to_act_ahead_of_me == 0 and guy_to_right_bet_size and not has_it_been_three_bet:
                    print(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    logger.info(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    return 'CALL', True, exploit_on_river
        if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2 and not self.did_straight_complete_on_river2:
            if self.did_i_river_set_on_river2:
                if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    print(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    logger.info(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    return 'BET', True, exploit_on_river
                elif not no_players_to_act_ahead_of_me == 0 and guy_to_right_bet_size and not has_it_been_three_bet:
                    print(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    logger.info(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    return 'CALL', True, exploit_on_river

        # check/fold - I don't have a strong enough hand
        if not self.guy_to_right_bet_size:
            return 'CALL', False, exploit_on_river
        else:
            return 'FOLD', False, exploit_on_river
