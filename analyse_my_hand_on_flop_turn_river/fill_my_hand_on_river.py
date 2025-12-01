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

logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


class FillMyHandOnRiver:
    def __init__(self, num_list, suit_list, river1, river2, AMHOT, AMHOF):
        # As a learning point, the order that you initialize attribute matters; you cannot reference an attribute inside another if you have not initialized it.
        self.num_list = num_list
        self.suit_list = suit_list

        self.AMHOT = AMHOT
        self.AMHOF = AMHOF

        self.river1 = river1
        self.river2 = river2
        self.river1_nums = [card[0] for card in self.river1]
        self.river2_nums = [card[0] for card in self.river2]
        self.river1_suit = [card[1] for card in self.river1]
        self.river2_suit = [card[1] for card in self.river2]

        # Check what is available to hit on the river - copied the below straight from the turn
        # Did board pair
        self.did_board_pair_on_river_generator = self.did_board_pair_on_river()
        self.did_board_pair_on_river1 = self.did_board_pair_on_river_generator[0]
        self.board_pair_top_card_river1 = self.did_board_pair_on_river_generator[1]
        # self.count_of_each_nums_on_river1 = self.did_board_pair_on_river_generator[2]  # remove once I'm convinced it isn't reference anywhere anymore
        self.did_board_pair_on_river2 = self.did_board_pair_on_river_generator[2]
        self.board_pair_top_card_river2 = self.did_board_pair_on_river_generator[3]
        # self.count_of_each_nums_on_river2 = self.did_board_pair_on_river_generator[5]
        # Did flush complete
        self.flush_complete_on_river = self.flush_completed_on_river()
        self.did_flush_completed_on_river1 = self.flush_complete_on_river[0]
        self.nut_flush_nums_river1 = self.flush_complete_on_river[1]
        self.nut_flush_suit_river1 = self.flush_complete_on_river[2]
        self.did_flush_completed_on_river2 = self.flush_complete_on_river[3]
        self.nut_flush_nums_river2 = self.flush_complete_on_river[4]
        self.nut_flush_suit_river2 = self.flush_complete_on_river[5]

        # Second nut flush helper
        self.second_nut_flush_nums_river1 = self.flush_complete_on_river[6]
        self.second_nut_flush_nums_river2 = self.flush_complete_on_river[7]

        # Rivered second nut flush
        self.rivered_second_nut_flush_river = self.rivered_second_nut_flush_on_river()
        self.rivered_second_nut_flush_river1 = self.rivered_second_nut_flush_river[0]
        self.rivered_second_nut_flush_river2 = self.rivered_second_nut_flush_river[1]

        # ten high flush at least
        self.rivered_flush_above_ten = self.rivered_flush_above_ten_river()
        self.rivered_flush_above_ten_turn1 = self.rivered_flush_above_ten[0]
        self.rivered_flush_above_ten_turn2 = self.rivered_flush_above_ten[1]

        # Did straight complete
        self.any_straight_completed_on_river_generator = self.any_straight_completed_on_river()
        self.did_straight_complete_on_river1 = self.any_straight_completed_on_river_generator[0]
        self.two_card_combi_completing_straight_on_river1 = self.any_straight_completed_on_river_generator[1]
        self.did_straight_complete_on_river2 = self.any_straight_completed_on_river_generator[2]
        self.two_card_combi_completing_straight_on_river2 = self.any_straight_completed_on_river_generator[3]
        # Did straight flush complete
        self.two_card_straight_flush_on_river_combis = self.two_card_straight_flush_combis_on_river_generator()

        # Inspo nbr16_scenario2; this is 3 of the SAME nums accounted for
        self.three_nut_straight_nums_accounted_for_river_gen = self.three_nut_straight_nums_accounted_for_river()
        self.three_nut_straight_nums_accounted_for_river1 = self.three_nut_straight_nums_accounted_for_river_gen[0]
        self.three_nut_straight_nums_accounted_for_river2 = self.three_nut_straight_nums_accounted_for_river_gen[1]

        # Inspo snips2_scenario2; same as above but 2 of SAME NUMS accounted for
        self.two_nut_straight_nums_accounted_for_river_gen = self.two_nut_straight_nums_accounted_for_river()
        self.two_nut_straight_nums_accounted_for_river1 = self.two_nut_straight_nums_accounted_for_river_gen[0]
        self.two_nut_straight_nums_accounted_for_river2 = self.two_nut_straight_nums_accounted_for_river_gen[1]

        # nothing completed helper
        self.nothing_completed_on_river_generator = self.nothing_completed_on_river()
        self.nothing_completed_river1 = self.nothing_completed_on_river_generator[0]
        self.nothing_completed_river2 = self.nothing_completed_on_river_generator[1]

        # did I hit two pairs - I check in the function to make sure board is not paired
        self.two_pair_on_river_generator = self.two_pair_on_river()
        self.top_two_pair_on_river1 = self.two_pair_on_river_generator[0]
        self.top_two_pair_on_river2 = self.two_pair_on_river_generator[1]
        self.two_pair_with_top_pair_river1 = self.two_pair_on_river_generator[2]
        self.two_pair_with_top_pair_river2 = self.two_pair_on_river_generator[3]

        # Rivered any houses
        self.did_i_river_quads_or_house_on_river1, self.did_i_river_quads_or_house_on_river2 = self.did_i_river_quads_or_house_on_river()

        self.did_i_river_flush_on_river1, self.did_i_river_flush_on_river2 = self.did_i_river_flush_on_river()

        self.no_flush_completed_with_board_pair_on_river_gen = self.no_flush_completed_with_board_pair_on_river()
        self.no_flush_completed_with_board_pair_on_river1 = self.no_flush_completed_with_board_pair_on_river_gen[0]
        self.no_flush_completed_with_board_pair_on_river2 = self.no_flush_completed_with_board_pair_on_river_gen[1]

        self.did_i_river_straight_on_river1, self.did_i_river_straight_on_river2 = self.did_i_river_straight_on_river()
        self.rivered_second_nut_straight_gen = self.rivered_second_nut_straight()
        self.rivered_second_nut_straight_river1 = self.rivered_second_nut_straight_gen[0]
        self.rivered_second_nut_straight_river2 = self.rivered_second_nut_straight_gen[1]

        self.did_i_river_set_on_river1, self.did_i_river_set_on_river2 = self.did_i_river_set_on_river()
        # Nullify set if we hit any sort of house
        self.did_i_river_set_on_river1 = False if self.did_i_river_quads_or_house_on_river1 else self.did_i_river_set_on_river1
        self.did_i_river_set_on_river2 = False if self.did_i_river_quads_or_house_on_river2 else self.did_i_river_set_on_river2

        # bot_run7_recent_scenario1
        # Second nut house tcp
        self.rivered_second_nut_house_tcp_gen = self.rivered_second_nut_house_tcp()
        self.rivered_second_nut_house_tcp_river1 = self.rivered_second_nut_house_tcp_gen[0]
        self.rivered_second_nut_house_tcp_river2 = self.rivered_second_nut_house_tcp_gen[1]

        # bot_run75_scenario1
        self.rivered_second_nut_house_with_one_overhouse_avail = self.rivered_second_nut_house_with_one_overhouse_avail_river()
        self.rivered_second_nut_house_with_overhouse_avail_river1 = self.rivered_second_nut_house_with_one_overhouse_avail[0]
        self.rivered_second_nut_house_with_overhouse_avail_river2 = self.rivered_second_nut_house_with_one_overhouse_avail[1]

        self.did_i_river_straight_flush_river1, self.did_i_river_straight_flush_river2 = self.did_i_river_straight_flush_on_river()

        # rivered set with nothing complete
        self.river_set_nothing_complete_generator = self.set_nothing_complete_river1()
        self.did_i_river_top_set_nothing_complete_river1 = self.river_set_nothing_complete_generator[0]
        self.did_i_river_top_set_nothing_complete_river2 = self.river_set_nothing_complete_generator[1]
        self.did_i_river_set_nothing_complete_river1 = self.river_set_nothing_complete_generator[2]
        self.did_i_river_set_nothing_complete_river2 = self.river_set_nothing_complete_generator[3]

        # rivered top two pair nothing complete
        self.river_set_nothing_complete_generator = self.river_two_pair_nothing_complete()
        self.rivered_top_two_pair_nothing_complete_river1 = self.river_set_nothing_complete_generator[0]
        self.rivered_top_two_pair_nothing_complete_river2 =self.river_set_nothing_complete_generator[1]
        self.rivered_two_pair_with_top_pair_nothing_complete_river1 = self.river_set_nothing_complete_generator[2]
        self.rivered_two_pair_with_top_pair_nothing_complete_river2 = self.river_set_nothing_complete_generator[3]

        # rivered nut house non-shared
        self.rivered_nut_house_non_shared_generator = self.rivered_nut_house_non_shared()
        self.rivered_nut_house_non_shared_river1 = self.rivered_nut_house_non_shared_generator[0]
        self.rivered_nut_house_non_shared_river2 = self.rivered_nut_house_non_shared_generator[1]

        # nothing changed between turn and river; i.e. if flush completed on turn then flush still complete on river
        # TODO: caveat for checking straight completed; a higher straight could have completed!
        #   could solve this by checking straight completing cards; and if the nut straight pair is the same
        self.nothing_changed_btw_turn_and_river_generator = self.nothing_changed_btw_turn_and_river()
        self.nothing_changed_btw_turn_and_river1 = self.nothing_changed_btw_turn_and_river_generator[0]
        self.nothing_changed_btw_turn_and_river2 = self.nothing_changed_btw_turn_and_river_generator[1]

        # Can be 'baby', 'ten_or_above', 'nut', None
        self.rivered_what_flush_on_board_paired_river_gen = self.rivered_what_flush_on_board_paired_river()
        self.rivered_what_flush_on_board_paired_river1 = self.rivered_what_flush_on_board_paired_river_gen[0]
        self.rivered_what_flush_on_board_paired_river2 = self.rivered_what_flush_on_board_paired_river_gen[1]

        # inspo: new_bot_run20_scenario1 where K J 10 on turn and Q hit on the river
        self.straight_got_easier_to_make_on_river_gen = self.straight_got_easier_to_make_on_river()
        self.straight_got_easier_to_make_on_river1 = self.straight_got_easier_to_make_on_river_gen[0]
        self.straight_got_easier_to_make_on_river2 = self.straight_got_easier_to_make_on_river_gen[1]

        # new_bot_run5_scenario1 inspiration
        # TODO: have a think; I am not nullifying if flush completed with board pair; but I do nullify if I have the flush**
        #   I believe this is okay to do and won't lead to anything unexpected
        # TODO: same for straight completed;
        #   THE ONLY ISSUE I COULD THINK OF IS IF E.G. IN MY ANALYSIS LOGIC I CHECK IF STRAIGHT COMPLETED, AND E.G. I HAVE A SET BUT THEN FLUSH AND BOARD IS PAIRED
        #   then this is pretty off.

        # TODO: N.B. BUT BEFORE I WROTE THE ABOVE, IT WAS LIKE THIS ALREADY, I.E. I WASN'T NULLIFYING STRAIGHT COMPLETED WITH BOARD PAIR OR FLUSH COMPLETE
        #   AND I WASN'T NULLIFYING FLUSH COMPLETE WITH BOARD PAIR

        # straight completed on board paired river
        self.straight_completed_on_board_paired_river_gen = self.straight_completed_on_board_paired_river()
        self.straight_completed_on_board_paired_river1 = self.straight_completed_on_board_paired_river_gen[0]
        self.straight_completed_on_board_paired_river2 = self.straight_completed_on_board_paired_river_gen[1]

        # flush completed on board paired river
        self.flush_completed_on_board_paired_river_gen = self.flush_completed_on_board_paired_river()
        self.flush_completed_on_board_paired_river1 = self.flush_completed_on_board_paired_river_gen[0]
        self.flush_completed_on_board_paired_river2 = self.flush_completed_on_board_paired_river_gen[1]

        # rivered straight on board paired river
        self.rivered_nut_straight_on_board_paired_river_gen = self.rivered_nut_straight_on_board_paired_river()
        self.rivered_nut_straight_on_board_paired_river1 = self.rivered_nut_straight_on_board_paired_river_gen[0]
        self.rivered_nut_straight_on_board_paired_river2 = self.rivered_nut_straight_on_board_paired_river_gen[1]


    def my_hand_ratings_on_both_rivers(self):
        """
        N.B. The way I structured it, I don't have access to the TURN stuff here, only in the river analysis.
        So in here just mark what I have and in the analysis part I can factor that in.

        For example non-nut straight hit on river, but no straight was available on turn.
        I can do the former here, and in the river analysis I can check the latter.

        EXTRA INFO:
        Absolute coconuts is like nut flush, NOT nut straight. Anything where pot cannot be split. (unless nut straight on both boards and nothing copleted on both)
        - did_i_river_flush_on_river: 'nut' / 'some'
        - did_i_river_quads_or_house_on_river : 'trips' / 'some_house' / 'overhouse' / 'under_house' / 'nut_house' / 'quads'
        - did_i_river_straight_on_river : 'nut_straight' / 'some_straight'
        - did_i_river_set_on_river : 'top' / 'middle' / 'bottom'
        """
        hand_ratings_river1 = dict()
        hand_ratings_river2 = dict()

        hand_ratings_river1['non_shared_nuts'] = dict()
        hand_ratings_river1['shared_nuts'] = dict()
        hand_ratings_river1['sth_strong_nothing_completed_on_river'] = dict()
        hand_ratings_river1['sth_strong_completed_on_river'] = dict()

        hand_ratings_river2['non_shared_nuts'] = dict()
        hand_ratings_river2['shared_nuts'] = dict()
        hand_ratings_river2['sth_strong_nothing_completed_on_river'] = dict()
        hand_ratings_river2['sth_strong_completed_on_river'] = dict()

        hand_ratings_river1['non_shared_nuts']['nut_flush'] = True if self.did_i_river_flush_on_river1 == 'nut' else False
        hand_ratings_river1['non_shared_nuts']['quads'] = True if self.did_i_river_quads_or_house_on_river1 == 'quads' else False
        hand_ratings_river1['non_shared_nuts']['straight_flush'] = True if self.did_i_river_straight_flush_river1 else False
        hand_ratings_river1['non_shared_nuts']['non_shared_house'] = True if self.rivered_nut_house_non_shared_river1 else False
        hand_ratings_river1['non_shared_nuts']['top_set_nothing_completed'] = True if self.did_i_river_top_set_nothing_complete_river1 else False
        hand_ratings_river1['non_shared_nuts']['absolute_overhouse'] = True if self.did_i_river_quads_or_house_on_river1 == 'absolute_overhouse' else False
        
        hand_ratings_river2['non_shared_nuts']['nut_flush'] = True if self.did_i_river_flush_on_river2 == 'nut' else False
        hand_ratings_river2['non_shared_nuts']['quads'] = True if self.did_i_river_quads_or_house_on_river2 == 'quads' else False
        hand_ratings_river2['non_shared_nuts']['straight_flush'] = True if self.did_i_river_straight_flush_river2 else False
        hand_ratings_river2['non_shared_nuts']['non_shared_house'] = True if self.rivered_nut_house_non_shared_river2 else False
        hand_ratings_river2['non_shared_nuts']['top_set_nothing_completed'] = True if self.did_i_river_top_set_nothing_complete_river2 else False
        hand_ratings_river2['non_shared_nuts']['absolute_overhouse'] = True if self.did_i_river_quads_or_house_on_river2 == 'absolute_overhouse' else False

        hand_ratings_river1['shared_nuts']['nut_straight'] = True if self.did_i_river_straight_on_river1 == 'nut_straight' else False
        hand_ratings_river1['shared_nuts']['nut_house'] = True if self.did_i_river_quads_or_house_on_river1 == 'nut_house' else False
        hand_ratings_river2['shared_nuts']['nut_house'] = True if self.did_i_river_quads_or_house_on_river2 == 'nut_house' else False
        hand_ratings_river2['shared_nuts']['nut_straight'] = True if self.did_i_river_straight_on_river2 == 'nut_straight' else False

        # sth_strong_nothing_completed_on_river or sth_strong_completed_on_river
        hand_ratings_river1['sth_strong_nothing_completed_on_river']['any_set_nothing_complete'] = True if self.did_i_river_set_nothing_complete_river1 else False
        hand_ratings_river1['sth_strong_nothing_completed_on_river']['rivered_top_two_pair_nothing_complete_river1'] = self.rivered_top_two_pair_nothing_complete_river1
        hand_ratings_river1['sth_strong_completed_on_river']['trips_tcp'] = True if self.did_i_river_quads_or_house_on_river1 == 'trips_tcp' else False
        hand_ratings_river1['sth_strong_completed_on_river']['trips_bcp'] = True if self.did_i_river_quads_or_house_on_river1 == 'trips_bcp' else False
        hand_ratings_river1['sth_strong_completed_on_river']['nut_house_with_overhouse_avail'] = True if self.did_i_river_quads_or_house_on_river1 == 'nut_house_with_overhouse_avail' else False
        hand_ratings_river1['sth_strong_completed_on_river']['some_house'] = True if self.did_i_river_quads_or_house_on_river1 == 'some_house' else False
        hand_ratings_river1['sth_strong_completed_on_river']['some_flush_made_on_river'] = True if self.did_i_river_flush_on_river1 else False
        hand_ratings_river1['sth_strong_completed_on_river']['non_nut_straight_made_on_river_no_straights_avail_on_turn'] = True if self.did_i_river_straight_on_river1 == 'some_straight' else False

        # sth_strong_nothing_completed_on_river or sth_strong_completed_on_river
        hand_ratings_river2['sth_strong_nothing_completed_on_river']['any_set_nothing_complete'] = True if self.did_i_river_set_nothing_complete_river2 else False
        hand_ratings_river2['sth_strong_nothing_completed_on_river']['rivered_top_two_pair_nothing_complete_river2'] = self.rivered_top_two_pair_nothing_complete_river2
        hand_ratings_river2['sth_strong_completed_on_river']['trips_tcp_no_flush_complete'] = True if self.did_i_river_quads_or_house_on_river2 == 'trips_tcp' and not self.did_flush_completed_on_river2 else False
        hand_ratings_river2['sth_strong_completed_on_river']['trips_bcp_no_flush_complete'] = True if self.did_i_river_quads_or_house_on_river2 == 'trips_bcp' and not self.did_flush_completed_on_river2 else False
        hand_ratings_river2['sth_strong_completed_on_river']['nut_house_with_overhouse_avail'] = True if self.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail' else False

        hand_ratings_river2['sth_strong_completed_on_river']['some_house'] = True if self.did_i_river_quads_or_house_on_river2 == 'some_house' else False
        hand_ratings_river2['sth_strong_completed_on_river']['some_flush_made_on_river'] = True if self.did_i_river_flush_on_river2 else False
        hand_ratings_river2['sth_strong_completed_on_river']['non_nut_straight_made_on_river_no_straights_avail_on_turn'] = True if self.did_i_river_straight_on_river2 == 'some_straight' else False

        # summary of what I hit on turn
        hand_ratings_river1_summary = dict()
        hand_ratings_river2_summary = dict()

        hand_ratings_river1_summary['non_shared_nuts'] = True if any([card for card in hand_ratings_river1['non_shared_nuts'].values()]) else False
        hand_ratings_river1_summary['shared_nuts'] = True if any([card for card in hand_ratings_river1['shared_nuts'].values()]) else False
        hand_ratings_river1_summary['sth_strong_nothing_completed_on_river'] = True if any([card for card in hand_ratings_river1['sth_strong_nothing_completed_on_river'].values()]) else False
        hand_ratings_river1_summary['sth_strong_completed_on_river'] = True if any([card for card in hand_ratings_river1['sth_strong_completed_on_river'].values()]) else False

        hand_ratings_river2_summary['non_shared_nuts'] = True if any([card for card in hand_ratings_river2['non_shared_nuts'].values()]) else False
        hand_ratings_river2_summary['shared_nuts'] = True if any([card for card in hand_ratings_river2['shared_nuts'].values()]) else False
        hand_ratings_river2_summary['sth_strong_nothing_completed_on_river'] = True if any([card for card in hand_ratings_river2['sth_strong_nothing_completed_on_river'].values()]) else False
        hand_ratings_river2_summary['sth_strong_completed_on_river'] = True if any([card for card in hand_ratings_river2['sth_strong_completed_on_river'].values()]) else False

        return hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary

    def did_board_pair_on_river(self):
        """
        This function returns:
        1) If the board paired
        2) If the board paired the highest card.
        3) Count of each river nums using Counter from collections library
        """
        board_paired_highest_card_river1 = True if self.river1_nums.count(self.river1_nums[0]) >= 2 else False
        board_paired_highest_card_river2 = True if self.river2_nums.count(self.river2_nums[0]) >= 2 else False
        board_paired_river1 = True if len(set(self.river1_nums)) < 5 else False
        board_paired_river2 = True if len(set(self.river2_nums)) < 5 else False

        return (board_paired_river1, board_paired_highest_card_river1,
                board_paired_river2, board_paired_highest_card_river2)

    def flush_completed_on_river(self):
        """
        This function will return:
        1) if there is a flush completed on river
        2) What the nut flush nums card is
        3) What the nut flush suit card is

        Before, I did not check if the nut flush nums is on the other board, but now I do check in the logic below.
        """

        is_flush_completed_river1 = True if any(self.river1_suit.count(suit) >= 3 for suit in self.river1_suit) else False
        is_flush_completed_river2 = True if any(self.river2_suit.count(suit) >= 3 for suit in self.river2_suit) else False
        
        nut_flush_nums_river1 = None
        nut_flush_nums_river2 = None
        nut_flush_suit_river1 = None
        nut_flush_suit_river2 = None
        second_nut_flush_nums_river1 = None
        second_nut_flush_nums_river2 = None

        if is_flush_completed_river1:
            for suit in self.river1_suit:
                if self.river1_suit.count(suit) >= 3:
                    nut_flush_suit_river1 = suit
                    break  # only one flush possible on the river
            # Look for the nut flush nums - don't forget to check on other river too, as it could be there
            potential_nut_flush_nums_river1 = 14
            while potential_nut_flush_nums_river1 >= 2:
                if [potential_nut_flush_nums_river1, nut_flush_suit_river1] not in self.river1 and \
                   [potential_nut_flush_nums_river1, nut_flush_suit_river1] not in self.river2:
                    nut_flush_nums_river1 = potential_nut_flush_nums_river1
                    break
                else:
                    potential_nut_flush_nums_river1 -= 1

            # Look for second nut flush nums
            potential_second_nut_flush_nums_river1 = potential_nut_flush_nums_river1 - 1
            while potential_second_nut_flush_nums_river1 >= 2:
                if [potential_second_nut_flush_nums_river1, nut_flush_suit_river1] not in self.river1 and \
                   [potential_second_nut_flush_nums_river1, nut_flush_suit_river1] not in self.river2:
                    second_nut_flush_nums_river1 = potential_second_nut_flush_nums_river1
                    break
                else:
                    potential_second_nut_flush_nums_river1 -= 1

        if is_flush_completed_river2:
            for suit in self.river2_suit:
                if self.river2_suit.count(suit) >= 3:
                    nut_flush_suit_river2 = suit
                    break  # only one flush possible on the river
            # Look for the nut flush nums - don't forget to check on other river too, as it could be there
            potential_nut_flush_nums_river2 = 14
            while potential_nut_flush_nums_river2 >= 2:
                if [potential_nut_flush_nums_river2, nut_flush_suit_river2] not in self.river1 and \
                        [potential_nut_flush_nums_river2, nut_flush_suit_river2] not in self.river2:
                    nut_flush_nums_river2 = potential_nut_flush_nums_river2
                    break
                else:
                    potential_nut_flush_nums_river2 -= 1

            # Look for second nut flush nums
            potential_second_nut_flush_nums_river2 = potential_nut_flush_nums_river2 - 1
            while potential_second_nut_flush_nums_river2 >= 2:
                if [potential_second_nut_flush_nums_river2, nut_flush_suit_river1] not in self.river1 and \
                        [potential_second_nut_flush_nums_river2, nut_flush_suit_river1] not in self.river2:
                    second_nut_flush_nums_river2 = potential_second_nut_flush_nums_river2
                    break
                else:
                    potential_second_nut_flush_nums_river2 -= 1

        # Nullify if board paired
        # if self.did_board_pair_on_river1:
        #     is_flush_completed_river1, nut_flush_nums_river1, nut_flush_suit_river1 = False, None, None
        # if self.did_board_pair_on_river2:
        #     is_flush_completed_river2, nut_flush_nums_river2, nut_flush_suit_river2 = False, None, None
        return (is_flush_completed_river1, nut_flush_nums_river1, nut_flush_suit_river1,
                is_flush_completed_river2, nut_flush_nums_river2, nut_flush_suit_river2,
                second_nut_flush_nums_river1, second_nut_flush_nums_river2)

    def rivered_second_nut_flush_on_river(self):
        my_hand = list(zip(self.num_list, self.suit_list))
        rivered_second_nut_flush_on_river1 = True if (self.second_nut_flush_nums_river1,self.nut_flush_suit_river1) in my_hand else False
        rivered_second_nut_flush_on_river2 = True if (self.second_nut_flush_nums_river2,self.nut_flush_suit_river2) in my_hand else False

        # Check I have the actual flush, i.e. have two of the flush suits
        rivered_second_nut_flush_on_river1 = rivered_second_nut_flush_on_river1 if self.suit_list.count(self.nut_flush_suit_river1) >= 2 else False
        rivered_second_nut_flush_on_river2 = rivered_second_nut_flush_on_river2 if self.suit_list.count(self.nut_flush_suit_river2) >= 2 else False

        return rivered_second_nut_flush_on_river1, rivered_second_nut_flush_on_river2

    def rivered_flush_above_ten_river(self):
        rivered_flush_above_ten_turn1 = False
        rivered_flush_above_ten_turn2 = False
        num_of_my_flush_river1 = 0
        num_of_my_flush_river2 = 0
        if self.did_flush_completed_on_river1 and self.nut_flush_suit_river1 in self.suit_list:
            num_of_my_flush_river1 = self.num_list[self.suit_list.index(self.nut_flush_suit_river1)]
        if self.did_flush_completed_on_river2 and self.nut_flush_suit_river2 in self.suit_list:
            num_of_my_flush_river2 = self.num_list[self.suit_list.index(self.nut_flush_suit_river2)]
        if num_of_my_flush_river1 >= 10:
            rivered_flush_above_ten_turn1 = True
        if num_of_my_flush_river2 >= 10:
            rivered_flush_above_ten_turn2 = True

        return rivered_flush_above_ten_turn1, rivered_flush_above_ten_turn2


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

        # remove duplicates because I use two_card_straight_completing_combis for board pair too
        river1_nums_no_dups = sorted(set(self.river1_nums), reverse=True)
        river2_nums_no_dups = sorted(set(self.river2_nums), reverse=True)

        if self.river1_nums[0] == 14:
            river1_nums_no_dups += [1]
        if self.river2_nums[0] == 14:
            river2_nums_no_dups += [1]

        # river 1
        # N.B. we don't care about edge case going over 14, because later on I will just never have it, so no issue here if I don't code
        # something separate for it.
        if len(river1_nums_no_dups) >= 3:
            for i in range(len(river1_nums_no_dups)-2):
                curr_three = [river1_nums_no_dups[i], river1_nums_no_dups[i+1], river1_nums_no_dups[i+2]]
                total_gap = (river1_nums_no_dups[i] - river1_nums_no_dups[i+1]) + (river1_nums_no_dups[i+1] - river1_nums_no_dups[i+2])
                if total_gap == 4:  # 9 6 5
                    if river1_nums_no_dups[i] - river1_nums_no_dups[i+1] == 2 and river1_nums_no_dups[i+1] - river1_nums_no_dups[i+2] == 1:  # 9 7 6
                        two_card_completing_straights_river_1.append(sorted([num for num in range(river1_nums_no_dups[i+2], river1_nums_no_dups[i]) if num not in curr_three], reverse=True))
                    elif river1_nums_no_dups[i] - river1_nums_no_dups[i+1] == 1 and river1_nums_no_dups[i+1] - river1_nums_no_dups[i+2] == 3:  # 9 8 5
                        two_card_completing_straights_river_1.append([river1_nums_no_dups[i]-1, river1_nums_no_dups[i]-2])
                    elif river1_nums_no_dups[i] - river1_nums_no_dups[i+1] == 2 and river1_nums_no_dups[i+1] - river1_nums_no_dups[i+2] == 2:  # 9 7 5
                        two_card_completing_straights_river_1.append([river1_nums_no_dups[i] - 1, river1_nums_no_dups[i] - 3])
                if total_gap == 3:  # 9 7 6
                    if river1_nums_no_dups[i] - river1_nums_no_dups[i+1] == 2:  # 9 7 6
                        two_card_completing_straights_river_1.append([river1_nums_no_dups[i]+1, river1_nums_no_dups[i]-1])
                        two_card_completing_straights_river_1.append([river1_nums_no_dups[i]-1, river1_nums_no_dups[i+2]-1])
                    elif river1_nums_no_dups[i] - river1_nums_no_dups[i+1] == 1:  # 9 8 6
                        two_card_completing_straights_river_1.append([river1_nums_no_dups[i]+1, river1_nums_no_dups[i+1]-1])
                        two_card_completing_straights_river_1.append([river1_nums_no_dups[i+1]-1, river1_nums_no_dups[i+2]-1])
                if total_gap == 2:  # 9 8 7
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[i]+2, river1_nums_no_dups[i]+1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[i]+1, river1_nums_no_dups[i+2]-1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[i+2]-1, river1_nums_no_dups[i+2]-2])

        # river 2
        if len(river2_nums_no_dups) >= 3:
            for i in range(len(river2_nums_no_dups)-2):
                curr_three = [river2_nums_no_dups[i], river2_nums_no_dups[i+1], river2_nums_no_dups[i+2]]
                total_gap = (river2_nums_no_dups[i] - river2_nums_no_dups[i+1]) + (river2_nums_no_dups[i+1] - river2_nums_no_dups[i+2])
                if total_gap == 4:  # 9 6 5
                    if river2_nums_no_dups[i] - river2_nums_no_dups[i+1] == 2 and river2_nums_no_dups[i+1] - river2_nums_no_dups[i+2] == 1:  # 9 7 6
                        two_card_completing_straights_river_2.append(sorted([num for num in range(river2_nums_no_dups[i+2], river2_nums_no_dups[i]) if num not in curr_three], reverse=True))
                    elif river2_nums_no_dups[i] - river2_nums_no_dups[i+1] == 1 and river2_nums_no_dups[i+1] - river2_nums_no_dups[i+2] == 3:  # 9 8 5
                        two_card_completing_straights_river_2.append([river2_nums_no_dups[i]-1, river2_nums_no_dups[i]-2])
                    elif river2_nums_no_dups[i] - river2_nums_no_dups[i+1] == 2 and river2_nums_no_dups[i+1] - river2_nums_no_dups[i+2] == 2:  # 9 7 5
                        two_card_completing_straights_river_2.append([river2_nums_no_dups[i] - 1, river2_nums_no_dups[i] - 3])
                if total_gap == 3:  # 9 7 6
                    if river2_nums_no_dups[i] - river2_nums_no_dups[i+1] == 2:  # 9 7 6
                        two_card_completing_straights_river_2.append([river2_nums_no_dups[i]+1, river2_nums_no_dups[i]-1])
                        two_card_completing_straights_river_2.append([river2_nums_no_dups[i]-1, river2_nums_no_dups[i+2]-1])
                    elif river2_nums_no_dups[i] - river2_nums_no_dups[i+1] == 1:  # 9 8 6
                        two_card_completing_straights_river_2.append([river2_nums_no_dups[i]+1, river2_nums_no_dups[i+1]-1])
                        two_card_completing_straights_river_2.append([river2_nums_no_dups[i+1]-1, river2_nums_no_dups[i+2]-1])
                if total_gap == 2:  # 9 8 7
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[i]+2, river2_nums_no_dups[i]+1])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[i]+1, river2_nums_no_dups[i+2]-1])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[i+2]-1, river2_nums_no_dups[i+2]-2])

        # edge case, if there are 4 straight making cards on the river with one gap, e.g. 8 6 5 4,
        # then any of these cards with 7 makes 'some' straight!
        # But the above code doesn't capture all of them, so capture them here.
        # consider first 4 river1_num cards
        gap_river1 = None
        if len(river1_nums_no_dups) >= 3:
            if len(set(river1_nums_no_dups[:4])) == 4:
                if river1_nums_no_dups[0] - river1_nums_no_dups[3] == 4:
                    # The above two condition guarantees there is ONLY one gap between the four cards!
                    for num in range(3):
                        if river1_nums_no_dups[num] - river1_nums_no_dups[num+1] == 2:
                            gap_river1 = river1_nums_no_dups[num] - 1
                            break
                    # add the combis
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[0], gap_river1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[1], gap_river1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[2], gap_river1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[3], gap_river1])
            # consider second 4 river1_num cards
            gap_river1 = None
            if len(set(river1_nums_no_dups[1:5])) == 4:
                if river1_nums_no_dups[1] - river1_nums_no_dups[4] == 4:
                    # The above two condition guarantees there is ONLY one gap between the four cards!
                    for num in range(3):
                        if river1_nums_no_dups[num+1] - river1_nums_no_dups[num+2] == 2:
                            gap_river1 = river1_nums_no_dups[num+1] - 1
                            break
                    # add the combis
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[1], gap_river1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[2], gap_river1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[3], gap_river1])
                    two_card_completing_straights_river_1.append([river1_nums_no_dups[4], gap_river1])

        # river 2 same as above
        gap_river2 = None
        if len(river2_nums_no_dups) >= 3:
            if len(set(river2_nums_no_dups[:4])) == 4:
                if river2_nums_no_dups[0] - river2_nums_no_dups[3] == 4:
                    # The above two condition guarantees there is ONLY one gap between the four cards!
                    for num in range(3):
                        if river2_nums_no_dups[num] - river2_nums_no_dups[num+1] == 2:
                            gap_river2 = river2_nums_no_dups[num] - 1
                            break
                    # add the combis
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[0], gap_river2])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[1], gap_river2])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[2], gap_river2])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[3], gap_river2])
            # consider second 4 river2_num cards
            gap_river2 = None
            if len(set(river2_nums_no_dups[1:5])) == 4:
                if river2_nums_no_dups[1] - river2_nums_no_dups[4] == 4:
                    # The above two condition guarantees there is ONLY one gap between the four cards!
                    for num in range(3):
                        if river2_nums_no_dups[num+1] - river2_nums_no_dups[num+2] == 2:
                            gap_river2 = river2_nums_no_dups[num+1] - 1
                            break
                    # add the combis
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[1], gap_river2])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[2], gap_river2])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[3], gap_river2])
                    two_card_completing_straights_river_2.append([river2_nums_no_dups[4], gap_river2])

        # N.B. No need to nullify two_card_straight_completing combis, see did_i_river_straight_on_river(), I nullify any straights that I have

        # Sort the two_card_combis
        two_card_completing_straights_river_1 = sorted(two_card_completing_straights_river_1, reverse=True)
        two_card_completing_straights_river_2 = sorted(two_card_completing_straights_river_2, reverse=True)

        # Any not real combis in two_card_completing_straights_river_1, remove,
        # because I reference two_card_completing_straights_river_1[0] in other functions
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

        straight_completed_on_river1 = True if two_card_completing_straights_river_1 else False
        straight_completed_on_river2 = True if two_card_completing_straights_river_2 else False

        return (straight_completed_on_river1, final_two_card_completing_straights_river_1,
                straight_completed_on_river2, final_two_card_completing_straights_river_2)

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

    def three_nut_straight_nums_accounted_for_river(self):
        """Three of the same nums that make up the nut straight accounted for in my hand and on river."""
        three_nut_straight_nums_accounted_for_river1 = False
        three_nut_straight_nums_accounted_for_river2 = False
        if self.two_card_combi_completing_straight_on_river1:
            three_nut_straight_nums_accounted_for_river1 = True if \
                (self.num_list.count(self.two_card_combi_completing_straight_on_river1[0][0]) +
                 self.river2_nums.count(self.two_card_combi_completing_straight_on_river1[0][0]) >= 3) or \
                (self.num_list.count(self.two_card_combi_completing_straight_on_river1[0][1]) +
                 self.river2_nums.count(self.two_card_combi_completing_straight_on_river1[0][1]) >= 3) else False
        if self.two_card_combi_completing_straight_on_river2:
            three_nut_straight_nums_accounted_for_river2 = True if \
                (self.num_list.count(self.two_card_combi_completing_straight_on_river2[0][0]) +
                 self.river1_nums.count(self.two_card_combi_completing_straight_on_river2[0][0]) >= 3) or \
                (self.num_list.count(self.two_card_combi_completing_straight_on_river2[0][1]) +
                 self.river1_nums.count(self.two_card_combi_completing_straight_on_river2[0][1]) >= 3) else False
        return three_nut_straight_nums_accounted_for_river1, three_nut_straight_nums_accounted_for_river2

    def two_nut_straight_nums_accounted_for_river(self):
        two_nut_straight_nums_accounted_for_river1 = False
        two_nut_straight_nums_accounted_for_river2 = False
        if self.two_card_combi_completing_straight_on_river1:
            if self.num_list.count(self.two_card_combi_completing_straight_on_river1[0][0]) + \
                                    self.river2_nums.count(self.two_card_combi_completing_straight_on_river1[0][0]) >= 2:
                two_nut_straight_nums_accounted_for_river1 = True
            if self.num_list.count(self.two_card_combi_completing_straight_on_river1[0][1]) + \
                    self.river2_nums.count(self.two_card_combi_completing_straight_on_river1[0][1]) >= 2:
                two_nut_straight_nums_accounted_for_river1 = True

        if self.two_card_combi_completing_straight_on_river2:
            if self.num_list.count(self.two_card_combi_completing_straight_on_river2[0][0]) + \
                                    self.river1_nums.count(self.two_card_combi_completing_straight_on_river2[0][0]):
                two_nut_straight_nums_accounted_for_river2 = True
            if self.num_list.count(self.two_card_combi_completing_straight_on_river2[0][1]) + \
                                    self.river1_nums.count(self.two_card_combi_completing_straight_on_river2[0][1]) >= 2:
                two_nut_straight_nums_accounted_for_river2 = True

        return two_nut_straight_nums_accounted_for_river1, two_nut_straight_nums_accounted_for_river2

    def nothing_completed_on_river(self):
        nothing_completed_on_river1 = True if (not self.did_flush_completed_on_river1 and not self.did_straight_complete_on_river1 and not self.did_board_pair_on_river1) else False
        nothing_completed_on_river2 = True if (not self.did_flush_completed_on_river2 and not self.did_straight_complete_on_river2 and not self.did_board_pair_on_river2) else False
        return nothing_completed_on_river1, nothing_completed_on_river2

    def two_pair_on_river(self):
        top_two_pair_river1 = True if not self.did_board_pair_on_river1 and (self.river1_nums[0] in self.num_list and self.river1_nums[1] in self.num_list) else False
        top_two_pair_river2 = True if not self.did_board_pair_on_river2 and (self.river2_nums[0] in self.num_list and self.river2_nums[1] in self.num_list) else False
        two_pair_with_top_pair_river1 = False
        two_pair_with_top_pair_river2 = False

        # check if I have top pair with another pair
        if not self.did_board_pair_on_river1:
            if self.river1_nums[0] in self.num_list:
                if any(card in self.num_list for card in self.river1_nums[1:]):
                    two_pair_with_top_pair_river1 = True
        if not self.did_board_pair_on_river2:
            if self.river2_nums[0] in self.num_list:
                if any(card in self.num_list for card in self.river2_nums[1:]):
                    two_pair_with_top_pair_river2 = True

        return top_two_pair_river1, top_two_pair_river2, two_pair_with_top_pair_river1, two_pair_with_top_pair_river2

    def check_top_or_bottom_card_paired_on_river(self, paired_card_in_my_hand, river_nums):
        """
        Check if the paired card on the river is the top card or bottom card.

        One caveat to consider, say e.g.
        Q Q x x x
        Q 10 10 3 3
        And I have 10 on other board, then it is trips tcp.
        """
        river_nums_set_sorted = sorted(set(river_nums), reverse=True)
        if paired_card_in_my_hand == river_nums_set_sorted[0]:
            return 'top'
        elif paired_card_in_my_hand == river_nums_set_sorted[1]:
            num_count_on_both_rivers = self.river1_nums.count(river_nums_set_sorted[0]) + self.river2_nums.count(river_nums_set_sorted[0])
            if num_count_on_both_rivers >= 3 and river_nums.count(river_nums_set_sorted[0]) == 1:
                return 'top'
        return 'bottom'


    def did_i_river_quads_or_house_on_river(self):
        """
        Check to see if I have
        - quads
        - nut house; 10 10 4 and I have 10 4
        - any house; 10 10 4 2 and I have 10 2
        - overhouse; 10 4 4 and I have 10 10
        - underhouse; 10 10 4 and I have 4 4
        - trips; 10 10 3 and I have 10 but no 3 (reminder - need to add trips to flop and turn consideration)

        Should add overhouse absolute nuts, where i have overhouse and one of the paired cards in my hand or it is on
        the other board!
        """
        what_house_did_i_hit_river1 = None
        what_house_did_i_hit_river2 = None
        # Below I rely on these being descending order, i.e. the order of num_list, river1_nums and river2_nums not to be changed
        paired_cards_on_river1 = [num for num in self.river1_nums if self.river1_nums.count(num) >= 2]
        paired_cards_on_river2 = [num for num in self.river2_nums if self.river2_nums.count(num) >= 2]
        unpaired_cards_on_river1 = [num for num in self.river1_nums if self.river1_nums.count(num) == 1]
        unpaired_cards_on_river2 = [num for num in self.river2_nums if self.river2_nums.count(num) == 1]
        
        if paired_cards_on_river1:
            # river 1:
            # check for quads
            for card in self.river1_nums:
                if self.num_list.count(card) == 2 and self.river1_nums.count(card) == 2:
                    what_house_did_i_hit_river1 = 'quads'
                elif self.river1_nums.count(card) == 3 and card in self.num_list:
                    what_house_did_i_hit_river1 = 'quads'

            # If I did not hit quads
            if not what_house_did_i_hit_river1:
                # check for nut house / any house (top card paired)
                if self.board_pair_top_card_river1:
                    if paired_cards_on_river1[0] in self.num_list:
                        if unpaired_cards_on_river1[0] in self.num_list:
                            what_house_did_i_hit_river1 = 'nut_house'
                        elif any(card in self.num_list for card in unpaired_cards_on_river1):
                            what_house_did_i_hit_river1 = 'some_house'
                else:
                    # (non-top card board paired): any house / overhouse / absolute_overhouse
                    if self.did_board_pair_on_river1 and not self.board_pair_top_card_river1:
                        for num in unpaired_cards_on_river1:
                            if self.num_list.count(num) >= 2:
                                if num > paired_cards_on_river1[0]:
                                    if any(card in self.num_list for card in paired_cards_on_river1) and num == paired_cards_on_river1[0]:
                                        # e.g. 10 7 7 on river, and I have 10 10 and 7 in my hand
                                        # Only absolute overhouse if I have the TOP set!
                                        what_house_did_i_hit_river1 = 'absolute_overhouse'
                                    else:
                                        what_house_did_i_hit_river1 = 'overhouse'
                                    break
                            if not what_house_did_i_hit_river1:
                                if num in self.num_list and any(numb in self.num_list for numb in paired_cards_on_river2):
                                    what_house_did_i_hit_river1 = 'some_house'
                        if not what_house_did_i_hit_river1 or what_house_did_i_hit_river1 == 'some_house':
                            if paired_cards_on_river1[0] in self.num_list and unpaired_cards_on_river1[0] in self.num_list:
                                what_house_did_i_hit_river1 = 'nut_house_with_overhouse_avail'
                            # special case, e.g. 10 7 7 6 4, and I have 10, 7 in my hand and there is a 10 on other river
                            # Note this only is true if second num is paired and first is not
                            elif self.river1_nums.count(self.river1_nums[1]) >= 2:
                                if self.river1_nums[0] in self.river2_nums and self.river1_nums[0] in self.num_list and self.river1_nums[1] in self.num_list:
                                    what_house_did_i_hit_river1 = 'nut_house'
                
                # underhouse
                if not what_house_did_i_hit_river1:
                    for card in unpaired_cards_on_river1:
                        if self.num_list.count(card) >= 2:
                            # you know it is not overhouse here otherwise it would have fallen into above overhouse logic
                            what_house_did_i_hit_river1 = 'under_house'
            if not what_house_did_i_hit_river1:
                # check for trips either paired card in my hand with a card on river
                # or paired card on river matches any card in my hand
                for card in paired_cards_on_river1:
                    if card in self.num_list:
                        top_or_bottom_paired = self.check_top_or_bottom_card_paired_on_river(card, self.river1_nums)
                        if top_or_bottom_paired == 'bottom':
                            what_house_did_i_hit_river1 = 'trips_bcp'
                        else:
                            what_house_did_i_hit_river1 = 'trips_tcp'
        
        # river 2
        # check for quads
        if paired_cards_on_river2:
            # check for quads
            for card in self.river2_nums:
                if self.num_list.count(card) == 2 and self.river2_nums.count(card) == 2:
                    what_house_did_i_hit_river2 = 'quads'
                elif self.river2_nums.count(card) == 3 and card in self.num_list:
                    what_house_did_i_hit_river2 = 'quads'
            # If I did not hit quads
            if not what_house_did_i_hit_river2:
                # check for nut house / any house (top card paired)
                if self.board_pair_top_card_river2:
                    if paired_cards_on_river2[0] in self.num_list:
                        if unpaired_cards_on_river2[0] in self.num_list:
                            what_house_did_i_hit_river2 = 'nut_house'
                        elif any(card in self.num_list for card in unpaired_cards_on_river2):
                            what_house_did_i_hit_river2 = 'some_house'
                else:
                    # (non-top card board paired): any house / overhouse
                    if self.did_board_pair_on_river2 and not self.board_pair_top_card_river2:
                        for num in unpaired_cards_on_river2:
                            if self.num_list.count(num) >= 2:
                                if num > paired_cards_on_river2[0]:
                                    if any(card in self.num_list for card in paired_cards_on_river2) and num == paired_cards_on_river2[0]:
                                        # e.g. 10 7 7 on river, and I have 10 10 and 7 in my hand
                                        # Only absolute overhouse if I have the TOP set!
                                        what_house_did_i_hit_river2 = 'absolute_overhouse'
                                    else:
                                        what_house_did_i_hit_river2 = 'overhouse'
                                    break
                            if not what_house_did_i_hit_river2:
                                if num in self.num_list and any(numb in self.num_list for numb in paired_cards_on_river2):
                                    what_house_did_i_hit_river2 = 'some_house'
                        if not what_house_did_i_hit_river2 or what_house_did_i_hit_river2 == 'some_house':
                            if paired_cards_on_river2[0] in self.num_list and unpaired_cards_on_river2[0] in self.num_list:
                                what_house_did_i_hit_river2 = 'nut_house_with_overhouse_avail'
                        # special case, e.g. 10 7 7 6 4, and I have 10, 7 in my hand and there is a 10 on other river
                        # Note this only is true if second num is paired and first is not
                        elif self.river2_nums.count(self.river2_nums[1]) >= 2:
                            if self.river2_nums[0] in self.river1_nums and self.river2_nums[0] in self.num_list and \
                                    self.river2_nums[1] in self.num_list:
                                what_house_did_i_hit_river2 = 'nut_house'
                # underhouse
                if not what_house_did_i_hit_river2:
                    for card in unpaired_cards_on_river2:
                        if self.num_list.count(card) >= 2:
                            # you know it is not overhouse here otherwise it would have fallen into above overhouse logic
                            what_house_did_i_hit_river2 = 'under_house'
            if not what_house_did_i_hit_river2:
                # check for trips either paired card in my hand with a card on river
                # or paired card on river matches any card in my hand
                for card in paired_cards_on_river2:
                    if card in self.num_list:
                        top_or_bottom_paired = self.check_top_or_bottom_card_paired_on_river(card, self.river2_nums)
                        if top_or_bottom_paired == 'bottom':
                            what_house_did_i_hit_river2 = 'trips_bcp'
                        else:
                            what_house_did_i_hit_river2 = 'trips_tcp'
        
        return what_house_did_i_hit_river1, what_house_did_i_hit_river2

    def rivered_second_nut_house_tcp(self):
        rivered_second_nut_house_tcp_river1 = False
        rivered_second_nut_house_tcp_river2 = False
        river1_nums_set_descending_order = sorted(list(set(self.river1_nums)), reverse=True)
        river2_nums_set_descending_order = sorted(list(set(self.river2_nums)), reverse=True)
        if self.did_board_pair_on_river1 and self.river1_nums[0] == self.river1_nums[0] and self.river1_nums[0] in self.num_list:
            if self.river1_nums.count(river1_nums_set_descending_order[0]) >= 2 and river1_nums_set_descending_order[2] in self.num_list:
                rivered_second_nut_house_tcp_river1 = True
        if self.did_board_pair_on_river2 and self.river2_nums[0] == self.river2_nums[0] and self.river2_nums[0] in self.num_list:
            if self.river2_nums.count(river2_nums_set_descending_order[0]) >= 2 and river2_nums_set_descending_order[2] in self.num_list:
                rivered_second_nut_house_tcp_river2 = True
        return rivered_second_nut_house_tcp_river1, rivered_second_nut_house_tcp_river2

    def rivered_second_nut_house_with_one_overhouse_avail_river(self):
        """
        N.B. if board paired and I have second nut house with overhouse avail is meant the first num cannot be paired.
        so it has to be the second or third num, third or fourt, or fourth and fifth.
        """
        rivered_second_nut_house_with_overhouse_avail_river1 = False
        rivered_second_nut_house_with_overhouse_avail_river2 = False
        
        if self.did_board_pair_on_river1:
            if self.river1_nums[1] == self.river1_nums[2]:
                if self.river1_nums[1] in self.num_list and self.river1_nums[3] in self.num_list:
                    rivered_second_nut_house_with_overhouse_avail_river1 = True
            elif self.river1_nums[2] == self.river1_nums[3]:
                if self.river1_nums[2] in self.num_list and self.river1_nums[1] in self.num_list:
                    rivered_second_nut_house_with_overhouse_avail_river1 = True
            elif self.river1_nums[3] == self.river1_nums[4]:
                if self.river1_nums[3] in self.num_list and self.river1_nums[1] in self.num_list:
                    rivered_second_nut_house_with_overhouse_avail_river1 = True
        if self.did_board_pair_on_river2:
            if self.river2_nums[1] == self.river2_nums[2]:
                if self.river2_nums[1] in self.num_list and self.river2_nums[3] in self.num_list:
                    rivered_second_nut_house_with_overhouse_avail_river2 = True
            elif self.river2_nums[2] == self.river2_nums[3]:
                if self.river2_nums[2] in self.num_list and self.river2_nums[1] in self.num_list:
                    rivered_second_nut_house_with_overhouse_avail_river2 = True
            elif self.river2_nums[3] == self.river2_nums[4]:
                if self.river2_nums[3] in self.num_list and self.river2_nums[1] in self.num_list:
                    rivered_second_nut_house_with_overhouse_avail_river2 = True

        return rivered_second_nut_house_with_overhouse_avail_river1, rivered_second_nut_house_with_overhouse_avail_river2
        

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
        # Nullification
        did_i_river_any_flush_river1 = False if self.did_board_pair_on_river1 else did_i_river_any_flush_river1
        did_i_river_any_flush_river2 = False if self.did_board_pair_on_river2 else did_i_river_any_flush_river2
        return did_i_river_any_flush_river1, did_i_river_any_flush_river2

    def no_flush_completed_with_board_pair_on_river(self):
        no_flush_completed_with_board_pair_on_river1 = False
        no_flush_completed_with_board_pair_on_river2 = False
        if self.did_board_pair_on_river1:
            suit_count_river1 = Counter(self.river1_suit)
            if not any(suit_count > 2 for suit_count in suit_count_river1.values()):
                no_flush_completed_with_board_pair_on_river1 = True
        if self.did_board_pair_on_river2:
            suit_count_river2 = Counter(self.river2_suit)
            if not any(suit_count > 2 for suit_count in suit_count_river2.values()):
                no_flush_completed_with_board_pair_on_river2 = True
        return no_flush_completed_with_board_pair_on_river1, no_flush_completed_with_board_pair_on_river2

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
        if 14 in self.num_list:
            self.num_list.remove(1)
        # Nullification
        did_i_river_any_straight_on_river1 = False if self.did_flush_completed_on_river1 or self.did_board_pair_on_river1 else did_i_river_any_straight_on_river1
        did_i_river_any_straight_on_river2 = False if self.did_flush_completed_on_river2 or self.did_board_pair_on_river2 else did_i_river_any_straight_on_river2

        return did_i_river_any_straight_on_river1, did_i_river_any_straight_on_river2

    def rivered_second_nut_straight(self):
        rivered_second_nut_straight_river1 = False
        rivered_second_nut_straight_river2 = False
        if len(self.two_card_combi_completing_straight_on_river1) >= 2:
            rivered_second_nut_straight_river1 = True if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river1[1]) else False
        if len(self.two_card_combi_completing_straight_on_river2) >= 2:
            rivered_second_nut_straight_river2 = True if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river2[1]) else False
        return rivered_second_nut_straight_river1, rivered_second_nut_straight_river2

    def did_i_river_set_on_river(self):
        """
        The first card I'll consider top set, second card, middle set and anything else bottom set.
        """
        which_set_in_my_hand_river1 = None
        which_set_in_my_hand_river2 = None
        river1_nums = sorted(list(self.river1_nums), reverse=True)  # remove duplicates
        river2_nums = sorted(list(self.river2_nums), reverse=True)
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

    def set_nothing_complete_river1(self):
        """ Initially I wanted to set it so that if I have top set, then I do NOT have some set.
        But thinking about it when I reference it in other functions I am more likely to check some set,
        so leave it as True as well if we have top set."""
        top_set_nothing_complete_river1 = True if self.did_i_river_set_on_river1 == 'top' and self.nothing_completed_river1 else False
        top_set_nothing_complete_river2 = True if self.did_i_river_set_on_river2 == 'top' and self.nothing_completed_river2 else False
        some_set_nothing_complete_river1 = True if self.did_i_river_set_on_river1 and self.nothing_completed_river1 else False
        some_set_nothing_complete_river2 = True if self.did_i_river_set_on_river2 and self.nothing_completed_river2 else False

        return (top_set_nothing_complete_river1, top_set_nothing_complete_river2,
                some_set_nothing_complete_river1, some_set_nothing_complete_river2)

    def river_two_pair_nothing_complete(self):
        rivered_top_two_pair_noth_complete_river1 = True if self.top_two_pair_on_river1 and self.nothing_completed_river1 else False
        rivered_top_two_pair_noth_complete_river2 = True if self.top_two_pair_on_river2 and self.nothing_completed_river2 else False
        rivered_two_pair_with_top_pair_noth_complete_river1 = True if self.two_pair_with_top_pair_river1 and self.nothing_completed_river1 else False
        rivered_two_pair_with_top_pair_noth_complete_river2 = True if self.two_pair_with_top_pair_river2 and self.nothing_completed_river2 else False
        return (rivered_top_two_pair_noth_complete_river1, rivered_top_two_pair_noth_complete_river2,
                rivered_two_pair_with_top_pair_noth_complete_river1, rivered_two_pair_with_top_pair_noth_complete_river2)

    def rivered_nut_house_non_shared(self):
        """Returns True if top card is paired and I have a house with that top card, and the last of the paired card
        is on the other river! i.e. it is the absolute nuts and no one else has it."""
        nut_house_non_shared_river1 = False
        nut_house_non_shared_river2 = False

        # check top card paired, one of those cards is on other river_nums and other is in my hand and that I have house
        if self.board_pair_top_card_river1 and self.river1_nums[0] in self.river2_nums and self.river1_nums[0] in self.num_list:
            if any(card in self.num_list for card in self.river1_nums[2:]):
                nut_house_non_shared_river1 = True
        if self.board_pair_top_card_river2 and self.river2_nums[0] in self.river1_nums and self.river2_nums[0] in self.num_list:
            if any(card in self.num_list for card in self.river2_nums[2:]):
                nut_house_non_shared_river2 = True
        return nut_house_non_shared_river1, nut_house_non_shared_river2

    def nothing_changed_btw_turn_and_river(self):
        nothing_changed_btw_turn_and_river1 = False
        nothing_changed_btw_turn_and_river2 = False
        if (self.AMHOT.did_flush_completed_on_turn1 and self.did_flush_completed_on_river1) or \
                (self.AMHOT.did_board_pair_on_turn1 and self.did_board_pair_on_river1) or self.nothing_completed_river1:
            nothing_changed_btw_turn_and_river1 = True
        if self.two_card_combi_completing_straight_on_river1 and self.AMHOT.two_card_combi_completing_straight_on_turn1:
            if self.two_card_combi_completing_straight_on_river1[0] == self.AMHOT.two_card_combi_completing_straight_on_turn1[0]:
                nothing_changed_btw_turn_and_river1 = True
        if (self.AMHOT.did_flush_completed_on_turn2 and self.did_flush_completed_on_river2) or \
                (self.AMHOT.did_board_pair_on_turn2 and self.did_board_pair_on_river2) or self.nothing_completed_river2:
            nothing_changed_btw_turn_and_river2 = True
        if self.two_card_combi_completing_straight_on_river2 and self.AMHOT.two_card_combi_completing_straight_on_turn2:
            if self.two_card_combi_completing_straight_on_river2[0] == self.AMHOT.two_card_combi_completing_straight_on_turn2[0]:
                nothing_changed_btw_turn_and_river2 = True
        return nothing_changed_btw_turn_and_river1, nothing_changed_btw_turn_and_river2

    def rivered_what_flush_on_board_paired_river(self):
        rivered_what_flush_on_board_paired_river1, rivered_what_flush_on_board_paired_river2 = False, False
        num_of_flush_suit_river1, num_of_flush_suit_river2 = None, None
        if self.did_flush_completed_on_river1:
            suit_counter = Counter(self.river1_suit)
            flush_suit = next((suit for suit, count in suit_counter.items() if count >= 3), None)
            suit_counter = Counter(self.suit_list)
            for suit, count in suit_counter.items():
                if count > 2 and suit == flush_suit:
                    first_index_river1 = self.suit_list.index(suit)
                    num_of_flush_suit_river1 = self.num_list[first_index_river1]
        if self.did_flush_completed_on_river2:
            suit_counter = Counter(self.river2_suit)
            flush_suit = next((suit for suit, count in suit_counter.items() if count >= 3), None)
            suit_counter = Counter(self.suit_list)
            for suit, count in suit_counter.items():
                if count > 2 and suit == flush_suit:
                    first_index_river2 = self.suit_list.index(suit)
                    num_of_flush_suit_river2 = self.num_list[first_index_river2]

        if self.did_board_pair_on_river1 and num_of_flush_suit_river1:
            if num_of_flush_suit_river1 < 10:
                rivered_what_flush_on_board_paired_river1 = 'baby'
            elif num_of_flush_suit_river1 >= 10:
                rivered_what_flush_on_board_paired_river1 = 'ten_or_above'
            elif num_of_flush_suit_river1 == 14:
                rivered_what_flush_on_board_paired_river1 = 'nut'
        if self.did_board_pair_on_river2 and num_of_flush_suit_river2:
            if num_of_flush_suit_river2 < 10:
                rivered_what_flush_on_board_paired_river2 = 'baby'
            elif num_of_flush_suit_river2 >= 10:
                rivered_what_flush_on_board_paired_river2 = 'ten_or_above'
            elif num_of_flush_suit_river2 == 14:
                rivered_what_flush_on_board_paired_river2 = 'nut'
        return rivered_what_flush_on_board_paired_river1, rivered_what_flush_on_board_paired_river2

    def straight_got_easier_to_make_on_river(self):
        """inspo: new_bot_run20_scenario1 where K J 10 on turn and Q hit on the river"""
        straight_got_easier_to_make_on_river1 = False
        straight_got_easier_to_make_on_river2 = False
        # river 1
        if self.AMHOT.two_card_combi_completing_straight_on_turn1:
            if any(num in self.river1_nums for num in self.AMHOT.two_card_combi_completing_straight_on_turn1[0]):
                straight_got_easier_to_make_on_river1 = True
        # river 2
        if self.AMHOT.two_card_combi_completing_straight_on_turn2:
            if any(num in self.river2_nums for num in self.AMHOT.two_card_combi_completing_straight_on_turn2[0]):
                straight_got_easier_to_make_on_river2 = True
        return straight_got_easier_to_make_on_river1, straight_got_easier_to_make_on_river2

    def straight_completed_on_board_paired_river(self):
        straight_completed_on_board_paired_river1 = True if self.did_board_pair_on_river1 and self.two_card_combi_completing_straight_on_river1 else False
        straight_completed_on_board_paired_river2 = True if self.did_board_pair_on_river2 and self.two_card_combi_completing_straight_on_river2 else False
        return straight_completed_on_board_paired_river1, straight_completed_on_board_paired_river2

    def flush_completed_on_board_paired_river(self):
        flush_completed_on_board_paired_river1 = True if self.did_board_pair_on_river1 and self.did_flush_completed_on_river1 else False
        flush_completed_on_board_paired_river2 = True if self.did_board_pair_on_river2 and self.did_flush_completed_on_river2 else False
        return flush_completed_on_board_paired_river1, flush_completed_on_board_paired_river2

    def rivered_nut_straight_on_board_paired_river(self):
        rivered_nut_straight_on_board_paired_river1 = False
        rivered_nut_straight_on_board_paired_river2 = False
        if self.did_board_pair_on_river1 and self.two_card_combi_completing_straight_on_river1:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river1[0]):
                rivered_nut_straight_on_board_paired_river1 = True
        if self.did_board_pair_on_river2 and self.two_card_combi_completing_straight_on_river2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river2[0]):
                rivered_nut_straight_on_board_paired_river2 = True

        return rivered_nut_straight_on_board_paired_river1, rivered_nut_straight_on_board_paired_river2
