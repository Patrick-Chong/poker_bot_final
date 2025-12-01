from collections import Counter
import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


class FillMyHandOnTurn:

    def __init__(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):

        self.num_list = num_list
        self.suit_list = suit_list
        self.extra_information = extra_information
        self.AMHOF = AMHOF

        self.turn1 = turn1
        self.turn2 = turn2
        self.turn1_nums = [card[0] for card in turn1]
        self.turn2_nums = [card[0] for card in turn2]
        self.turn1_suit = [card[1] for card in turn1]
        self.turn2_suit = [card[1] for card in turn2]

        # Check what is available to hit on the turn
        # Did board pair
        self.did_board_pair_on_turn_generator = self.did_board_pair_on_turn()
        self.did_board_pair_on_turn1 = self.did_board_pair_on_turn_generator[0]
        self.board_pair_top_card_turn1 = self.did_board_pair_on_turn_generator[1]
        self.did_board_pair_on_turn2 = self.did_board_pair_on_turn_generator[2]
        self.board_pair_top_card_turn2 = self.did_board_pair_on_turn_generator[3]

        self.board_paired_card_on_other_turn = self.paired_card_on_other_turn()
        self.board_paired_turn1_card_on_turn2 = self.board_paired_card_on_other_turn[0]
        self.board_paired_turn2_card_on_turn1 = self.board_paired_card_on_other_turn[1]

        # Did flush complete
        self.flush_complete_on_turn = self.flush_completed_on_turn()
        self.did_flush_completed_on_turn1 = self.flush_complete_on_turn[0]
        self.nut_flush_nums_turn1 = self.flush_complete_on_turn[1]
        self.nut_flush_suit_turn1 = self.flush_complete_on_turn[2]
        self.did_flush_completed_on_turn2 = self.flush_complete_on_turn[3]
        self.nut_flush_nums_turn2 = self.flush_complete_on_turn[4]
        self.nut_flush_suit_turn2 = self.flush_complete_on_turn[5]
        self.second_nut_flush_nums_turn1 = self.flush_complete_on_turn[6]
        self.second_nut_flush_nums_turn2 = self.flush_complete_on_turn[7]

        # Did straight complete
        self.any_straight_completed_on_turn_generator = self.any_straight_completed_on_turn()
        self.did_straight_complete_on_turn1 = self.any_straight_completed_on_turn_generator[0]
        self.two_card_combi_completing_straight_on_turn1 = self.any_straight_completed_on_turn_generator[1]
        self.did_straight_complete_on_turn2 = self.any_straight_completed_on_turn_generator[2]
        self.two_card_combi_completing_straight_on_turn2 = self.any_straight_completed_on_turn_generator[3]
        # Straight completed on board paired turn
        self.two_card_combi_completing_straight_board_paired_turn1 = self.any_straight_completed_on_turn_generator[4]
        self.two_card_combi_completing_straight_board_paired_turn2 = self.any_straight_completed_on_turn_generator[5]

        self.A2345_straight_completed_on_turn_gen = self.A2345_straight_completed_on_turn()
        self.A2345_straight_completed_on_turn1 = self.A2345_straight_completed_on_turn_gen[0]
        self.A2345_straight_completed_on_turn2 = self.A2345_straight_completed_on_turn_gen[1]

        self.two_cards_completing_AKQJ10_straight_turn_generator = self.two_cards_completing_AKQJ10_straight_turn()
        self.two_cards_completing_AKQJ10_straight_turn1 = self.two_cards_completing_AKQJ10_straight_turn_generator[0]
        self.two_cards_completing_AKQJ10_straight_turn2 = self.two_cards_completing_AKQJ10_straight_turn_generator[1]

        # Non-obvious straight completed
        self.not_obvious_straight_completed_on_turn_gen = self.not_obvious_straight_completed_on_turn(AMHOF)
        self.not_obvious_straight_completed_on_turn1 = self.not_obvious_straight_completed_on_turn_gen[0]
        self.not_obvious_straight_completed_on_turn2 = self.not_obvious_straight_completed_on_turn_gen[1]

        # Is completed straight open or closed
        self.open_or_closed_straight_turn_gen = self.open_or_closed_straight_turn()
        self.open_or_closed_straight_turn1 = self.open_or_closed_straight_turn_gen[0]
        self.open_or_closed_straight_turn2 = self.open_or_closed_straight_turn_gen[1]

        # Any flush draws on turn
        self.flush_draw_on_turn_generator = self.any_flush_draw_on_turn()
        self.is_flush_draw_on_turn1 = self.flush_draw_on_turn_generator[0]
        # list_of_nut_flush_draw_num.. looks like [[The nut flush draw num, The nut flush draw suit], [..] ]
        # Since there could be more than one flush draw on turn.
        self.list_of_nut_flush_draw_num_suit_on_turn1 = self.flush_draw_on_turn_generator[1]
        self.is_flush_draw_on_turn2 = self.flush_draw_on_turn_generator[2]
        self.list_of_nut_flush_draw_num_suit_on_turn2 = self.flush_draw_on_turn_generator[3]

        self.is_double_flush_draw_on_turn1 = True if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 2 else False
        self.is_double_flush_draw_on_turn2 = True if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 2 else False

        # Any wrap draws on turn
        self.wrap_draw_on_turn_generator = self.any_wrap_draw_on_turn()
        self.is_wrap_draw_on_turn1 = self.wrap_draw_on_turn_generator[0]
        self.list_of_all_three_card_wrap_combi_turn1 = self.wrap_draw_on_turn_generator[1]
        self.is_wrap_draw_on_turn2 = self.wrap_draw_on_turn_generator[2]
        self.list_of_all_three_card_wrap_combi_turn2 = self.wrap_draw_on_turn_generator[3]
        # Is straight flush possible on turn, or rather all two card straight flush combis
        # e.g. [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]]
        self.two_card_straight_flush_on_turn_combis = self.two_card_straight_flush_combis_on_turn_generator()

        # Two card straight draw combis
        self.two_card_straight_draw_combis_on_turn_gen = self.two_card_straight_draw_combis_on_turn()
        self.two_card_straight_draw_combis_on_turn1 = self.two_card_straight_draw_combis_on_turn_gen[0]
        self.two_card_straight_draw_combis_on_turn2 = self.two_card_straight_draw_combis_on_turn_gen[1]

        # Straight draw on straight completed board
        self.turned_non_nut_straight_draw_on_straight_completed_turn_gen = self.turned_straight_draw_on_straight_completed_turn()
        self.turned_non_nut_straight_draw_on_straight_completed_turn1 = self.turned_non_nut_straight_draw_on_straight_completed_turn_gen[0]
        self.turned_non_nut_straight_draw_on_straight_completed_turn2 = self.turned_non_nut_straight_draw_on_straight_completed_turn_gen[1]

        # Nut straight on turns completely different nums
        self.nut_straight_nums_made_up_of_all_different_nums_gen = self.nut_straight_nums_made_up_of_all_different_nums()

        """ ##################    HELPER FUNCTIONS ONLY     ##############"""
        # SET helper function
        self.set_on_turn_gen = self.set_on_turn()
        self.turned_top_set_turn1 = self.set_on_turn_gen[0]
        self.turned_top_set_turn2 = self.set_on_turn_gen[1]
        self.turned_some_set_turn1 = self.set_on_turn_gen[2]  # N.B. includes top set as well
        self.turned_some_set_turn2 = self.set_on_turn_gen[3]

        # turned any flush;
        self.did_i_turn_any_flush_gen = self.did_i_turn_any_flush()
        self.turned_some_flush_turn1 = self.did_i_turn_any_flush_gen[1]
        self.turned_some_flush_turn2 = self.did_i_turn_any_flush_gen[3]
        self.turned_second_nut_flush_turn1 = self.did_i_turn_any_flush_gen[4]
        self.turned_second_nut_flush_turn2 = self.did_i_turn_any_flush_gen[5]

        # turned nut flush blocker (not draw but flush completed and I have the nut flush blocker in my hand)
        self.turned_nut_flush_blocker_gen = self.turned_nut_flush_blocker()
        self.turned_nut_flush_blocker_flop1 = self.turned_nut_flush_blocker_gen[0]
        self.turned_nut_flush_blocker_flop2 = self.turned_nut_flush_blocker_gen[1]

        # helpers for DRAWS
        # flush draw
        self.turned_flush_draw_on_turn_gen = self.turned_flush_draw_on_turn()
        self.turned_nut_flush_draw_turn1 = self.turned_flush_draw_on_turn_gen[0]
        self.turned_nut_flush_draw_turn2 = self.turned_flush_draw_on_turn_gen[1]
        self.turned_some_flush_draw_on_turn1 = self.turned_flush_draw_on_turn_gen[2]
        self.turned_some_flush_draw_on_turn2 = self.turned_flush_draw_on_turn_gen[3]

        self.second_nut_flush_nums_and_suits_gen = self.second_nut_flush_nums_and_suits()
        self.second_nut_flush_nums_and_suits_turn1 = self.second_nut_flush_nums_and_suits_gen[0]
        self.second_nut_flush_nums_and_suits_turn2 = self.second_nut_flush_nums_and_suits_gen[1]
        
        self.turned_second_nut_flush_draw_turn_gen = self.turned_second_nut_flush_draw_turn()
        self.turned_second_nut_flush_draw_turn1 = self.turned_second_nut_flush_draw_turn_gen[0]
        self.turned_second_nut_flush_draw_turn2 = self.turned_second_nut_flush_draw_turn_gen[1]

        # turned any flush above 10
        self.turned_flush_above_ten = self.turned_nut_flush_above_ten_turn()
        self.turned_flush_above_ten_turn1 = self.turned_flush_above_ten[0]
        self.turned_flush_above_ten_turn2 = self.turned_flush_above_ten[1]

        # turned any flush DRAW above 10
        self.turned_flush_draw_above_ten = self.turned_flush_draw_above_ten_turn()
        self.turned_flush_draw_above_ten_turn1 = self.turned_flush_draw_above_ten[0]
        self.turned_flush_draw_above_ten_turn2 = self.turned_flush_draw_above_ten[1]

        # turned double flush draw
        self.turned_double_flush_draw = self.turned_double_flush_draw_on_turn()
        self.turned_double_flush_draw_turn1 = self.turned_double_flush_draw[0]
        self.turned_double_flush_draw_turn2 = self.turned_double_flush_draw[1]

        # any made straight;
        self.turned_second_nut_straight_turn_gen = self.turned_second_nut_straight_turn()
        self.turned_second_nut_straight_turn1 = self.turned_second_nut_straight_turn_gen[0]
        self.turned_second_nut_straight_turn2 = self.turned_second_nut_straight_turn_gen[1]
        self.turned_some_straight_turn_gen = self.did_i_turn_any_straight()
        self.turned_some_straight_turn1 = self.turned_some_straight_turn_gen[1]
        self.turned_some_straight_turn2 = self.turned_some_straight_turn_gen[3]

        # Check if I have two pair on the turn
        self.any_two_pair_on_turn_generator = self.any_two_pair_on_turn()
        self.turned_any_two_pair_in_my_hand_turn1 = self.any_two_pair_on_turn_generator[0]
        self.turned_any_two_pair_in_my_hand_turn2 = self.any_two_pair_on_turn_generator[1]
        self.turned_any_two_pair_with_A_or_K_top_pair_turn1 = self.any_two_pair_on_turn_generator[2]
        self.turned_any_two_pair_with_A_or_K_top_pair_turn2 = self.any_two_pair_on_turn_generator[3]

        # top two pair helper
        self.top_two_pair_generator = self.top_two_pair_or_two_pair_with_top_pair()
        self.turned_top_two_pair_turn1 = self.top_two_pair_generator[0]
        self.turned_top_two_pair_turn2 = self.top_two_pair_generator[1]
        self.turned_two_pair_with_top_pair_turn1 = self.top_two_pair_generator[2]
        self.turned_two_pair_with_top_pair_turn2 = self.top_two_pair_generator[3]

        self.turned_top_two_pair_above_ten = self.turned_top_two_pair_above_ten_turn()
        self.turned_top_two_pair_above_ten_turn1 = self.turned_top_two_pair_above_ten[0]
        self.turned_top_two_pair_above_ten_turn2 = self.turned_top_two_pair_above_ten[1]

        # I.e. so not wrap draw possible with top two nums
        self.turned_top_two_pair_first_two_nums_more_than_four_apart_gen = self.turned_top_two_pair_first_two_nums_more_than_four_apart_turn()
        self.turned_top_two_pair_first_two_nums_more_than_four_apart_turn1 = self.turned_top_two_pair_first_two_nums_more_than_four_apart_gen[0]
        self.turned_top_two_pair_first_two_nums_more_than_four_apart_turn2 = self.turned_top_two_pair_first_two_nums_more_than_four_apart_gen[1]

        self.turned_top_two_pair_with_A_or_K_as_top_pair_turn1 = True if self.turned_top_two_pair_turn1 and self.turned_any_two_pair_with_A_or_K_top_pair_turn1 else False
        self.turned_top_two_pair_with_A_or_K_as_top_pair_turn2 = True if self.turned_top_two_pair_turn2 and self.turned_any_two_pair_with_A_or_K_top_pair_turn2 else False


        # Check if I have the nut AKQJ10 straight
        self.AKQJ10_nut_straight_in_my_hand_turn_generator = self.AKQJ10_nut_straight_in_my_hand_turn()
        self.AKQJ10_nut_straight_in_my_hand_turn1 = self.AKQJ10_nut_straight_in_my_hand_turn_generator[0]
        self.AKQJ10_nut_straight_in_my_hand_turn2 = self.AKQJ10_nut_straight_in_my_hand_turn_generator[1]

        # Inside straight draw helper 
        self.turned_inside_straight_draw_gen = self.turned_inside_straight_draw()
        self.turned_inside_straight_draw_turn1 = self.turned_inside_straight_draw_gen[0]
        self.turned_inside_straight_draw_turn2 = self.turned_inside_straight_draw_gen[1]

        # Rainbow turn helper
        self.turn1_rainbow = True if len(set(self.turn1_suit)) == 4 else False
        self.turn2_rainbow = True if len(set(self.turn2_suit)) == 4 else False

        # Loose definition of one-toned; but it works I believe
        # inspiration snips2_scenario5;
        # (Way to check is if flop was one-toned, then turn card is like >= 4 than highest flop card or <= 4 lowest flop card
        self.one_toned_turn_gen = self.one_toned_turn()
        self.one_toned_turn1 = self.one_toned_turn_gen[0]
        self.one_toned_turn2 = self.one_toned_turn_gen[1]

        # top set nothing completed
        self.turned_top_set_no_made_straight_or_flush_turn_gen = self.top_set_no_made_straight_or_flush_turn()
        self.turned_top_set_nothing_completed_turn1 = self.turned_top_set_no_made_straight_or_flush_turn_gen[0]
        self.turned_top_set_nothing_completed_turn2 = self.turned_top_set_no_made_straight_or_flush_turn_gen[2]

        # nothing completed on turn1 and/or turn2
        self.nothing_completed_turn1 = True if (not self.did_board_pair_on_turn1 and not self.did_straight_complete_on_turn1 and not self.did_flush_completed_on_turn1) else False
        self.nothing_completed_turn2 = True if (not self.did_board_pair_on_turn2 and not self.did_straight_complete_on_turn2 and not self.did_flush_completed_on_turn2) else False

        # ----------------------------------------------------------------------
        # Fill in what I hit on the turn;

        # SHARED NUTS
        # 1) nut straight
        self.turned_nut_straight_turn1 = self.turned_some_straight_turn_gen[0]
        self.turned_nut_straight_turn2 = self.turned_some_straight_turn_gen[2]

        # Don't move the below, it uses the two attributes directly above
        self.turned_straight_draw_turn_gen = self.turned_straight_draw_turn()
        self.turned_nut_straight_draw_turn1 = self.turned_straight_draw_turn_gen[0]
        self.turned_nut_straight_draw_turn2 = self.turned_straight_draw_turn_gen[1]
        self.turned_any_straight_draw_turn1 = self.turned_straight_draw_turn_gen[2]
        self.turned_any_straight_draw_turn2 = self.turned_straight_draw_turn_gen[3]
        
        # bot_run40_scenario4: two inside straight draws to nuts = straight draw!
        self.turned_two_inside_straight_draw_turn_gen = self.turned_two_inside_straight_draw_turn()
        self.turned_nut_straight_draw_turn1 = True if self.turned_two_inside_straight_draw_turn_gen[0] else self.turned_nut_straight_draw_turn1
        self.turned_nut_straight_draw_turn2 = True if self.turned_two_inside_straight_draw_turn_gen[1] else self.turned_nut_straight_draw_turn2

        # two straight blockers in my hand, e.g. K 10 9, and I have Q Q in my hand
        self.turned_two_straight_blockers_in_my_hand_gen = self.turned_two_straight_blockers_in_my_hand()
        self.turned_two_straight_blockers_in_my_hand_turn1 = self.turned_two_straight_blockers_in_my_hand_gen[0]
        self.turned_two_straight_blockers_in_my_hand_turn2 = self.turned_two_straight_blockers_in_my_hand_gen[1]
        self.straight_blocker_num_in_my_hand_turn1 = self.turned_two_straight_blockers_in_my_hand_gen[2]
        self.straight_blocker_num_in_my_hand_turn2 = self.turned_two_straight_blockers_in_my_hand_gen[3]

        # two SAME NUT straight num blockers accounts for
        # e.g. Q 10 9 6, and either K K or J J accounted for by being in my hand / on other turn
        self.two_same_nut_straight_blockers_accounted_for_gen = self.two_nut_straight_blockers_accounted_for()
        self.two_same_nut_straight_blockers_accounted_for_turn1 = self.two_same_nut_straight_blockers_accounted_for_gen[0]
        self.two_same_nut_straight_blockers_accounted_for_turn2 = self.two_same_nut_straight_blockers_accounted_for_gen[1]

        # two ANY NUT straight num blockers accounts for
        # e.g. Q 10 9 6, and two of any K J accounted for by being in my hand / on other turn
        self.two_mixed_nut_straight_blockers_accounted_for_gen = self.two_mixed_straight_blockers_accounted_for()
        self.two_mixed_nut_straight_blockers_accounted_for_turn1 = self.two_mixed_nut_straight_blockers_accounted_for_gen[0]
        self.two_mixed_nut_straight_blockers_accounted_for_turn2 = self.two_mixed_nut_straight_blockers_accounted_for_gen[1]

        # three straight blockers accounted for e.g. K 10 9, and I have Q Q in my hand and Q on the other turn
        self.three_same_num_straight_blockers_accounted_for_gen = self.three_straight_blockers_accounted_for()
        self.three_same_num_straight_blockers_accounted_for_turn1 = self.three_same_num_straight_blockers_accounted_for_gen[0]
        self.three_same_num_straight_blockers_accounted_for_turn2 = self.three_same_num_straight_blockers_accounted_for_gen[1]


        # WEAKER DRAW (flush OR straight draw)    - REMINDER: THIS NEEDS TO BE FIRST BECAUSE OTHER FUNCTIONS CALL ON THESE FUNCTIONS
        # 1) any wrap
        # 2) open-ended straight draw
        # 3) set with something completed
        self.nut_wrap_or_any_wrap_in_my_hand_turn_generator = self.nut_wrap_or_any_wrap_in_my_hand_turn()
        # any wrap includes the nut wrap below
        self.turned_nut_wrap_draw_turn1 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[0]
        self.turned_nut_wrap_draw_turn2 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[1]
        self.turned_some_wrap_draw_turn1 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[2]
        self.turned_some_wrap_draw_turn2 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[3]

        self.turned_set_with_something_completed_gen = self.turned_set_with_something_completed()
        # some set includes top set below
        self.turned_top_set_with_something_completed_turn1 = self.turned_set_with_something_completed_gen[0]
        self.turned_some_set_with_something_completed_turn1 = self.turned_set_with_something_completed_gen[1]
        self.turned_top_set_with_something_completed_turn2 = self.turned_set_with_something_completed_gen[2]
        self.turned_some_set_with_something_completed_turn2 = self.turned_set_with_something_completed_gen[3]
        
        self.turned_nut_flush_draw_inside_straight_draw_gen = self.turned_nut_flush_draw_inside_straight_draw()
        self.turned_nut_flush_draw_inside_straight_draw_turn1 = self.turned_nut_flush_draw_inside_straight_draw_gen[0]
        self.turned_nut_flush_draw_inside_straight_draw_turn2 = self.turned_nut_flush_draw_inside_straight_draw_gen[1]

        self.turned_second_nut_flush_draw_straight_draw_turn_gen = self.turned_second_nut_flush_draw_straight_draw_turn()
        self.turned_second_nut_flush_draw_straight_draw_turn1 = self.turned_second_nut_flush_draw_straight_draw_turn_gen[0]
        self.turned_second_nut_flush_draw_straight_draw_turn2= self.turned_second_nut_flush_draw_straight_draw_turn_gen[1]

        self.turned_inside_straight_draw_two_pair_second_nut_flush_draw_turn1 = True if self.turned_second_nut_flush_draw_turn1 and self.turned_any_two_pair_in_my_hand_turn1 and self.turned_inside_straight_draw_turn1 else False
        self.turned_inside_straight_draw_two_pair_second_nut_flush_draw_turn2 = True if self.turned_second_nut_flush_draw_turn2 and self.turned_any_two_pair_in_my_hand_turn2 and self.turned_inside_straight_draw_turn2 else False

        # STRONGER DRAW (flush & straight draw)
        # 1) nut flush draw any set
        # 2) nut flush draw top two pair
        # 3) nut wrap any set
        # 4) nut wrap top two pair
        # 5) nut flush + any wrap
        # 6) nut flush draw + any set
        # 7) nut flush draw + top two pair
        # 8) two nut flush draws on a single turn
        # 9) nut flush draw top set, straight completed
        # 9) any flush draw any wrap

        self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen = self.nut_flush_or_wrap_draw_with_set_or_two_pair()
        self.turned_nut_flush_draw_some_set_no_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[0]
        self.turned_nut_flush_draw_some_set_no_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[4]

        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[1]
        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[5]

        self.turned_nut_wrap_draw_some_set_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[2]
        self.turned_nut_wrap_draw_some_set_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[6]

        self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[3]
        self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[7]

        self.nut_flush_draw_any_wrap_gen = self.turned_nut_flush_draw_any_wrap()
        self.turned_nut_flush_draw_any_wrap_turn1 = self.nut_flush_draw_any_wrap_gen[0]
        self.turned_nut_flush_draw_any_wrap_turn2 = self.nut_flush_draw_any_wrap_gen[1]

        self.turned_nut_flush_draw_some_set_with_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[8]
        self.turned_nut_flush_draw_some_set_with_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[10]

        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[9]
        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[11]

        self.turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[12]
        self.turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[13]

        self.turned_top_set_some_flush_draw_turn_gen = self.turned_top_set_some_flush_draw_turn()
        self.turned_top_set_some_flush_draw_turn1 = self.turned_top_set_some_flush_draw_turn_gen[0]
        self.turned_top_set_some_flush_draw_turn2 = self.turned_top_set_some_flush_draw_turn_gen[1]

        # nut flush draw on both turns (different suits)
        self.nut_flush_draw_both_turns_different_suit_gen = self.nut_flush_draw_both_turns_different_suit()
        self.turned_nut_flush_draw_both_turns_different_suit_turn1 = self.nut_flush_draw_both_turns_different_suit_gen[0]
        self.turned_nut_flush_draw_both_turns_different_suit_turn2 = self.nut_flush_draw_both_turns_different_suit_gen[1]

        # nut flush draw with top set on straight completed turn
        self.nut_flush_draw_top_set_straight_completed_gen = self.nut_flush_draw_top_set_straight_completed()
        self.turned_nut_flush_draw_top_set_straight_completed_turn1 = self.nut_flush_draw_top_set_straight_completed_gen[0]
        self.turned_nut_flush_draw_top_set_straight_completed_turn2 = self.nut_flush_draw_top_set_straight_completed_gen[1]
        # nut flush draw with some set with straight completed
        self.turned_top_set_some_flush_draw_straight_completed_gen = self.top_set_some_flush_draw_straight_completed()
        self.turned_top_set_some_flush_draw_straight_completed_turn1 = self.turned_top_set_some_flush_draw_straight_completed_gen[0]
        self.turned_top_set_some_flush_draw_straight_completed_turn2 = self.turned_top_set_some_flush_draw_straight_completed_gen[1]

        # any set any flush draw + any higher straight draw on straight completed turn
        self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn_gen = self.any_set_flush_draw_higher_straight_on_straight_completed_turn()
        self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn1 = self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn_gen[0]
        self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn2 = self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn_gen[1]
        
        # turned nut wrap nut flush draw
        self.turned_nut_wrap_nut_flush_draw_turn1 = True if self.turned_nut_wrap_draw_turn1 and self.turned_nut_flush_draw_turn1 else False
        self.turned_nut_wrap_nut_flush_draw_turn2 = True if self.turned_nut_wrap_draw_turn2 and self.turned_nut_flush_draw_turn2 else False

        # any wrap any flush draw
        self.turned_any_wrap_and_any_flush_draw_gen = self.turned_any_wrap_and_any_flush_draw()
        self.turned_any_wrap_and_any_flush_gen_turn1 = self.turned_any_wrap_and_any_flush_draw_gen[0]
        self.turned_any_wrap_and_any_flush_gen_turn2 = self.turned_any_wrap_and_any_flush_draw_gen[1]
        

        # ABSOLUTE NUTS
        # 1) quads   2) overhouse    3) nut house (removed it from absolute nuts rating- creating its own rating)
        # 4) nut flush    5) straight flush
        self.turned_any_houses_on_turn_gen = self.turned_any_houses()
        self.turned_quads_turn1 = self.turned_any_houses_on_turn_gen[0]
        self.turned_quads_turn2 = self.turned_any_houses_on_turn_gen[8]

        self.turned_overhouse_turn1 = self.turned_any_houses_on_turn_gen[2]
        self.turned_overhouse_turn2 = self.turned_any_houses_on_turn_gen[10]

        self.turned_nut_overhouse_gen = self.turned_nut_overhouse()
        self.turned_nut_overhouse_turn1 = self.turned_nut_overhouse_gen[0]
        self.turned_nut_overhouse_turn2 = self.turned_nut_overhouse_gen[1]

        self.turned_nut_house_turn1 = self.turned_any_houses_on_turn_gen[1]
        self.turned_nut_house_turn2 = self.turned_any_houses_on_turn_gen[9]

        # bot_run75 scenario1 second nut house with overhouse avail
        self.turned_second_nut_house_with_one_overhouse_avail = self.turned_second_nut_house_with_one_overhouse_avail_turn()
        self.turned_second_nut_house_with_one_overhouse_avail_turn1 = self.turned_second_nut_house_with_one_overhouse_avail[0]
        self.turned_second_nut_house_with_one_overhouse_avail_turn2 = self.turned_second_nut_house_with_one_overhouse_avail[1]

        self.turned_nut_flush_turn1 = self.did_i_turn_any_flush_gen[0]
        self.turned_nut_flush_turn2 = self.did_i_turn_any_flush_gen[2]

        self.straight_flush_on_turn_gen = self.is_straight_flush_on_turn()
        # creating these two for logging, otherwise dictionary cannot have two of same keys- bottom of this page!
        self.turned_straight_flush_on_turn1 = self.straight_flush_on_turn_gen[0]
        self.turned_straight_flush_on_turn2 = self.straight_flush_on_turn_gen[1]

        self.turned_non_shared_nut_house = self.turned_non_shared_nut_house_on_turn()
        self.turned_non_shared_nut_house_turn1 = self.turned_non_shared_nut_house[0]
        self.turned_non_shared_nut_house_turn2 = self.turned_non_shared_nut_house[1]

        # STRONG BACKUP HAND
        # 1) set nothing completed
        # 2) two pair with top pair and flush draw
        # 3) two pair with top pair and straight draw
        # 3) trips
        self.turned_some_set_nothing_completed_turn1 = self.turned_top_set_no_made_straight_or_flush_turn_gen[1]
        self.turned_some_set_nothing_completed_turn2 = self.turned_top_set_no_made_straight_or_flush_turn_gen[3]
        
        self.turned_two_pair_with_top_pair_and_flush_draw_turn1 = True if self.turned_two_pair_with_top_pair_turn1 and self.turned_some_flush_draw_on_turn1 else False
        self.turned_two_pair_with_top_pair_and_flush_draw_turn2 = True if self.turned_two_pair_with_top_pair_turn2 and self.turned_some_flush_draw_on_turn2 else False
        self.turned_two_pair_with_top_pair_and_straight_draw_turn1 = True if self.turned_two_pair_with_top_pair_turn1 and self.turned_any_straight_draw_turn1 else False
        self.turned_two_pair_with_top_pair_and_straight_draw_turn2 = True if self.turned_two_pair_with_top_pair_turn2 and self.turned_any_straight_draw_turn2 else False
        
        # TO DO: wonder if I should make a check if I turned it and it wasn't there on flop
        # or if no one bet or I bet on flop; this would be much stronger.
        self.turned_trips_turn1 = self.turned_any_houses_on_turn_gen[6]
        self.turned_trips_turn2 = self.turned_any_houses_on_turn_gen[14]

        self.tcp_turn1 = True if self.turn1_nums[0] == self.turn1_nums[1] else False
        self.tcp_turn2 = True if self.turn2_nums[0] == self.turn2_nums[1] else False

        self.turned_trips_tcp_turn1 = True if self.turned_trips_turn1 and self.tcp_turn1 else False
        self.turned_trips_tcp_turn2 = True if self.turned_trips_turn2 and self.tcp_turn2 else False

        self.turned_trips_tcp_with_overcards_on_turn = self.turned_trips_tcp_with_overcards()
        self.turned_trips_tcp_with_overcards_turn1 = self.turned_trips_tcp_with_overcards_on_turn[0]
        self.turned_trips_tcp_with_overcards_turn2 = self.turned_trips_tcp_with_overcards_on_turn[1]

        self.turned_trips_tcp_with_three_or_more_overcards = self.turned_trips_tcp_with_three_or_more_overcards_turn()
        self.turned_trips_tcp_with_three_or_more_overcards_turn1 = self.turned_trips_tcp_with_three_or_more_overcards[0]
        self.turned_trips_tcp_with_three_or_more_overcards_turn2 = self.turned_trips_tcp_with_three_or_more_overcards[1]

        self.turned_trips_tcp_with_four_or_more_overcards_gen = self.turned_trips_tcp_with_four_or_more_overcards()
        self.turned_trips_tcp_with_four_or_more_overcards_turn1 = self.turned_trips_tcp_with_four_or_more_overcards_gen[0]
        self.turned_trips_tcp_with_four_or_more_overcards_turn2 = self.turned_trips_tcp_with_four_or_more_overcards_gen[1]

        # turned trips non-shared
        self.turned_trips_non_shared_gen = self.turned_trips_non_shared()
        self.turned_trips_non_shared_tcp_turn1 = self.turned_trips_non_shared_gen[0]
        self.turned_trips_non_shared_tcp_turn2 = self.turned_trips_non_shared_gen[1]

        # turned trips non-shared non-tcp
        self.turned_trips_non_shared_non_tcp_gen = self.turned_trips_non_shared_non_tcp()
        self.turned_trips_non_shared_non_tcp_turn1 = self.turned_trips_non_shared_non_tcp_gen[0]
        self.turned_trips_non_shared_non_tcp_turn2 = self.turned_trips_non_shared_non_tcp_gen[1]

        # MADE HAND POTENTIALLY DOMINATED
        # 1) house with overhouse avail
        # 2) underhouse
        # 3) second or third nut house
        # 4) Made weird straight on turn (to be added- see physical notes)
        self.turned_nut_house_with_overhouse_avail_turn1 = self.turned_any_houses_on_turn_gen[3]
        self.turned_nut_house_with_overhouse_avail_turn2 = self.turned_any_houses_on_turn_gen[11]

        # Don't move this, it references directly above
        # bot_run21_recent, equivalent of flopped_locked_house_bcp_above_queen_gen
        self.turned_locked_house_bcp_above_queen_gen = self.turned_locked_house_bcp_above_queen()
        self.turned_locked_house_bcp_above_queen_turn1 = self.turned_locked_house_bcp_above_queen_gen[0]
        self.turned_locked_house_bcp_above_queen_turn2 = self.turned_locked_house_bcp_above_queen_gen[1]

        self.turned_underhouse_turn1 = self.turned_any_houses_on_turn_gen[7]
        self.turned_underhouse_turn2 = self.turned_any_houses_on_turn_gen[15]

        self.turned_second_nut_house_turn1 = self.turned_any_houses_on_turn_gen[4]
        self.turned_second_nut_house_turn2 = self.turned_any_houses_on_turn_gen[12]

        self.turned_weak_house_turn1 = self.turned_any_houses_on_turn_gen[5]
        self.turned_weak_house_turn2 = self.turned_any_houses_on_turn_gen[13]

        # inspo: old_bot_run6_1 scenario4;
        self.turned_any_house_turn1 = True if any([self.turned_nut_house_turn1, self.turned_second_nut_house_turn1, self.turned_weak_house_turn1, self.turned_underhouse_turn1]) else False
        self.turned_any_house_turn2 = True if any([self.turned_nut_house_turn2, self.turned_second_nut_house_turn2, self.turned_weak_house_turn2, self.turned_underhouse_turn2]) else False

        # helper - don't move them up they rely on things above
        # any straight + flush draw (N.B. if you have wrap you have straight draw so no need to add wrap)
        self.turned_some_straight_and_flush_draw_turn1 = True if self.turned_some_flush_draw_on_turn1 and self.turned_any_straight_draw_turn1 else False
        self.turned_some_straight_and_flush_draw_turn2 = True if self.turned_some_flush_draw_on_turn2 and self.turned_any_straight_draw_turn2 else False

        # helper
        self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_gen = self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop()
        self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn1 = self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_gen[0]
        self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn2 = self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_gen[1]

        # overpair
        self.turned_overpair_to_any_turn_gen = self.turned_overpair_to_any_turn()
        self.turned_overpair_to_any_turn1 = self.turned_overpair_to_any_turn_gen[0]
        self.turned_overpair_to_any_turn2 = self.turned_overpair_to_any_turn_gen[1]

        # Did flush completed on board paired turn
        self.flush_completed_paired_turn_gen = self.flush_completed_paired_turn()
        self.flush_completed_paired_turn1 = self.flush_completed_paired_turn_gen[0]
        self.flush_completed_paired_turn2 = self.flush_completed_paired_turn_gen[1]
        self.turned_flush_on_board_paired_turn1 = self.flush_completed_paired_turn_gen[2]
        self.turned_flush_on_board_paired_turn2 = self.flush_completed_paired_turn_gen[3]

        # inspiration old_bot_run7_scenario10; and seen a few times now
        self.flush_completed_seven_flush_cards_accounted_for = self.flush_completed_seven_flush_cards_accounted_for_gen()
        self.flush_completed_seven_flush_cards_accounted_for_turn1 = self.flush_completed_seven_flush_cards_accounted_for[0]
        self.flush_completed_seven_flush_cards_accounted_for_turn2 = self.flush_completed_seven_flush_cards_accounted_for[1]

        # Did straight completed on board paired turn
        self.straight_completed_paired_turn_gen = self.straight_completed_paired_turn()
        self.turned_straight_on_board_paired_turn1 = self.straight_completed_paired_turn_gen[0]
        self.turned_straight_on_board_paired_turn2 = self.straight_completed_paired_turn_gen[1]
        self.turned_nut_straight_on_board_paired_turn1 = self.straight_completed_paired_turn_gen[2]
        self.turned_nut_straight_on_board_paired_turn2 = self.straight_completed_paired_turn_gen[3]

        # Nums that complete nut straight on both turns are different
        self.nums_completing_nut_straight_on_turns_different = self.nums_completing_nut_straight_on_turns_different_gen()

        # inspiration from new_bot_run20_scenario5; top pair with overcards to the turn that do not complete any straight
        self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_gen = self.turned_top_pair_with_overcards_that_do_not_complete_any_straight()
        self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn1 = self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_gen[0]
        self.overcards_in_num_list_do_not_complete_straight_turn1 = self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_gen[1]
        self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn2 = self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_gen[2]
        self.overcards_in_num_list_do_not_complete_straight_turn2 = self.turned_top_pair_with_overcards_that_do_not_complete_any_straight_gen[3]

        # inspo: old_bot_run5_scenario7; second nut flush draw + overpair + nothing completed -> rate it weaker_draw
        self.turned_second_nut_flush_draw_overpair_noth_complete_turn1 = True if self.turned_second_nut_flush_draw_turn1 and self.turned_overpair_to_any_turn1 and self.nothing_completed_turn1 else False
        self.turned_second_nut_flush_draw_overpair_noth_complete_turn2 = True if self.turned_second_nut_flush_draw_turn2 and self.turned_overpair_to_any_turn2 and self.nothing_completed_turn2 else False

    def my_hand_ratings_on_both_turns(self):
        hand_ratings_turn1_made = dict()
        hand_ratings_turn2_made = dict()
        hand_ratings_turn1_draw = dict()
        hand_ratings_turn2_draw = dict()

        hand_ratings_turn1_made['absolute_nuts'] = dict()
        hand_ratings_turn1_made['shared_nuts'] = dict()
        hand_ratings_turn1_made['strong_backup_hand'] = dict()
        hand_ratings_turn1_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_turn1_made['current_nuts'] = dict()
        hand_ratings_turn1_draw['stronger_draw'] = dict()
        hand_ratings_turn1_draw['weaker_draw'] = dict()

        hand_ratings_turn2_made['absolute_nuts'] = dict()
        hand_ratings_turn2_made['shared_nuts'] = dict()
        hand_ratings_turn2_made['strong_backup_hand'] = dict()
        hand_ratings_turn2_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_turn2_made['current_nuts'] = dict()
        hand_ratings_turn2_draw['stronger_draw'] = dict()
        hand_ratings_turn2_draw['weaker_draw'] = dict()

        # STRONGER DRAWS
        # turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_some_set_no_straight_compl_turn1'] = self.turned_nut_flush_draw_some_set_no_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_top_set_some_flush_draw_turn1'] = self.turned_top_set_some_flush_draw_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_wrap_draw_some_set_turn1'] = self.turned_nut_wrap_draw_some_set_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1'] = self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_any_wrap_turn1'] = self.turned_nut_flush_draw_any_wrap_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_some_set_with_straight_compl_turn1'] = self.turned_nut_flush_draw_some_set_with_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_both_turns_different_suit_turn1'] = self.turned_nut_flush_draw_both_turns_different_suit_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_top_set_straight_completed_turn1'] = self.turned_nut_flush_draw_top_set_straight_completed_turn1
        # old_bot_run6_1 scenario8; removing lowest nut wrap if it is like this: 8 9 on turn and I have 5 6 7
        # because that is NOT a strong draw.
        hand_ratings_turn1_draw['stronger_draw']['turned_any_wrap_and_any_flush_gen_turn1'] = self.turned_any_wrap_and_any_flush_gen_turn1
        # bot_run32_scenario1
        hand_ratings_turn1_draw['stronger_draw']['turned_any_set_flush_draw_higher_straight_on_straight_completed_turn1'] = self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_wrap_nut_flush_draw_turn1'] = self.turned_nut_wrap_nut_flush_draw_turn1

        # turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_some_set_no_straight_compl_turn2'] = self.turned_nut_flush_draw_some_set_no_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_top_set_some_flush_draw_turn2'] = self.turned_top_set_some_flush_draw_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_wrap_draw_some_set_turn2'] = self.turned_nut_wrap_draw_some_set_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2'] = self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_any_wrap_turn2'] = self.turned_nut_flush_draw_any_wrap_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_some_set_with_straight_compl_turn2'] = self.turned_nut_flush_draw_some_set_with_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_both_turns_different_suit_turn2'] = self.turned_nut_flush_draw_both_turns_different_suit_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_top_set_straight_completed_turn2'] = self.turned_nut_flush_draw_top_set_straight_completed_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_any_wrap_and_any_flush_gen_turn2'] = self.turned_any_wrap_and_any_flush_gen_turn2
        # bot_run32_scenario1
        hand_ratings_turn2_draw['stronger_draw']['turned_any_set_flush_draw_higher_straight_on_straight_completed_turn2'] = self.turned_any_set_flush_draw_higher_straight_on_straight_completed_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_wrap_nut_flush_draw_turn2'] = self.turned_nut_wrap_nut_flush_draw_turn2

        # WEAKER DRAWS
        # turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_nut_wrap_draw_turn1'] = self.turned_nut_wrap_draw_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_some_wrap_draw_turn1'] = self.turned_some_wrap_draw_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_top_set_with_something_completed_turn1'] = self.turned_top_set_with_something_completed_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_some_set_with_something_completed_turn1'] = self.turned_some_set_with_something_completed_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_some_straight_and_flush_draw_turn1'] = self.turned_some_straight_and_flush_draw_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_nut_flush_draw_inside_straight_draw_turn1'] = self.turned_nut_flush_draw_inside_straight_draw_turn1
        # bot_run40_scenario4turned_second_nut_flush_draw_straight_draw_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_second_nut_flush_draw_straight_draw_turn1'] = self.turned_second_nut_flush_draw_straight_draw_turn1
        # old_bot_run5_scenario7;
        hand_ratings_turn1_draw['weaker_draw']['turned_second_nut_flush_draw_overpair_noth_complete_turn1'] = self.turned_second_nut_flush_draw_overpair_noth_complete_turn1
        # bot_run42_scenario4
        hand_ratings_turn1_draw['weaker_draw']['turned_inside_straight_draw_two_pair_second_nut_flush_draw_turn1'] = self.turned_inside_straight_draw_two_pair_second_nut_flush_draw_turn1
        # bot_run40_scenario3
        hand_ratings_turn1_draw['weaker_draw']['turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn1'] = self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn1
        # bot_run97_scenario2 trips tcp with any overcards - folded to fake bet because nothing was rated
        hand_ratings_turn1_draw['weaker_draw']['turned_trips_tcp_with_overcards_turn1'] = self.turned_trips_tcp_with_overcards_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_top_set_some_flush_draw_straight_completed_turn1'] = self.turned_top_set_some_flush_draw_straight_completed_turn1

        # turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_nut_wrap_draw_turn2'] = self.turned_nut_wrap_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_some_wrap_draw_turn2'] = self.turned_some_wrap_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_top_set_with_something_completed_turn2'] = self.turned_top_set_with_something_completed_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_some_set_with_something_completed_turn2'] = self.turned_some_set_with_something_completed_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_some_straight_and_flush_draw_turn2'] = self.turned_some_straight_and_flush_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_nut_flush_draw_inside_straight_draw_turn2'] = self.turned_nut_flush_draw_inside_straight_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_second_nut_flush_draw_straight_draw_turn2'] = self.turned_second_nut_flush_draw_straight_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_second_nut_flush_draw_overpair_noth_complete_turn2'] = self.turned_second_nut_flush_draw_overpair_noth_complete_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_inside_straight_draw_two_pair_second_nut_flush_draw_turn2'] = self.turned_inside_straight_draw_two_pair_second_nut_flush_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn2'] = self.turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_trips_tcp_with_overcards_turn2'] = self.turned_trips_tcp_with_overcards_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_top_set_some_flush_draw_straight_completed_turn2'] = self.turned_top_set_some_flush_draw_straight_completed_turn2
        # ABSOLUTE NUTS
        # turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_quads_turn1'] = self.turned_quads_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_nut_overhouse_turn1'] = self.turned_nut_overhouse_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_nut_flush_turn1'] = self.turned_nut_flush_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_straight_flush_on_turn1'] = self.turned_straight_flush_on_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_non_shared_nut_house_turn1'] = self.turned_non_shared_nut_house_turn1
        # turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_quads_turn2'] = self.turned_quads_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_nut_overhouse_turn2'] = self.turned_nut_overhouse_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_nut_flush_turn2'] = self.turned_nut_flush_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_straight_flush_on_turn2'] = self.turned_straight_flush_on_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_non_shared_nut_house_turn2'] = self.turned_non_shared_nut_house_turn2

        # CURRENT nuts but can change
        # turn1
        hand_ratings_turn1_made['current_nuts']['turned_top_set_nothing_completed_turn1'] = self.turned_top_set_nothing_completed_turn1
        # turn2
        hand_ratings_turn2_made['current_nuts']['turned_top_set_nothing_completed_turn2'] = self.turned_top_set_nothing_completed_turn2

        # SHARED NUTS - i.e. nut straight
        hand_ratings_turn1_made['shared_nuts']['turned_nut_straight_turn1'] = self.turned_nut_straight_turn1
        hand_ratings_turn2_made['shared_nuts']['turned_nut_straight_turn2'] = self.turned_nut_straight_turn2
        

        # STRONG BACKUP HAND
        # turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_some_set_nothing_completed_turn1'] = self.turned_some_set_nothing_completed_turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_top_two_pair_above_ten_turn1'] = self.turned_top_two_pair_above_ten_turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_flush_draw_turn1'] = self.turned_two_pair_with_top_pair_and_flush_draw_turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_straight_draw_turn1'] = self.turned_two_pair_with_top_pair_and_straight_draw_turn1
        # turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_some_set_nothing_completed_turn2'] = self.turned_some_set_nothing_completed_turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_top_two_pair_one_toned_turn2'] = self.turned_top_two_pair_turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_flush_draw_turn2'] = self.turned_two_pair_with_top_pair_and_flush_draw_turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_straight_draw_turn2'] = self.turned_two_pair_with_top_pair_and_straight_draw_turn2
        # MADE HAND POTENTIALLY DOMINATE
        # turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_nut_house_with_overhouse_avail_turn1'] = self.turned_nut_house_with_overhouse_avail_turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_top_two_pair_above_ten_turn2'] = self.turned_top_two_pair_above_ten_turn2
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_second_nut_house_turn1'] = self.turned_second_nut_house_turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_weak_house_turn1'] = self.turned_weak_house_turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_second_nut_straight_turn1'] = self.turned_second_nut_straight_turn1
        # turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_nut_house_with_overhouse_avail_turn2'] = self.turned_nut_house_with_overhouse_avail_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_underhouse_turn2'] = self.turned_underhouse_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_second_nut_house_turn2'] = self.turned_second_nut_house_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_weak_house_turn2'] = self.turned_weak_house_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_second_nut_straight_turn1'] = self.turned_second_nut_straight_turn2
        

        # summary of what I hit on turn
        hand_ratings_turn1_summary = dict()
        hand_ratings_turn2_summary = dict()

        # for the 'any()' below see the comments of this function
        hand_ratings_turn1_summary['absolute_nuts'] = True if any([card for card in hand_ratings_turn1_made['absolute_nuts'].values()]) else False
        hand_ratings_turn1_summary['shared_nuts'] = True if any([card for card in hand_ratings_turn1_made['shared_nuts'].values()]) else False
        hand_ratings_turn1_summary['strong_backup_hand'] = True if any([card for card in hand_ratings_turn1_made['strong_backup_hand'].values()]) else False
        hand_ratings_turn1_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_turn1_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_turn1_summary['stronger_draw'] = True if any([card for card in hand_ratings_turn1_draw['stronger_draw'].values()]) else False
        hand_ratings_turn1_summary['weaker_draw'] = True if any([card for card in hand_ratings_turn1_draw['weaker_draw'].values()]) else False

        hand_ratings_turn2_summary['absolute_nuts'] = True if any([card for card in hand_ratings_turn2_made['absolute_nuts'].values()]) else False
        hand_ratings_turn2_summary['shared_nuts'] = True if any([card for card in hand_ratings_turn2_made['shared_nuts'].values()]) else False
        hand_ratings_turn2_summary['strong_backup_hand'] = True if any([card for card in hand_ratings_turn2_made['strong_backup_hand'].values()]) else False
        hand_ratings_turn2_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_turn2_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_turn2_summary['stronger_draw'] = True if any([card for card in hand_ratings_turn2_draw['stronger_draw'].values()]) else False
        hand_ratings_turn2_summary['weaker_draw'] = True if any([card for card in hand_ratings_turn2_draw['weaker_draw'].values()]) else False

        return (hand_ratings_turn1_made, hand_ratings_turn2_made, hand_ratings_turn1_draw,
                hand_ratings_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary)

    def did_board_pair_on_turn(self):
        is_turn1_paired, is_turn2_paired = False, False
        is_turn1_top_card_paired, is_turn2_top_card_paired = False, False
        if len(set(self.turn1_nums)) < 4:
            is_turn1_paired = True
        if is_turn1_paired:
            if self.turn1_nums.count(self.turn1_nums[0]) >= 2:
                is_turn1_top_card_paired = True
        if len(set(self.turn2_nums)) < 4:
            is_turn2_paired = True
        if is_turn2_paired:
            if self.turn2_nums.count(self.turn2_nums[0]) >= 2:
                is_turn2_top_card_paired = True
        return is_turn1_paired, is_turn1_top_card_paired, is_turn2_paired, is_turn2_top_card_paired

    def paired_card_on_other_turn(self):
        """If the paired card on one turn appears on the turn on other board"""
        board_paired_turn1_card_on_turn2 = False
        board_paired_turn2_card_on_turn1 = False
        if self.did_board_pair_on_turn1:
            paired_num_turn1 = [num for num in self.turn1_nums if self.turn1_nums.count(num)>=2]
            if any(num in self.turn2_nums for num in paired_num_turn1):
                board_paired_turn1_card_on_turn2 = True
        if self.did_board_pair_on_turn2:
            paired_num_turn2 = [num for num in self.turn2_nums if self.turn2_nums.count(num)>=2]
            if any(num in self.turn1_nums for num in paired_num_turn2):
                board_paired_turn2_card_on_turn1 = True

        return board_paired_turn1_card_on_turn2, board_paired_turn2_card_on_turn1

    def two_card_straight_flush_combis_on_turn_generator(self):
        def find_two_missing_straight_flush(nums, suit):
            combis = []
            nums_set = set(nums)
            for start in range(14, 4, -1):
                straight = set(range(start, start - 5, -1))
                missing = straight - nums_set
                if len(missing) == 2 and len(straight & nums_set) == 3:
                    missing_nums = sorted(missing, reverse=True)
                    combis.append([[missing_nums[0], suit], [missing_nums[1], suit]])
            return combis

        two_card_straight_flush_combis_on_turn = []

        for suit in set(self.turn1_suit):
            nums = [num for num, s in zip(self.turn1_nums, self.turn1_suit) if s == suit]
            if len(nums) >= 2:
                two_card_straight_flush_combis_on_turn += find_two_missing_straight_flush(nums, suit)

        for suit in set(self.turn2_suit):
            nums = [num for num, s in zip(self.turn2_nums, self.turn2_suit) if s == suit]
            if len(nums) >= 2:
                two_card_straight_flush_combis_on_turn += find_two_missing_straight_flush(nums, suit)

        return two_card_straight_flush_combis_on_turn

    def two_card_straight_draw_combis_on_turn(self):
        """
        Simply gather all the two card combis between two numbers if they are close enough together.
        
        If straight completed, then we only care if there is a bigger straight. 
        And that is only possible if you are drawing to a straight with the FIRST TWO cards of the turn. 
        And if the first two cards are close enough. 
        Can be complicated, as a higher straight is possible with middle two cards, but let's ignore that, 
        as you want the nut straight if you are going to draw with a straight out there. 
        e.g. 
        10 7 5 3 ; only keep 9 8 straight draw
        
        N.B. if the first three cards make a straight, there is no higher straight to draw to.
        SO empty the list of two card straight draws.
        If the third card is one away from second card,
        i.e. 8 7 6 -> no higher straight draw
             8 7 5 -> 10 9 higher straight draw
             8 7 4 -> 10 9 and 9 6 higher straight draw

             8 6 5 -> no higher straight draw
             8 6 4 -> 9 7 higher straight draw


        (R)!!! A note as reminder and TO DO.
        In this function, simply collect all 2 card combis that make the straight draw.
        DO NOT NULLIFY here. NULLIFY in functions where I say I have flopped straight completed for example.

        # TO DO: Where I have used this function or two_card_straight_combi's as a point to nullify.
        Change that, I know I have used it in some places.
           """
        two_card_turn1_straight_draw_combis = []
        two_card_turn2_straight_draw_combis = []
        two_card_turn_straight_draw_combis = []
        for turn in [self.turn1_nums, self.turn2_nums]:
            for indx in range(len(turn) - 1):
                if turn[indx] - turn[indx + 1] == 1:  # 8 7
                    two_card_turn_straight_draw_combis.append([turn[indx] + 2, turn[indx] + 1])
                    two_card_turn_straight_draw_combis.append([turn[indx] + 1, turn[indx + 1] - 1])
                    two_card_turn_straight_draw_combis.append([turn[indx + 1] - 1, turn[indx + 1] - 2])
                if turn[indx] - turn[indx + 1] == 2:  # 8 6
                    two_card_turn_straight_draw_combis.append([turn[indx] + 1, turn[indx] - 1])
                    two_card_turn_straight_draw_combis.append([turn[indx] - 1, turn[indx + 1] - 1])
                if turn[indx] - turn[indx + 1] == 3:  # 8 5
                    two_card_turn_straight_draw_combis.append([turn[indx] - 1, turn[indx] - 2])
            if turn == self.turn1_nums:
                # See shallow copy as to why we need [:] at the end, otherwise we are assigning three_card_wrap_combis_on_turn1 to three_card_wrap_combis_on_turn
                # so when we change the latter later on, the former changes too!!!
                two_card_turn1_straight_draw_combis = two_card_turn_straight_draw_combis[:]
                two_card_turn_straight_draw_combis = []
            else:
                two_card_turn2_straight_draw_combis = two_card_turn_straight_draw_combis[:]
        
        # Nullify-ish if straight completed
        if self.did_straight_complete_on_turn1:
            if self.turn1_nums[0] - self.turn1_nums[1] <= 3:
                if self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 2:  # 8 7 5
                    two_card_turn1_straight_draw_combis = [two_card_turn1_straight_draw_combis[0]]
                elif self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 3:  # 8 7 4
                    two_card_turn1_straight_draw_combis = two_card_turn1_straight_draw_combis[:2]
                elif self.turn1_nums[0] - self.turn1_nums[1] == 2 and self.turn1_nums[1] - self.turn1_nums[2] == 2:  # 8 6 4
                    two_card_turn1_straight_draw_combis = [two_card_turn1_straight_draw_combis[0]]
                else:
                    two_card_turn1_straight_draw_combis = []
            else:
                # first two cards far apart enough to consider last three cards straight draw combi
                if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 2:  # 8 7 5
                    two_card_turn1_straight_draw_combis = [two_card_turn1_straight_draw_combis[0]]
                elif self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 3:  # 8 7 4
                    two_card_turn1_straight_draw_combis = two_card_turn1_straight_draw_combis[:2]
                elif self.turn1_nums[1] - self.turn1_nums[2] == 2 and self.turn1_nums[2] - self.turn1_nums[3] == 2:  # 8 6 4
                    two_card_turn1_straight_draw_combis = [two_card_turn1_straight_draw_combis[0]]
                else:
                    two_card_turn1_straight_draw_combis = []
        
        if self.did_straight_complete_on_turn2:
            if self.turn2_nums[0] - self.turn2_nums[1] <= 3:
                if self.turn2_nums[0] - self.turn2_nums[1] == 1 and self.turn2_nums[1] - self.turn2_nums[2] == 2:  # 8 7 5
                    two_card_turn2_straight_draw_combis = [two_card_turn2_straight_draw_combis[0]]
                elif self.turn2_nums[0] - self.turn2_nums[1] == 1 and self.turn2_nums[1] - self.turn2_nums[2] == 3:  # 8 7 4
                    two_card_turn2_straight_draw_combis = two_card_turn2_straight_draw_combis[:2]
                elif self.turn2_nums[0] - self.turn2_nums[1] == 2 and self.turn2_nums[1] - self.turn2_nums[2] == 2:  # 8 6 4
                    two_card_turn2_straight_draw_combis = [two_card_turn2_straight_draw_combis[0]]
                else:
                    two_card_turn2_straight_draw_combis = []
            else:
                # first two cards far apart enough to consider last three cards straight draw combi
                if self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 2:  # 8 7 5
                    two_card_turn2_straight_draw_combis = [two_card_turn2_straight_draw_combis[0]]
                elif self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 3:  # 8 7 4
                    two_card_turn2_straight_draw_combis = two_card_turn2_straight_draw_combis[:2]
                elif self.turn2_nums[1] - self.turn2_nums[2] == 2 and self.turn2_nums[2] - self.turn2_nums[3] == 2:  # 8 6 4
                    two_card_turn2_straight_draw_combis = [two_card_turn2_straight_draw_combis[0]]
                else:
                    two_card_turn2_straight_draw_combis = []

        # Edge case if K J on board, and one combi is 14, 12, remove it; it is not straight draw but inside straight draw
        # that I capture elsewhere; can just check if [[14, 12], [12, 10]] are the first two combis; if you think about it this covers it
        if len(two_card_turn1_straight_draw_combis) >= 2:
            if two_card_turn1_straight_draw_combis[0] == [14, 12] and two_card_turn1_straight_draw_combis[1] == [12, 10]:
                two_card_turn1_straight_draw_combis = two_card_turn1_straight_draw_combis[1:]
        if len(two_card_turn2_straight_draw_combis) >= 2:
            if two_card_turn2_straight_draw_combis[0] == [14, 12] and two_card_turn2_straight_draw_combis[1] == [12, 10]:
                two_card_turn2_straight_draw_combis = two_card_turn2_straight_draw_combis[1:]

        # Remove any combis where num is > 14 or < 1
        valid_nums_range = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
        final_two_card_turn1_straight_draw_combis = []
        final_two_card_turn2_straight_draw_combis = []
        for combi in two_card_turn1_straight_draw_combis:
            if all(num in valid_nums_range for num in combi):
                final_two_card_turn1_straight_draw_combis.append(combi)
        for combi in two_card_turn2_straight_draw_combis:
            if all(num in valid_nums_range for num in combi):
                final_two_card_turn2_straight_draw_combis.append(combi)

        # if 14 is in two_card_turn1_straight_draw_combis or two_card_turn2_straight_draw_combis; need to adjust
        # at the moment, e.g. if 13 12 on the turn, then it will be 14, 11; but this isn't right
        # SEE dr18_scenario1 unit test.
        if final_two_card_turn1_straight_draw_combis:
            if final_two_card_turn1_straight_draw_combis[0] == [14, 11]:
                final_two_card_turn1_straight_draw_combis = final_two_card_turn1_straight_draw_combis[1:]
        if final_two_card_turn2_straight_draw_combis:
            if final_two_card_turn2_straight_draw_combis[0] == [14, 11]:
                final_two_card_turn2_straight_draw_combis = final_two_card_turn2_straight_draw_combis[1:]
        return final_two_card_turn1_straight_draw_combis, final_two_card_turn2_straight_draw_combis

    def turned_straight_draw_on_straight_completed_turn(self):
        """
        This is if I have a normal straight draw on a striaght completed turn.

        e.g. turn is 6 5 3 and i have 4 3 in my hand.
        This will be something 'weak'.
        Not even enough to be marked as weak draw I think, but it is useful and comes up.
        It came from bot_run23 scenario1 on turn.

        N.B. This can only happen if there is ONE gap between any three straight completing cards!
        So let's consider first three cards and second three cards.

        LATER ON ADDING:
        e.g. K J 9, and I have two of those and one of the gappers, e.g. J 10 9.
        Worth adding, I have hit this scenario a few times now.
        """
        turned_non_nut_straight_draw_on_straight_completed_turn1 = False
        turned_non_nut_straight_draw_on_straight_completed_turn2 = False
        first_three_turn1 = self.turn1_nums[:3]
        second_three_turn1 = self.turn1_nums[:3]
        first_three_turn2 = self.turn2_nums[:3]
        second_three_turn2 = self.turn2_nums[:3]

        # one gapper
        if self.turn1_nums[2] - self.turn1_nums[0] == 3:  # 6 5 3
            if sum(card in self.num_list for card in first_three_turn1) >= 2:
                turned_non_nut_straight_draw_on_straight_completed_turn1 = True
        if self.turn1_nums[3] - self.turn1_nums[1] == 3:  # 6 5 3
            if sum(card in self.num_list for card in second_three_turn1) >= 2:
                turned_non_nut_straight_draw_on_straight_completed_turn1 = True

        if self.turn2_nums[2] - self.turn2_nums[0] == 3:  # 6 5 3
            if sum(card in self.num_list for card in first_three_turn2) >= 2:
                turned_non_nut_straight_draw_on_straight_completed_turn2 = True
        if self.turn2_nums[3] - self.turn2_nums[1] == 3:  # 6 5 3
            if sum(card in self.num_list for card in second_three_turn2) >= 2:
                turned_non_nut_straight_draw_on_straight_completed_turn2 = True
        
        # two gapper (btw first three turn cards)
        if self.turn1_nums[0] - self.turn1_nums[1] == 2 and self.turn1_nums[1] - self.turn1_nums[2] == 2:  # K J 9
            if any(card in self.num_list for card in first_three_turn1):
                if self.turn1_nums[0] - 1 in self.num_list  or self.turn1_nums[1] - 1 in self.num_list:
                    turned_non_nut_straight_draw_on_straight_completed_turn1 = True
        if self.turn2_nums[0] - self.turn2_nums[1] == 2 and self.turn2_nums[1] - self.turn2_nums[2] == 2:  # K J 9
            if any(card in self.num_list for card in first_three_turn2):
                if self.turn2_nums[0] - 1 in self.num_list  or self.turn2_nums[1] - 1 in self.num_list:
                    turned_non_nut_straight_draw_on_straight_completed_turn2 = True

        # two gapper (btw second three turn cards);
        # Need to check first and second turn cards are far away enough so no higher straights are made
        # Let's say they need to be at least 3 away from each other
        if self.turn1_nums[0] - self.turn1_nums[1] >= 3 and self.turn1_nums[1] - self.turn1_nums[2] == 2 and self.turn1_nums[2] - self.turn1_nums[3] == 2:  # 7 5 3
            if any(card in self.num_list for card in second_three_turn1):
                if self.turn1_nums[1] - 1 in self.num_list or self.turn1_nums[2] - 1 in self.num_list:
                    turned_non_nut_straight_draw_on_straight_completed_turn1 = True
        if self.turn2_nums[0] - self.turn2_nums[1] >= 3 and self.turn2_nums[1] - self.turn2_nums[2] == 2 and self.turn2_nums[2] - self.turn2_nums[3] == 2:  # 7 5 3
            if any(card in self.num_list for card in second_three_turn2):
                if self.turn2_nums[1] - 1 in self.num_list or self.turn2_nums[2] - 1 in self.num_list:
                    turned_non_nut_straight_draw_on_straight_completed_turn2 = True

        # Nullify
        turned_non_nut_straight_draw_on_straight_completed_turn1 = False if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 else turned_non_nut_straight_draw_on_straight_completed_turn1
        turned_non_nut_straight_draw_on_straight_completed_turn2 = False if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2 else turned_non_nut_straight_draw_on_straight_completed_turn2
        return turned_non_nut_straight_draw_on_straight_completed_turn1, turned_non_nut_straight_draw_on_straight_completed_turn2

    def nut_straight_nums_made_up_of_all_different_nums(self):
        if self.did_straight_complete_on_turn1 and self.did_straight_complete_on_turn2:
            for num in self.two_card_combi_completing_straight_board_paired_turn1[0]:
                if num in self.two_card_combi_completing_straight_board_paired_turn2[0]:
                    return False
        return True

    def turned_straight_draw_turn(self):
        turned_nut_straight_draw_turn1 = False
        turned_nut_straight_draw_turn2 = False
        turned_any_straight_draw_turn1 = False
        turned_any_straight_draw_turn2 = False

        if self.two_card_straight_draw_combis_on_turn1:  # need to check as I am referencing [0] in line below this
            turned_nut_straight_draw_turn1 = True if all(num in self.num_list for num in self.two_card_straight_draw_combis_on_turn1[0]) else False
        if self.two_card_straight_draw_combis_on_turn2:
            turned_nut_straight_draw_turn2 = True if all(num in self.num_list for num in self.two_card_straight_draw_combis_on_turn2[0]) else False
        if self.two_card_straight_draw_combis_on_turn1:
            for combi in self.two_card_straight_draw_combis_on_turn1:
                if all(num in self.num_list for num in combi):
                    turned_any_straight_draw_turn1 = True
                    break
        if self.two_card_straight_draw_combis_on_turn2:
            for combi in self.two_card_straight_draw_combis_on_turn2:
                if all(num in self.num_list for num in combi):
                    turned_any_straight_draw_turn2 = True
                    break

        # Nullify if I have the nut straight
        if self.turned_nut_straight_turn1:
            turned_nut_straight_draw_turn1 = False
            turned_any_straight_draw_turn1 = False
        if self.turned_nut_straight_turn2:
            turned_nut_straight_draw_turn2 = False
            turned_any_straight_draw_turn2 = False

        return (turned_nut_straight_draw_turn1, turned_nut_straight_draw_turn2,
                turned_any_straight_draw_turn1, turned_any_straight_draw_turn2)

    def turned_two_inside_straight_draw_turn(self):
        """
        There's not too many ways to have inside straight draw:

        1) three gappers between two cards, and you have two inbetween them
        2) two gapper between two cards, and you have one of the inside one and one num higher than the higher of the two
        3) one gapper, and you have the card inbetween and one  higher card than the higher one

        Caveat:
        If two of AKQJ10 are on the board, and you have any two other ones -> inside straight draw

        For simplicity, let's only count it if no straights are completed, otherwise it gets complicated.

        10 7 -> 8 and J, 9 and J  // two gapper
        10 8 -> 9 and J, 9 and Q  // one gapper

        """
        inside_straight_draws_turn1 = 0
        inside_straight_draws_turn2 = 0

        if not self.did_straight_complete_on_turn1 and not self.did_board_pair_on_turn1:
            for indx in range(3):
                # iterate over first 3 nums
                
                if self.turn1_nums[indx] - self.turn1_nums[indx+1] == 4:  # three gapper
                    if sum(num in self.num_list for num in [self.turn1_nums[indx] -1, self.turn1_nums[indx] -2, self.turn1_nums[indx] -3]) >= 2:
                        inside_straight_draws_turn1 += 1
                if self.turn1_nums[indx] - self.turn1_nums[indx+1] == 3:  # two gapper
                    if any(num in self.num_list for num in [self.turn1_nums[indx] -1, self.turn1_nums[indx] -2]) and self.turn1_nums[indx] + 1 in self.num_list:
                        inside_straight_draws_turn1 += 1
                if self.turn1_nums[indx] - self.turn1_nums[indx+1] == 2:  # one gapper
                    if self.turn1_nums[indx] -1 in self.num_list and any(num in self.num_list for num in [self.turn1_nums[indx] + 1, self.turn1_nums[indx] + 2]):
                        inside_straight_draws_turn1 += 1
            # edge case AKQJ10
            top_five_num = [14, 13, 12, 11, 10]
            top_five_turn_and_top_five_num = set(num for num in self.turn1_nums if num in top_five_num)
            top_five_num_list_and_top_five_num = set(num for num in self.num_list if num in top_five_num)
            if len(top_five_turn_and_top_five_num) >= 2 and len(top_five_num_list_and_top_five_num) >= 2:
                if len(set(top_five_turn_and_top_five_num | top_five_num_list_and_top_five_num)) >= 4:
                    inside_straight_draws_turn1 += 1
        if not self.did_straight_complete_on_turn2 and not self.did_board_pair_on_turn2:
            for indx in range(3):
                # iterate over first 3 nums
                
                if self.turn2_nums[indx] - self.turn2_nums[indx+1] == 4:  # three gapper
                    if sum(num in self.num_list for num in [self.turn2_nums[indx] -1, self.turn2_nums[indx] -2, self.turn2_nums[indx] -3]) >= 2:
                        inside_straight_draws_turn2 += 1
                if self.turn2_nums[indx] - self.turn2_nums[indx+1] == 3:  # two gapper
                    if any(num in self.num_list for num in [self.turn2_nums[indx] -1, self.turn2_nums[indx] -2]) and self.turn2_nums[indx] + 1 in self.num_list:
                        inside_straight_draws_turn2 += 1
                if self.turn2_nums[indx] - self.turn2_nums[indx+1] == 2:  # one gapper
                    if self.turn2_nums[indx] -1 in self.num_list and any(num in self.num_list for num in [self.turn2_nums[indx] + 1, self.turn2_nums[indx] + 2]):
                        inside_straight_draws_turn2 += 1
            # edge case AKQJ10
            top_five_num = [14, 13, 12, 11, 10]
            top_five_turn_and_top_five_num = set(num for num in self.turn2_nums if num in top_five_num)
            top_five_num_list_and_top_five_num = set(num for num in self.num_list if num in top_five_num)
            if len(top_five_turn_and_top_five_num) >= 2 and len(top_five_num_list_and_top_five_num) >= 2:
                if len(set(top_five_turn_and_top_five_num | top_five_num_list_and_top_five_num)) >= 4:
                    inside_straight_draws_turn2 += 1
        return inside_straight_draws_turn1 >= 2, inside_straight_draws_turn2 >= 2

    def turned_two_straight_blockers_in_my_hand(self):
        """
        Inspiration is bot_run20_recent_scenario1

        Return True if I have two straight blockers in my hand.

        e.g. K 10 9 and I have Q Q.

        TODO: can also add one gapper like on flop.
        e.g. if 9 7 6, then 8 is the blocker.

        new_bot_run5 scenario6
        Also can be no gappers like 11 10 9, and two of the cards K K in my hand.

        TODO: replace the below by simply checking two_straight_completing_combis?
        """
        two_straight_blockers_turn1 = False
        two_straight_blockers_turn2 = False
        straight_blocker_card_in_my_hand_turn1 = None
        straight_blocker_card_in_my_hand_turn2 = None

        # 10 8 7 on flop, and I have two 9's in my hand
        if self.turn1_nums[0] - self.turn1_nums[1] == 3 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            if self.num_list.count(self.turn1_nums[0] - 1) >= 2:
                two_straight_blockers_turn1 = True
                straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[0] - 1
            elif self.num_list.count(self.turn1_nums[0] - 2) >= 2:
                two_straight_blockers_turn1 = True
                straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[0] - 2
        if self.turn2_nums[0] - self.turn2_nums[1] == 3 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            if self.num_list.count(self.turn2_nums[0] - 1) >= 2:
                two_straight_blockers_turn2 = True
                straight_blocker_card_in_my_hand_turn2 = self.turn1_nums[0] - 1
            elif self.num_list.count(self.turn2_nums[0] - 2) >= 2:
                two_straight_blockers_turn2 = True
                straight_blocker_card_in_my_hand_turn2 = self.turn1_nums[0] - 2

        # 11 10 9
        if self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            if self.num_list.count(self.turn1_nums[0] + 1) >= 2:
                two_straight_blockers_turn1 = True
                straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[0] + 1
            elif self.num_list.count(self.turn1_nums[0] + 2) >= 2:
                two_straight_blockers_turn1 = True
                straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[0] + 2
        if self.turn2_nums[0] - self.turn2_nums[1] == 1 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            if self.num_list.count(self.turn2_nums[0] + 1) >= 2:
                two_straight_blockers_turn2 = True
            elif self.num_list.count(self.turn2_nums[0] + 2) >= 2:
                two_straight_blockers_turn2 = True
                straight_blocker_card_in_my_hand_turn2 = self.turn2_nums[0] + 2

        # 10 7 6

        if self.turn1_nums[0] - self.turn1_nums[1] == 3 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            if self.num_list.count(self.turn1_nums[0] - 1) >= 2:
                two_straight_blockers_turn1 = True
                straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[0] - 1
            elif self.num_list.count(self.turn1_nums[0] - 2) >= 2:
                two_straight_blockers_turn1 = True
                straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[0] - 2
        if self.turn2_nums[0] - self.turn2_nums[1] == 3 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            if self.num_list.count(self.turn2_nums[0] - 1) >= 2:
                two_straight_blockers_turn2 = True
                straight_blocker_card_in_my_hand_turn2 = self.turn2_nums[0] - 1
            elif self.num_list.count(self.turn2_nums[0] - 2) >= 2:
                two_straight_blockers_turn2 = True
                straight_blocker_card_in_my_hand_turn2 = self.turn2_nums[0] - 2
        # same as above but with last three cards, condition is that the first two have to be far enough apart
        if self.turn1_nums[0] - self.turn1_nums[1] >= 4:
            if self.turn1_nums[1] - self.turn1_nums[2] == 3 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                if self.num_list.count(self.turn1_nums[1] - 1) >= 2:
                    two_straight_blockers_turn1 = True
                    straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[1] - 1
                elif self.num_list.count(self.turn1_nums[1] - 2) >= 2:
                    two_straight_blockers_turn1 = True
                    straight_blocker_card_in_my_hand_turn1 = self.turn1_nums[1] - 2
        if self.turn2_nums[0] - self.turn2_nums[1] >= 4:
            if self.turn2_nums[1] - self.turn2_nums[2] == 3 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                if self.num_list.count(self.turn2_nums[1] - 1) >= 2:
                    two_straight_blockers_turn2 = True
                    straight_blocker_card_in_my_hand_turn2 = self.turn2_nums[1] - 1
                elif self.num_list.count(self.turn2_nums[1] - 2) >= 2:
                    two_straight_blockers_turn2 = True
                    straight_blocker_card_in_my_hand_turn2 = self.turn2_nums[1] - 2

        return two_straight_blockers_turn1, two_straight_blockers_turn2, straight_blocker_card_in_my_hand_turn1, straight_blocker_card_in_my_hand_turn2

    def two_nut_straight_blockers_accounted_for(self):
        """ e.g. 10 9 7 2 on turn and 8 8 or J J accounted for between my hand and other turn."""
        two_nut_straight_blockers_accounted_for_turn1 = False
        two_nut_straight_blockers_accounted_for_turn2 = False
        if self.two_card_combi_completing_straight_on_turn1:
            two_nut_straight_blockers_accounted_for_turn1 = True if \
            (self.num_list.count(self.two_card_combi_completing_straight_on_turn1[0][0]) +
             self.turn2_nums.count(self.two_card_combi_completing_straight_on_turn1[0][0]) >= 2) or \
            (self.num_list.count(self.two_card_combi_completing_straight_on_turn1[0][1]) +
             self.turn2_nums.count(self.two_card_combi_completing_straight_on_turn1[0][1]) >= 2) else False

        if self.two_card_combi_completing_straight_on_turn2:
            two_nut_straight_blockers_accounted_for_turn2 = True if \
            (self.num_list.count(self.two_card_combi_completing_straight_on_turn2[0][0]) +
             self.turn1_nums.count(self.two_card_combi_completing_straight_on_turn2[0][0]) >= 2) or \
            (self.num_list.count(self.two_card_combi_completing_straight_on_turn2[0][1]) + self.turn1_nums.count(self.two_card_combi_completing_straight_on_turn2[0][1]) >= 2) else False

        return two_nut_straight_blockers_accounted_for_turn1, two_nut_straight_blockers_accounted_for_turn2

    def two_mixed_straight_blockers_accounted_for(self):
        """Difference to above function is that e.g. 10 9 7 2 on turn and 8 J accounted for between my hand and other turn
        whereas above function two of same num had to be accounted for, wereas here one 8 and one J between my hand and other turn will return True """
        two_mixed_straight_blockers_accounted_for_turn1 = False
        two_mixed_straight_blockers_accounted_for_turn2 = False
        if self.two_card_combi_completing_straight_on_turn1:
            count_blocker1 = self.num_list.count(self.two_card_combi_completing_straight_on_turn1[0][0]) + self.turn2_nums.count(self.two_card_combi_completing_straight_on_turn1[0][0])
            count_blocker2 = self.num_list.count(self.two_card_combi_completing_straight_on_turn1[0][1]) + self.turn2_nums.count(self.two_card_combi_completing_straight_on_turn1[0][1])
            if count_blocker1 + count_blocker2 >= 2:
                two_mixed_straight_blockers_accounted_for_turn1 = True

        if self.two_card_combi_completing_straight_on_turn2:
            count_blocker1 = self.num_list.count(self.two_card_combi_completing_straight_on_turn2[0][0]) + self.turn1_nums.count(self.two_card_combi_completing_straight_on_turn2[0][0])
            count_blocker2 = self.num_list.count(self.two_card_combi_completing_straight_on_turn2[0][1]) + self.turn1_nums.count(self.two_card_combi_completing_straight_on_turn2[0][1])
            if count_blocker1 + count_blocker2 >= 2:
                two_mixed_straight_blockers_accounted_for_turn2 = True

        return two_mixed_straight_blockers_accounted_for_turn1, two_mixed_straight_blockers_accounted_for_turn2

    def three_straight_blockers_accounted_for(self):
        three_straight_blockers_accounted_for_turn1 = False
        three_straight_blockers_accounted_for_turn2 = False

        if self.two_card_combi_completing_straight_on_turn1:
            if (self.num_list.count(self.two_card_combi_completing_straight_on_turn1[0][0]) + self.turn2_nums.count(self.two_card_combi_completing_straight_on_turn1[0][0]) >= 3) or \
                    (self.num_list.count(self.two_card_combi_completing_straight_on_turn1[0][1]) + self.turn2_nums.count(self.two_card_combi_completing_straight_on_turn1[0][1]) >= 3):
                three_straight_blockers_accounted_for_turn1 = True
        if self.two_card_combi_completing_straight_on_turn2:
            if (self.num_list.count(self.two_card_combi_completing_straight_on_turn2[0][0]) + self.turn1_nums.count(self.two_card_combi_completing_straight_on_turn2[0][0]) >= 3) or \
                    (self.num_list.count(self.two_card_combi_completing_straight_on_turn2[0][1]) + self.turn1_nums.count(self.two_card_combi_completing_straight_on_turn2[0][1]) >= 3):
                three_straight_blockers_accounted_for_turn2 = True
        return three_straight_blockers_accounted_for_turn1, three_straight_blockers_accounted_for_turn2

    def flush_completed_on_turn(self):
        """
        This function will return:
        1) if there is a flush completed on turn
        2) nut flush nums
        3) nut flush suit
        4) second nut flush nums
        5) second nut flush suit

        Previously I did not consider before what happens if the nut flush nums is on the other board,
        I am considering it now in the logic below.
        """
        suit_counter_turn1 = Counter(self.turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(self.turn2_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})

        is_flush_completed_turn1 = True if any(suit_counter_turn1[count] >= 3 for count in suit_counter_turn1) else False
        is_flush_completed_turn2 = True if any(suit_counter_turn2[count] >= 3 for count in suit_counter_turn2) else False
        nut_flush_nums_turn1 = None
        nut_flush_nums_turn2 = None
        nut_flush_suit_turn1 = None
        nut_flush_suit_turn2 = None
        second_nut_flush_nums_turn1 = None
        second_nut_flush_nums_turn2 = None

        if is_flush_completed_turn1:
            for suit in suit_counter_turn1:
                if suit_counter_turn1[suit] >= 3:
                    nut_flush_suit_turn1 = suit
            # Look for the nut flush nums - check on other board, as it could be there
            potential_nut_flush_nums_turn1 = 14
            for _ in range(14):
                if [potential_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn1 and \
                   [potential_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn2:
                    nut_flush_nums_turn1 = potential_nut_flush_nums_turn1
                    break
                else:
                    potential_nut_flush_nums_turn1 -= 1
            # look for second nut flush nums
            if potential_nut_flush_nums_turn1:
                potential_second_nut_flush_nums_turn1 = potential_nut_flush_nums_turn1 - 1
                for _ in range(14):
                    if [potential_second_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn1 and \
                       [potential_second_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn2:
                        second_nut_flush_nums_turn1 = potential_second_nut_flush_nums_turn1
                        break
                    else:
                        potential_second_nut_flush_nums_turn1 -= 1

        if is_flush_completed_turn2:
            for suit in suit_counter_turn2:
                if suit_counter_turn2[suit] >= 3:
                    nut_flush_suit_turn2 = suit
            # Look for the nut flush nums - check on other board, as it could be there
            potential_nut_flush_nums_turn2 = 14
            for _ in range(14):
                if [potential_nut_flush_nums_turn2, nut_flush_suit_turn2] not in self.turn1 and \
                   [potential_nut_flush_nums_turn2, nut_flush_suit_turn2] not in self.turn2:
                    nut_flush_nums_turn2 = potential_nut_flush_nums_turn2
                    break
                else:
                    potential_nut_flush_nums_turn2 -= 1

            # look for second nut flush nums
            if potential_nut_flush_nums_turn2:
                potential_second_nut_flush_nums_turn2 = potential_nut_flush_nums_turn2 - 1
                for _ in range(14):
                    if [potential_second_nut_flush_nums_turn2, nut_flush_suit_turn2] not in self.turn1 and \
                       [potential_second_nut_flush_nums_turn2, nut_flush_suit_turn2] not in self.turn2:
                        second_nut_flush_nums_turn2 = potential_second_nut_flush_nums_turn2
                        break
                    else:
                        potential_second_nut_flush_nums_turn2 -= 1

        # Nullify if board is paired
        if self.did_board_pair_on_turn1:
            is_flush_completed_turn1, nut_flush_nums_turn1, nut_flush_suit_turn1, second_nut_flush_nums_turn1 = False, None, None, None
        if self.did_board_pair_on_turn2:
            is_flush_completed_turn2, nut_flush_nums_turn2, nut_flush_suit_turn2, second_nut_flush_nums_turn2 = False, None, None, None

        return is_flush_completed_turn1, nut_flush_nums_turn1, nut_flush_suit_turn1, is_flush_completed_turn2, \
               nut_flush_nums_turn2, nut_flush_suit_turn2, second_nut_flush_nums_turn1, second_nut_flush_nums_turn2

    def flush_completed_paired_turn(self):
        suit_counter_turn1 = Counter(self.turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(self.turn2_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        flush_completed_paired_turn1 = True if self.did_board_pair_on_turn1 and any(suit_counter_turn1[suit] >= 3 for suit in suit_counter_turn1) else False
        flush_completed_paired_turn2 = True if self.did_board_pair_on_turn1 and any(suit_counter_turn2[suit] >= 3 for suit in suit_counter_turn2) else False
        flush_suit_turn1 = [suit for suit in suit_counter_turn1 if suit_counter_turn1[suit] >= 3]
        flush_suit_turn2 = [suit for suit in suit_counter_turn2 if suit_counter_turn2[suit] >= 3]
        turned_flush_on_board_paired_turn1 = True if flush_suit_turn1 and self.suit_list.count(flush_suit_turn1[0]) >= 2 else False
        turned_flush_on_board_paired_turn2 = True if flush_suit_turn2 and self.suit_list.count(flush_suit_turn2[0]) >= 2 else False
        return flush_completed_paired_turn1, flush_completed_paired_turn2, turned_flush_on_board_paired_turn1, turned_flush_on_board_paired_turn2

    def flush_completed_seven_flush_cards_accounted_for_gen(self):
        """Simply if seven flush cards are accounted for between two turns and my hand, and flush is completed"""
        flush_completed_seven_flush_cards_accounted_for_turn1 = False
        flush_completed_seven_flush_cards_accounted_for_turn2 = False
        if self.suit_list.count(self.nut_flush_suit_turn1) + self.turn1_suit.count(self.nut_flush_suit_turn1) + self.turn2_suit.count(self.nut_flush_suit_turn1) >= 7:
            flush_completed_seven_flush_cards_accounted_for_turn1 = True
        if self.suit_list.count(self.nut_flush_suit_turn2) + self.turn1_suit.count(self.nut_flush_suit_turn2) + self.turn2_suit.count(self.nut_flush_suit_turn2) >= 7:
            flush_completed_seven_flush_cards_accounted_for_turn2 = True

        return flush_completed_seven_flush_cards_accounted_for_turn1, flush_completed_seven_flush_cards_accounted_for_turn2

    def straight_completed_paired_turn(self):
        straight_completed_paired_turn1 = False
        straight_completed_paired_turn2 = False
        nut_straight_completed_paired_turn1 = False
        nut_straight_completed_paired_turn2 = False
        if self.did_board_pair_on_turn1 and self.two_card_combi_completing_straight_board_paired_turn1:
            if all(num in self.num_list for num in self.two_card_combi_completing_straight_board_paired_turn1[0]):
                nut_straight_completed_paired_turn1 = True
            if any(all(num in self.num_list for num in pair) for pair in self.two_card_combi_completing_straight_board_paired_turn1):
                straight_completed_paired_turn1 = True
        if self.did_board_pair_on_turn2 and self.two_card_combi_completing_straight_board_paired_turn2:
            if all(num in self.num_list for num in self.two_card_combi_completing_straight_board_paired_turn2[0]):
                nut_straight_completed_paired_turn2 = True
            if any(all(num in self.num_list for num in pair) for pair in self.two_card_combi_completing_straight_board_paired_turn2):
                straight_completed_paired_turn2 = True

        # Nullify is flush completed on paired board
        # TODO: I think okay not to nullify? If I do want to can nullify with flush_completed_paired_turn

        return (straight_completed_paired_turn1, straight_completed_paired_turn2,
                nut_straight_completed_paired_turn1, nut_straight_completed_paired_turn2)

    def turned_nut_flush_above_ten_turn(self):
        turned_nut_flush_above_ten_turn1 = False
        turned_nut_flush_above_ten_turn2 = False
        num_of_my_flush_turn1 = 0
        num_of_my_flush_turn2 = 0
        if self.did_flush_completed_on_turn1 and self.nut_flush_suit_turn1 in self.suit_list:
            num_of_my_flush_turn1 = self.num_list[self.suit_list.index(self.nut_flush_suit_turn1)]
        if self.did_flush_completed_on_turn2 and self.nut_flush_suit_turn2 in self.suit_list:
            num_of_my_flush_turn2 = self.num_list[self.suit_list.index(self.nut_flush_suit_turn2)]
        if num_of_my_flush_turn1 >= 10:
            turned_nut_flush_above_ten_turn1 = True
        if num_of_my_flush_turn2 >= 10:
            turned_nut_flush_above_ten_turn2 = True

        return turned_nut_flush_above_ten_turn1, turned_nut_flush_above_ten_turn2

    def turned_double_flush_draw_on_turn(self):
        turned_double_flush_draw_turn1 = False
        turned_double_flush_draw_turn2 = False
        suit_counter_turn1 = Counter(self.turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(self.turn2_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})

        if all(suit_count == 2 for suit_count in suit_counter_turn1.values()):
            if all(self.suit_list.count(suit_count) >= 2 for suit_count in suit_counter_turn1):
                turned_double_flush_draw_turn1 = True
        if all(suit_count == 2 for suit_count in suit_counter_turn2.values()):
            if all(self.suit_list.count(suit_count) >= 2 for suit_count in suit_counter_turn2):
                turned_double_flush_draw_turn2 = True
        return turned_double_flush_draw_turn1, turned_double_flush_draw_turn2

    def turned_flush_draw_above_ten_turn(self):
        """
        list_of_nut_flush_draw_num_suit_on_turn1 = [[14, 'S'], [13, 'C']]
        """
        turned_nut_flush_above_ten_turn1 = False
        turned_nut_flush_above_ten_turn2 = False
        # turn1
        if self.turned_some_flush_draw_on_turn1:
            if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 1 and self.list_of_nut_flush_draw_num_suit_on_turn1[0][1] in self.suit_list:
                if self.num_list[self.suit_list.index(self.list_of_nut_flush_draw_num_suit_on_turn1[0][1])] >= 10:
                    turned_nut_flush_above_ten_turn1 = True
            if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 2 and self.list_of_nut_flush_draw_num_suit_on_turn1[1][1] in self.suit_list:
                if self.num_list[self.suit_list.index(self.list_of_nut_flush_draw_num_suit_on_turn1[1][1])] >= 10:
                    turned_nut_flush_above_ten_turn1 = True
        # turn2
        if self.turned_some_flush_draw_on_turn2:
            if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 1 and self.list_of_nut_flush_draw_num_suit_on_turn2[0][1] in self.suit_list:
                if self.num_list[self.suit_list.index(self.list_of_nut_flush_draw_num_suit_on_turn2[0][1])] >= 10:
                    turned_nut_flush_above_ten_turn2 = True
            if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 2 and self.list_of_nut_flush_draw_num_suit_on_turn2[1][1] in self.suit_list:
                if self.num_list[self.suit_list.index(self.list_of_nut_flush_draw_num_suit_on_turn2[1][1])] >= 10:
                    turned_nut_flush_above_ten_turn2 = True
        return turned_nut_flush_above_ten_turn1, turned_nut_flush_above_ten_turn2

    def any_straight_completed_on_turn(self):
        """
        This function will return:
        1) If there is a made straight on the turn
        2) A list of two card combis that complete the straight

        10 9 6
        10 9 7
        10 9 8

        10 8 7
        10 8 6

        10 7 6

        self.turn1 looks like [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C']]
        """
        did_straight_complete_on_turn1 = False
        did_straight_complete_on_turn2 = False
        two_card_straight_completing_combis_turn1 = []
        two_card_straight_completing_combis_turn2 = []
        two_card_straight_completing_combis_turn = []

        if 14 in self.turn1_nums:
            self.turn1_nums.append(1)
        if 14 in self.turn2_nums:
            self.turn2_nums.append(1)

        # Work out if there is a straight completed on either turns - dw about board paired, I nullify below
        if (self.turn1_nums[0] - self.turn1_nums[2] <= 4) or (self.turn1_nums[1] - self.turn1_nums[3] <= 4):
            did_straight_complete_on_turn1 = True
        if len(self.turn1_nums) == 5:  # if 14 on turn I add a 1 to turn_nums
            if self.turn1_nums[2] - self.turn1_nums[4] <= 4:
                did_straight_complete_on_turn1 = True
        if (self.turn2_nums[0] - self.turn2_nums[2] <= 4) or (self.turn2_nums[1] - self.turn2_nums[3] <= 4):
            did_straight_complete_on_turn2 = True
        if len(self.turn2_nums) == 5:  # if 14 on turn I add a 1 to turn_nums
            if self.turn2_nums[2] - self.turn2_nums[4] <= 4:
                did_straight_complete_on_turn2 = True

        # Work out all the 2 card combis that complete the straight
        for turn_nums in [self.turn1_nums, self.turn2_nums]:
            # Below rng calc is for when I add '1' to turn1_nums when there is a 14 on the turn!
            rng = 2
            if turn_nums == self.turn1_nums and len(self.turn1_nums) == 5:
                rng = 3
            if turn_nums == self.turn2_nums and len(self.turn2_nums) == 5:
                rng = 3
            for num in range(rng):
                if turn_nums[num] - turn_nums[num+1] == 1 and turn_nums[num+1] - turn_nums[num+2] == 3:  # 10 9 6
                    two_card_straight_completing_combis_turn.append([turn_nums[num+1]-1, turn_nums[num+1]-2])
                if turn_nums[num] - turn_nums[num+1] == 1 and turn_nums[num+1] - turn_nums[num+2] == 2:  # 10 9 7
                    two_card_straight_completing_combis_turn.append([turn_nums[num]+1, turn_nums[num+1]-1])
                    two_card_straight_completing_combis_turn.append([turn_nums[num+1]-1, turn_nums[num+2]-1])
                if turn_nums[num] - turn_nums[num+1] == 1 and turn_nums[num+1] - turn_nums[num+2] == 1:  # 10 9 8
                    two_card_straight_completing_combis_turn.append([turn_nums[num]+2, turn_nums[num]+1])
                    two_card_straight_completing_combis_turn.append([turn_nums[num]+1, turn_nums[num+2]-1])
                    two_card_straight_completing_combis_turn.append([turn_nums[num+2]-1, turn_nums[num+2]-2])
                if turn_nums[num] - turn_nums[num+1] == 2 and turn_nums[num+1] - turn_nums[num+2] == 1:  # 10 8 7
                    two_card_straight_completing_combis_turn.append([turn_nums[num]+1, turn_nums[num]-1])
                    two_card_straight_completing_combis_turn.append([turn_nums[num]-1, turn_nums[num+2]-1])
                if turn_nums[num] - turn_nums[num+1] == 2 and turn_nums[num+1] - turn_nums[num+2] == 2:  # 10 8 6
                    two_card_straight_completing_combis_turn.append([turn_nums[num]-1, turn_nums[num+1]-1])
                
                if turn_nums[num] - turn_nums[num+1] == 3 and turn_nums[num+1] - turn_nums[num+2] == 1:  # 10 7 6
                    two_card_straight_completing_combis_turn.append([turn_nums[num]-1, turn_nums[num]-2])

            if turn_nums == self.turn1_nums:
                two_card_straight_completing_combis_turn1 = two_card_straight_completing_combis_turn[:]
                two_card_straight_completing_combis_turn = []
            else:
                two_card_straight_completing_combis_turn2 = two_card_straight_completing_combis_turn

        # bot_run60_scenario3
        # if there are 4 cards with one gap between them, then any card with the gap card makes a straight
        # e.g. if 8 6 5 4 on turn and I have any of 8 7, 7 6, 7 5, 7 4
        if len(set(self.turn1_nums)) == 4 and self.turn1_nums[0] - self.turn1_nums[3] == 4:
            gap_card_turn1 = [num for num in range(self.turn1_nums[3], self.turn1_nums[0] + 1) if
                              num not in self.turn1_nums][0]
            two_card_straight_completing_combis_turn1.append([self.turn1_nums[0], gap_card_turn1])
            two_card_straight_completing_combis_turn1.append([self.turn1_nums[1], gap_card_turn1])
            two_card_straight_completing_combis_turn1.append([self.turn1_nums[2], gap_card_turn1])
            two_card_straight_completing_combis_turn1.append([self.turn1_nums[3], gap_card_turn1])
        # same as above but for turn2
        if len(set(self.turn2_nums)) == 4 and self.turn2_nums[0] - self.turn2_nums[3] == 4:
            gap_card_turn1 = [num for num in range(self.turn2_nums[3], self.turn2_nums[0] + 1) if
                              num not in self.turn2_nums][0]
            two_card_straight_completing_combis_turn2.append([self.turn2_nums[0], gap_card_turn1])
            two_card_straight_completing_combis_turn2.append([self.turn2_nums[1], gap_card_turn1])
            two_card_straight_completing_combis_turn2.append([self.turn2_nums[2], gap_card_turn1])
            two_card_straight_completing_combis_turn2.append([self.turn2_nums[3], gap_card_turn1])

        # I reference two_card_straight_completing_combis_turn1[0] in some places, so remove anything that is higher than 14
        final_two_card_straight_completing_combis_turn1 = [combi for combi in two_card_straight_completing_combis_turn1 if not any(card > 14 for card in combi)]
        final_two_card_straight_completing_combis_turn2 = [combi for combi in two_card_straight_completing_combis_turn2 if not any(card > 14 for card in combi)]

        # Remove dupes
        two_card_straight_completing_combis_turn1 = []
        two_card_straight_completing_combis_turn2 = []
        for combi in final_two_card_straight_completing_combis_turn1:
            if combi not in two_card_straight_completing_combis_turn1:
                two_card_straight_completing_combis_turn1.append(combi)
        for combi in final_two_card_straight_completing_combis_turn2:
            if combi not in two_card_straight_completing_combis_turn2:
                two_card_straight_completing_combis_turn2.append(combi)
        two_card_straight_completing_combis_turn1 = sorted(two_card_straight_completing_combis_turn1, reverse=True)
        two_card_straight_completing_combis_turn2 = sorted(two_card_straight_completing_combis_turn2, reverse=True)

        # to help with other scenarios
        two_card_straight_completing_combis_board_paired_turn1 = two_card_straight_completing_combis_turn1
        two_card_straight_completing_combis_board_paired_turn2 = two_card_straight_completing_combis_turn2
        # N.B. added from new_bot_run20_scenario scenario8; if the board pairs on the turn, the above
        # won't calculate the straight correctly; as per this scenario, so use two_card_combis_that_complete_the_straight_on_flop1
        # this calculates it correctly
        if not two_card_straight_completing_combis_board_paired_turn1:
            if self.AMHOF.two_card_combis_that_complete_the_straight_on_flop1:
                two_card_straight_completing_combis_board_paired_turn1 = self.AMHOF.two_card_combis_that_complete_the_straight_on_flop1
        if not two_card_straight_completing_combis_board_paired_turn2:
            if self.AMHOF.two_card_combis_that_complete_the_straight_on_flop2:
                two_card_straight_completing_combis_board_paired_turn2 = self.AMHOF.two_card_combis_that_complete_the_straight_on_flop2

        # Nullification
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            did_straight_complete_on_turn1 = False
            two_card_straight_completing_combis_turn1 = []
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            did_straight_complete_on_turn2 = False
            two_card_straight_completing_combis_turn2 = []

        if 14 in self.turn1_nums:
            self.turn1_nums.remove(1)
        if 14 in self.turn2_nums:
            self.turn2_nums.remove(1)

        # replace all 1's with 14's
        two_card_straight_completing_combis_turn1 = [
            [14 if x == 1 else x for x in combi]
            for combi in two_card_straight_completing_combis_turn1
        ]
        two_card_straight_completing_combis_turn2 = [
            [14 if x == 1 else x for x in combi]
            for combi in two_card_straight_completing_combis_turn2
        ]
        return (did_straight_complete_on_turn1, two_card_straight_completing_combis_turn1,
                did_straight_complete_on_turn2, two_card_straight_completing_combis_turn2,
                two_card_straight_completing_combis_board_paired_turn1, two_card_straight_completing_combis_board_paired_turn2)

    def A2345_straight_completed_on_turn(self):
        """
        Simply returns if A2345 straight is completed on turn.
        """
        A2345_straight_completed_on_turn1 = True if len(set(self.turn1_nums))==4 and sum(num for num in self.turn1_nums if num in [14, 2, 3, 4, 5]) >= 3 else False
        A2345_straight_completed_on_turn2 = True if len(set(self.turn2_nums))==4 and sum(num for num in self.turn1_nums if num in [14, 2, 3, 4, 5]) >= 3 else False
        return A2345_straight_completed_on_turn1, A2345_straight_completed_on_turn2

    def open_or_closed_straight_turn(self):
        """
        Simply returns if completed straight is open or closed.

        Closed examples:
        6 5 4 ; no gapper
        6 3 2 ; two gaps on top
        6 4 2 ; one gap between each
        6 4 3 ; one gap between top two

        Open examples:
        7 6 3 ; two gaps on the bottom

        N.B. if two straights completed, I will consider only the higher of the two straights of course.
        """
        open_or_closed_straight_turn1 = None
        open_or_closed_straight_turn2 = None
        # first three cards turn1
        if self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            open_or_closed_straight_turn1 = 'C'
        if self.turn1_nums[0] - self.turn1_nums[1] == 3 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            open_or_closed_straight_turn1 = 'C'
        if self.turn1_nums[0] - self.turn1_nums[1] == 2 and self.turn1_nums[1] - self.turn1_nums[2] == 2:
            open_or_closed_straight_turn1 = 'C'
        if self.turn1_nums[0] - self.turn1_nums[1] == 2 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            open_or_closed_straight_turn1 = 'C'
        if self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 3:  # 10 9 6
            open_or_closed_straight_turn1 = 'O'
        if self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 2:  # 10 9 7
            open_or_closed_straight_turn1 = 'O'
        if not open_or_closed_straight_turn1 and self.turn1_nums[0] - self.turn1_nums[1] >= 4:
            # second three cards turn1
            if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 3 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 2 and self.turn1_nums[2] - self.turn1_nums[3] == 2:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 2 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 3:  # 10 9 6
                open_or_closed_straight_turn1 = 'O'
            if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 2:  # 10 9 7
                open_or_closed_straight_turn1 = 'O'
        # second three cards if first one is far away, e.g. 12 6 3 2 or 11 5 4 2
        # let's say 4 spaces away, so for 11 5 4 2, then 9 in this case, because 8 completes 6 7
        if self.turn1_nums[0] - self.turn1_nums[1] >= 4:
            if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 3 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 2 and self.turn1_nums[2] - self.turn1_nums[3] == 2:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 2 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 3:
                open_or_closed_straight_turn1 = 'O'

        if not open_or_closed_straight_turn1:
            # special case for A 2 3 4 5 straight!
            # Adding A 2 4 (with 4th card at least 4 gaps away from the 4)
            if self.turn1_nums[0] == 14 and self.turn1_nums[1] - self.turn1_nums[2] >= 4 and self.turn1_nums[2] == 4 and self.turn1_nums[3] == 2:
                open_or_closed_straight_turn1 = 'C'

        # same as above but for turn2
        if self.turn2_nums[0] - self.turn2_nums[1] == 1 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            open_or_closed_straight_turn2 = 'C'
        if self.turn2_nums[0] - self.turn2_nums[1] == 3 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            open_or_closed_straight_turn2 = 'C'
        if self.turn2_nums[0] - self.turn2_nums[1] == 2 and self.turn2_nums[1] - self.turn2_nums[2] == 2:
            open_or_closed_straight_turn2 = 'C'
        if self.turn2_nums[0] - self.turn2_nums[1] == 2 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            open_or_closed_straight_turn2 = 'C'
        if self.turn2_nums[0] - self.turn2_nums[1] == 1 and self.turn2_nums[1] - self.turn2_nums[2] == 3:  # 10 9 6
            open_or_closed_straight_turn2 = 'O'
        if not open_or_closed_straight_turn2 and self.turn2_nums[0] - self.turn2_nums[1] >= 4:
            # second three cards turn1
            if self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                open_or_closed_straight_turn2 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 3 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                open_or_closed_straight_turn2 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 2 and self.turn2_nums[2] - self.turn2_nums[3] == 2:
                open_or_closed_straight_turn2 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 2 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                open_or_closed_straight_turn2 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 3:  # 10 9 6
                open_or_closed_straight_turn2 = 'O'
        if self.turn2_nums[0] - self.turn2_nums[1] >= 4:
            if self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 3 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 2 and self.turn2_nums[2] - self.turn2_nums[3] == 2:
                open_or_closed_straight_turn1 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 2 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                open_or_closed_straight_turn1 = 'C'
            if self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 3:
                open_or_closed_straight_turn2 = 'O'
        if not open_or_closed_straight_turn2:
            # special case for A 2 3 4 5 straight!
            # Adding A 2 4 (with 4th card at least 4 gaps away from the 4)
            if self.turn2_nums[0] == 14 and self.turn2_nums[1] - self.turn2_nums[2] >= 4 and self.turn2_nums[2] == 4 and self.turn2_nums[3] == 2:
                open_or_closed_straight_turn2 = 'C'

        # Special case if straight completed is AKQJ10; then closed by default, but with above will be open
        if len(set(num for num in self.turn1_nums if num >= 10)) >= 3:
            open_or_closed_straight_turn1 = 'C'
        if len(set(num for num in self.turn2_nums if num >= 10)) >= 3:
            open_or_closed_straight_turn2 = 'C'

        return open_or_closed_straight_turn1, open_or_closed_straight_turn2


    def two_cards_completing_AKQJ10_straight_turn(self):
        """Returns all two card combinations that make the nut straight AKQJ10.

        If you think about it, if board is not paired, then the first 3 cards
        on the turn MUST make up the AKQJ10 straight if there is one.
        So just return the remaining two cards that is not in the trio
        """
        two_cards_completing_AKQJ10_straight_turn1 = []
        two_cards_completing_AKQJ10_straight_turn2 = []
        AKQJ10_nums_turn1 = [14, 13, 12, 11, 10]
        AKQJ10_nums_turn2 = [14, 13, 12, 11, 10]
        turn1_nums_set_ten_above = list(set(num for num in self.turn1_nums if num >= 10))
        turn2_nums_set_ten_above = list(set(num for num in self.turn2_nums if num >= 10))
        turn1_nums_AKQJ10_count = len([num for num in turn1_nums_set_ten_above if num in AKQJ10_nums_turn1])
        turn2_nums_AKQJ10_count = len([num for num in turn2_nums_set_ten_above if num in AKQJ10_nums_turn2])

        if turn1_nums_AKQJ10_count == 3:
            two_cards_completing_AKQJ10_straight_turn1 = [[num for num in AKQJ10_nums_turn1 if num not in turn1_nums_set_ten_above]]
        if turn2_nums_AKQJ10_count == 3:
            two_cards_completing_AKQJ10_straight_turn2 = [[num for num in AKQJ10_nums_turn2 if num not in turn2_nums_set_ten_above]]
        if turn1_nums_AKQJ10_count == 4:
            gap_num = [num for num in AKQJ10_nums_turn1 if num not in turn1_nums_set_ten_above][0]
            for num in turn1_nums_set_ten_above:
                two_cards_completing_AKQJ10_straight_turn1.append([gap_num, num])
        if turn2_nums_AKQJ10_count == 4:
            gap_num = [num for num in AKQJ10_nums_turn2 if num not in turn2_nums_set_ten_above][0]
            for num in turn2_nums_set_ten_above:
                two_cards_completing_AKQJ10_straight_turn2.append([gap_num, num])
        return two_cards_completing_AKQJ10_straight_turn1, two_cards_completing_AKQJ10_straight_turn2

    def not_obvious_straight_completed_on_turn(self, AMHOF):
        """
        (SCENARIO 1)
        If 9 7 4 on flop, and 8 on turn; it does complete the nut wrap, but the obvious straight 8 10 and 8 6 missed.

        (SCENARIO 2) - bot_run83 scenario1
        13 5 3 on the flop, and 6 hit on the turn

        # TODO: DEFINITELY WORTH CHECKING THAT THE STRAIGHTS ON THE RIVER ARE NOTTTT THE SAME BECAUSE IT COULD BE DISASTER THEN.

        (SCENARIO 3) - bot_run20_recent scenario1
        A Q 2 on flop, then J on turn.

        I would say, and AKQJ10 where there is an Ace and another card on the flop, and turn completed the straight.
        TODO: come back to see if this works in scenarios.

        (SCENARIO 4) - old_bot_run5_scenario5;
        K J 8 on the flop, and 7 on the turn;
        Non-obvious because first two cards make up a straight draw that the turn DOES NOT complete.
        i.e. someone must've been drawing to a dominated straight.

        (SCENARIO 5) - snips_scenario4;
        11 6 5 on flop and then 7 hit on turn
        """
        not_obvious_straight_completed_on_turn1 = False
        not_obvious_straight_completed_on_turn2 = False
        # SCENARIO 1
        # river1
        if AMHOF.flop1_nums[0] - AMHOF.flop1_nums[1] == 2 and AMHOF.flop1_nums[1] - AMHOF.flop1_nums[2] >= 3:
            if self.turn1_nums[1] == AMHOF.flop1_nums[0] - 1:
                not_obvious_straight_completed_on_turn1 = True
        # river2
        if AMHOF.flop2_nums[0] - AMHOF.flop2_nums[1] == 2 and AMHOF.flop2_nums[1] - AMHOF.flop2_nums[2] >= 3:
            if self.turn2_nums[1] == AMHOF.flop2_nums[0] - 1:
                not_obvious_straight_completed_on_turn2 = True

        # SCENARIO 2
        # river1
        if AMHOF.flop1_nums[0] - AMHOF.flop1_nums[1] >= 3 and AMHOF.flop1_nums[1] - AMHOF.flop1_nums[2] == 2:
            if self.turn1_nums[1] == AMHOF.flop1_nums[1] + 1:
                not_obvious_straight_completed_on_turn1 = True
        # river2
        if AMHOF.flop2_nums[0] - AMHOF.flop2_nums[1] >= 3 and AMHOF.flop2_nums[1] - AMHOF.flop2_nums[2] == 2:
            if self.turn2_nums[1] == AMHOF.flop2_nums[1] + 1:
                not_obvious_straight_completed_on_turn2 = True

        # SCENARIO 3
        if AMHOF.flop1_nums[0] == 14 and any(num >= 10 for num in AMHOF.flop1_nums if num != 14) and any(num < 10 for num in AMHOF.flop1_nums):
            if sum(num >= 10 for num in self.turn1_nums) == 3:
                not_obvious_straight_completed_on_turn1 = True
        if AMHOF.flop2_nums[0] == 14 and any(num >= 10 for num in AMHOF.flop2_nums if num != 14) and any(num < 10 for num in AMHOF.flop2_nums):
            if sum(num >= 10 for num in self.turn2_nums) == 3:
                not_obvious_straight_completed_on_turn2 = True

        # SCENARIO 4
        # turn1
        if self.turn1_nums[0] - self.turn1_nums[1] == 2 and self.turn1_nums[1] - self.turn1_nums[2] == 3:
            if self.turn1_nums[3] == self.turn1_nums[2] - 1:
                not_obvious_straight_completed_on_turn1 = True
        # turn2
        if self.turn2_nums[0] - self.turn2_nums[1] == 2 and self.turn2_nums[1] - self.turn2_nums[2] == 3:
            if self.turn2_nums[3] == self.turn2_nums[2] - 1:
                not_obvious_straight_completed_on_turn2 = True

        # SCENARIO 5 - in snips two the straight was between the last 3 cards, so I'll cover first 3 and last 3,
        # whereas above SCENARIOS only first 3 cards covered.
        # last 3 nums straight completed
        if self.turn1_nums[0] - self.turn1_nums[1] >= 4:
            if self.turn1_nums[1] - self.turn1_nums[2] == 1 and self.turn1_nums[2] - self.turn1_nums[3] == 1:
                if self.turn1_nums[3] in AMHOF.flop1_nums and self.turn1_nums[2] in AMHOF.flop1_nums and self.turn1_nums[1] not in AMHOF.flop1_nums:
                    not_obvious_straight_completed_on_turn1 = True
        if self.turn2_nums[0] - self.turn2_nums[1] >= 4:
            if self.turn2_nums[1] - self.turn2_nums[2] == 1 and self.turn2_nums[2] - self.turn2_nums[3] == 1:
                if self.turn2_nums[3] in AMHOF.flop2_nums and self.turn2_nums[2] in AMHOF.flop2_nums and self.turn2_nums[1] not in AMHOF.flop2_nums:
                    not_obvious_straight_completed_on_turn2 = True
        # SCENARIO 5
        # first 3 nums straight completed
        if self.turn1_nums[0] - self.turn1_nums[1] == 1 and self.turn1_nums[1] - self.turn1_nums[2] == 1:
            if self.turn1_nums[1] in AMHOF.flop1_nums and self.turn1_nums[2] in AMHOF.flop1_nums and self.turn1_nums[0] not in AMHOF.flop1_nums:
                not_obvious_straight_completed_on_turn1 = True
        if self.turn2_nums[0] - self.turn2_nums[1] == 1 and self.turn2_nums[1] - self.turn2_nums[2] == 1:
            if self.turn2_nums[1] in AMHOF.flop2_nums and self.turn2_nums[2] in AMHOF.flop2_nums and self.turn2_nums[0] not in AMHOF.flop2_nums:
                not_obvious_straight_completed_on_turn2 = True

        return not_obvious_straight_completed_on_turn1, not_obvious_straight_completed_on_turn2

    def any_flush_draw_on_turn(self):
        """
        This function will return two things;:
        1) If there is a flush draw available on the turn
        2) [The nut flush draw num, The nut flush draw suit]
        N.B. 2) is a list of nut flush num,suit ; because there could be up to two flush draws on the turn!
        i.e. it is a list holding lists of 2 items.

        I did not consider if the nut flush nums is on the other board before, but now it is in the logic below.
        """

        suit_counter_turn1 = Counter(self.turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(self.turn2_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})

        is_any_flush_draw_on_turn1 = True if any(suit_counter_turn1[count] == 2 for count in suit_counter_turn1) else False
        is_any_flush_draw_on_turn2 = True if any(suit_counter_turn2[count] == 2 for count in suit_counter_turn2) else False

        list_of_nut_flush_draw_num_suit_on_turn1 = []
        list_of_nut_flush_draw_num_suit_on_turn2 = []

        # Collect all the flush draw suits (can be at most 2)
        list_of_flush_draw_suit_turn1 = []  # can be at most two items in this list
        for suit in suit_counter_turn1:
            if suit_counter_turn1.get(suit) == 2:
                list_of_flush_draw_suit_turn1.append(suit)
        if list_of_flush_draw_suit_turn1:
            for suit in list_of_flush_draw_suit_turn1:
                nut_flush_suit_turn1 = suit
                # look for nut flush nums
                potential_nut_flush_nums = 14
                for _ in range(14):
                    # looking for the nut flush nums
                    if [potential_nut_flush_nums, nut_flush_suit_turn1] not in self.turn1 and \
                       [potential_nut_flush_nums, nut_flush_suit_turn1] not in self.turn2:
                        list_of_nut_flush_draw_num_suit_on_turn1.append([potential_nut_flush_nums, nut_flush_suit_turn1])
                        break
                    else:
                        potential_nut_flush_nums -= 1

        list_of_flush_draw_suit_turn2 = []  # can be at most two items in this list
        for suit in suit_counter_turn2:
            if suit_counter_turn2.get(suit) == 2:
                list_of_flush_draw_suit_turn2.append(suit)
        if list_of_flush_draw_suit_turn2:
            for suit in list_of_flush_draw_suit_turn2:
                nut_flush_suit_turn2 = suit
                # look for nut flush nums
                potential_nut_flush_nums = 14
                for _ in range(14):
                    if [potential_nut_flush_nums, nut_flush_suit_turn2] not in self.turn1 and \
                       [potential_nut_flush_nums, nut_flush_suit_turn2] not in self.turn2:
                        list_of_nut_flush_draw_num_suit_on_turn2.append([potential_nut_flush_nums, nut_flush_suit_turn2])
                        break
                    else:
                        potential_nut_flush_nums -= 1

        # Nullify if board paired
        if self.board_pair_top_card_turn1:
            is_any_flush_draw_on_turn1 = False
            list_of_nut_flush_draw_num_suit_on_turn1 = []
        if self.board_pair_top_card_turn2:
            is_any_flush_draw_on_turn2 = False
            list_of_nut_flush_draw_num_suit_on_turn2 = []

        return (is_any_flush_draw_on_turn1, list_of_nut_flush_draw_num_suit_on_turn1,
                is_any_flush_draw_on_turn2, list_of_nut_flush_draw_num_suit_on_turn2)


    def any_wrap_draw_on_turn(self):
        """
        This function returns
        1) if there is a wrap draw possible on the turn
        2) A lit of all 3 card wrap combinations

        If a straight is completed, just like wrap calculation on flop I will remove some combis.
        And only leave the nutted ones in.

        Also, note that I think in some cases we go over 14, and some go under 1.
        Initially I thought this is okay, but IT IS NOT!!!
        Because in other functions I reference three_card_wrap_combis_on_turn[0] to be the nut wrap for example.
        So remove any that are not real, i.e. that go above 15.
        """
        both_turn_nums = [self.turn1_nums, self.turn2_nums]
        three_card_wrap_combis_on_turn = []
        three_card_wrap_combis_on_turn1 = []
        three_card_wrap_combis_on_turn2 = []
        for turn_nums in both_turn_nums:
            for indx in range(len(turn_nums) - 1):
                if turn_nums[indx] - turn_nums[indx + 1] == 1:  # 8 7
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] + 3, turn_nums[indx] + 2, turn_nums[indx] + 1])
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] + 2, turn_nums[indx] + 1, turn_nums[indx + 1] - 1])
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] + 1, turn_nums[indx + 1] - 1, turn_nums[indx + 1] - 2])
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx + 1] - 1, turn_nums[indx + 1] - 2, turn_nums[indx + 1] - 3])
                if turn_nums[indx] - turn_nums[indx + 1] == 2:  # 8 6
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] + 2, turn_nums[indx] + 1, turn_nums[indx] - 1])
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] + 1, turn_nums[indx] - 1, turn_nums[indx + 1] - 1])
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] - 1, turn_nums[indx+1] - 1, turn_nums[indx + 1] - 2])
                if turn_nums[indx] - turn_nums[indx + 1] == 3:  # 8 5
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] + 1, turn_nums[indx] - 1, turn_nums[indx] - 2])
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] - 1, turn_nums[indx] - 2, turn_nums[indx + 1] - 1])
                if turn_nums[indx] - turn_nums[indx + 1] == 4:  # 8 4
                    three_card_wrap_combis_on_turn.append(
                        [turn_nums[indx] - 1, turn_nums[indx] - 2, turn_nums[indx] - 3])
            if turn_nums == self.turn1_nums:
                # See shallow copy as to why we need [:] at the end, otherwise we are assigning
                # three_card_wrap_combis_on_turn1 to three_card_wrap_combis_on_turn
                # so when we change the latter later on, the former changes too!!!
                three_card_wrap_combis_on_turn1 = three_card_wrap_combis_on_turn[:]
                three_card_wrap_combis_on_turn = []
            else:
                three_card_wrap_combis_on_turn2 = three_card_wrap_combis_on_turn[:]
                three_card_wrap_combis_on_turn = []

        # Remove any numbers higher than 14;
        # I reference three_card_wrap_combi[0] in other functions
        final_three_card_wrap_combis_on_turn1 = []
        for combi in three_card_wrap_combis_on_turn1:
            if all(num <= 14 for num in combi):
                final_three_card_wrap_combis_on_turn1.append(combi)
        final_three_card_wrap_combis_on_turn2 = []
        for combi in three_card_wrap_combis_on_turn2:
            if all(num <= 14 for num in combi):
                final_three_card_wrap_combis_on_turn2.append(combi)

        # Nullify SOME draws if straight completed
        # N.B. Unlike flop, where if straight is completed it must be with 3 cards on flop.
        # On turn, we need to determine if straight is completed with first three cards or second three cards combi.
        if self.did_straight_complete_on_turn1:
            if self.turn1_nums[0] - self.turn1_nums[2] <= 4:  # straight completed with first three cards
                num = 0
            else:
                num = 1
            if self.turn1_nums[num] - self.turn1_nums[num + 1] == 1:  # 8 7
                if self.turn1_nums[num + 1] - self.turn1_nums[num + 2] == 1:  # 6
                    three_card_wrap_combis_on_turn1 = [three_card_wrap_combis_on_turn1[0]]
                elif self.turn1_nums[num + 1] - self.turn1_nums[num + 2] == 2:  # 5
                    three_card_wrap_combis_on_turn1 = three_card_wrap_combis_on_turn1[:2]
                elif self.turn1_nums[num + 1] - self.turn1_nums[num + 2] == 3:  # 4
                    three_card_wrap_combis_on_turn1 = three_card_wrap_combis_on_turn1[:3]
                else:
                    three_card_wrap_combis_on_turn1 = []
            else:
                # Think about and consider adding more cases
                three_card_wrap_combis_on_turn1 = []
        if self.did_straight_complete_on_turn2:
            if self.turn2_nums[0] - self.turn2_nums[2] <= 4:  # straight completed with first three cards
                num = 0
            else:
                num = 1
            if self.turn2_nums[num] - self.turn2_nums[num+1] == 1:  # 8 7
                if self.turn2_nums[num+1] - self.turn2_nums[num+2] == 1:  # 6
                    three_card_wrap_combis_on_turn2 = [three_card_wrap_combis_on_turn2[0]]
                elif self.turn2_nums[num+1] - self.turn2_nums[num+2] == 2:  # 5
                    three_card_wrap_combis_on_turn2 = three_card_wrap_combis_on_turn2[:2]
                elif self.turn2_nums[num+1] - self.turn2_nums[num+2] == 3:  # 4
                    three_card_wrap_combis_on_turn2 = three_card_wrap_combis_on_turn2[:3]
                else:
                    three_card_wrap_combis_on_turn2 = []
            else:
                # Think about and consider adding more cases
                three_card_wrap_combis_on_turn2 = []

        
        # Nullify if board paired or flush completed
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            final_three_card_wrap_combis_on_turn1 = []
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            final_three_card_wrap_combis_on_turn2 = []

        is_there_wrap_on_turn1 = True if final_three_card_wrap_combis_on_turn1 else False
        is_there_wrap_on_turn2 = True if final_three_card_wrap_combis_on_turn2 else False
        return (is_there_wrap_on_turn1, final_three_card_wrap_combis_on_turn1,
                is_there_wrap_on_turn2, final_three_card_wrap_combis_on_turn2)

    #--------------------------------------------------------------------------------------------------
    """
    Above outlines everything that is possible on the turn. 
    Below, I will compare my hand to what is possible and rate how nutted my hand is on the turn.
    """

    def turned_any_houses(self):
        """
        This function will return
        1) see if board is paired on turn
        2) if so, if I have any of it and add it to the rating.

        As with all other ratings, I'll keep it as 7 and 5's.
        Where 7 is the coconuts, and 5 can vary but it is a hand with equity, BUT CAN BE DOMINATED.
        """
        turned_quads_turn1, turned_nut_house_turn1, turned_overhouse_turn1 =  False, False, False
        turned_nut_house_with_overhouse_avail_turn1, turned_second_nut_house_turn1, turned_weak_house_turn1 = False, False, False
        turned_trips_turn1, turned_underhouse_turn1 = False, False

        turned_quads_turn2, turned_nut_house_turn2, turned_overhouse_turn2 = False, False, False
        turned_nut_house_with_overhouse_avail_turn2, turned_second_nut_house_turn2, turned_weak_house_turn2 = False, False, False
        turned_trips_turn2, turned_underhouse_turn2 = False, False

        turn1_nums = [card[0] for card in self.turn1]
        turn2_nums = [card[0] for card in self.turn2]

        # Analyse whether each turn is paired and if we have anything
        # turn 1
        # check if I hit quads
        # 7 7 4 3, and I have 7 7 in my hand
        if turn1_nums.count(turn1_nums[0]) == 2:  # Check if I have quads, i.e. 7 7 in this case
            if self.num_list.count(turn1_nums[0]) == 2:
                turned_quads_turn1 = True
        # 7 6 3 3 , and I have 3 3 in my hand
        if turn1_nums.count(turn1_nums[2]) == 2:
            if self.num_list.count(turn1_nums[2]) == 2:
                turned_quads_turn1 = True
        # 7 7 7 3, and I have a 7
        if turn1_nums[0] == turn1_nums[1] == turn1_nums[2] and turn1_nums[0] in self.num_list:
            turned_quads_turn1 = True
        if turn1_nums[1] == turn1_nums[2] == turn1_nums[3] and turn1_nums[1] in self.num_list:
            turned_quads_turn1 = True

        # 7 7 4 4, and I have 7 4 in my hand
        if turn1_nums.count(turn1_nums[0]) == 2 and turn1_nums.count(turn1_nums[2]) == 2 and turn1_nums[0] != \
                turn1_nums[2]:
            if self.num_list.count(turn1_nums[0]) >= 1 and self.num_list.count(turn1_nums[2]) >= 1:
                turned_nut_house_turn1 = True
        # board paired top card
        if self.board_pair_top_card_turn1:
            # top card paired 10 10 7 5
            if turn1_nums[1] in self.num_list and turn1_nums[2] in self.num_list:  # 10 7 in my hand
                turned_nut_house_turn1 = True
            elif turn1_nums[1] in self.num_list and turn1_nums[3] in self.num_list:  # 10 5 in my hand
                if turn1_nums[2] != turn1_nums[3]:
                    turned_second_nut_house_turn1 = True
                else:
                    turned_nut_house_turn1 = True  # nut house, 10 7 (board is 10 10 7 7 in this case)

            # trips
            if turn1_nums[1] in self.num_list:
                turned_trips_turn1 = True
            # underhouse
            if self.num_list.count(turn1_nums[2]) >= 2 or self.num_list.count(turn1_nums[3]) >= 2:
                turned_underhouse_turn1 = True
        else:
            # middle card paired  10 7 7 5
            if turn1_nums[1] == turn1_nums[2] and turn1_nums[1] != turn1_nums[0]:
                if self.num_list.count(turn1_nums[0]) >= 2:
                    turned_overhouse_turn1 = True  # overhouse, 10 10
                elif self.num_list.count(turn1_nums[1]) == 2:
                    turned_quads_turn1 = True  # quads, 7 7
                elif turn1_nums[0] in self.num_list and turn1_nums[1] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn1 = True   # house as overhouse avail, 10 7
                elif turn1_nums[1] in self.num_list and turn1_nums[3] in self.num_list:
                    turned_weak_house_turn1 = True  # lower house, 7 5
                elif turn1_nums[1] in self.num_list:  # trips
                    turned_trips_turn1 = True
                if self.num_list.count(turn1_nums[-1]) >= 2:
                    turned_underhouse_turn1 = True
                # If I have 10 and 7, and there is a 10 on the other boards too
                if self.num_list.count(turn1_nums[0]) >= 1 and self.num_list.count(turn1_nums[1]) >= 1:
                    if turn2_nums.count(turn1_nums[0]) >= 1:
                        turned_nut_house_turn1 = True
            # bottom card paired  10 7 5 5
            elif turn1_nums[2] == turn1_nums[3]:
                if self.num_list.count(turn1_nums[2]) >= 2:
                    turned_quads_turn1 = True  # quads, 5 5
                elif self.num_list.count(turn1_nums[0]) >= 2:
                    turned_overhouse_turn1 = True   # overhouse, 10 10
                elif self.num_list.count(turn1_nums[1]) >= 2:
                    turned_overhouse_turn1 = True  # overhouse, 7 7
                elif turn1_nums[0] in self.num_list and turn1_nums[2] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn1 = True  # nut house with overhouse avail 10, 5
                elif turn1_nums[1] in self.num_list and turn1_nums[2] in self.num_list:
                    turned_weak_house_turn1 = True  # lower house, 7 5
                elif turn1_nums[2] in self.num_list:
                    turned_trips_turn1 = True  # trips
        # turn 2
        # check if I hit quads
        # 7 7 4 3, and I have 7 7 in my hand
        if turn2_nums.count(turn2_nums[0]) == 2:
            if self.num_list.count(turn2_nums[0]) == 2:
                turned_quads_turn2 = True
        # 7 6 4 4, and I have 4 4 in my hand
        if turn2_nums.count(turn2_nums[2]) == 2:
            if self.num_list.count(turn2_nums[2]) == 2:
                turned_quads_turn2 = True
        # 7 7 7 3, and I have a 7
        if turn2_nums[0] == turn2_nums[1] == turn2_nums[2] and turn2_nums[0] in self.num_list:
            turned_quads_turn2 = True
        if turn2_nums[1] == turn2_nums[2] == turn2_nums[3] and turn2_nums[1] in self.num_list:
            turned_quads_turn2 = True
        # 7 7 4 4, and I have 7 4 in my hand
        if turn2_nums.count(turn2_nums[0]) == 2 and turn2_nums.count(turn2_nums[2]) == 2 and turn2_nums[
            0] != turn2_nums[2]:
            if self.num_list.count(turn2_nums[0]) >= 1 and self.num_list.count(turn2_nums[2]) >= 1:
                turned_nut_house_turn2 = True
        # board paired top card
        if self.board_pair_top_card_turn2:
            # top card paired 10 10 7 5
            if turn2_nums[1] in self.num_list and turn2_nums[2] in self.num_list:  # 10 7 in my hand
                turned_nut_house_turn2 = True
            elif turn2_nums[1] in self.num_list and turn2_nums[3] in self.num_list:  # 10 5 in my hand
                if turn2_nums[2] != turn2_nums[3]:
                    turned_second_nut_house_turn2 = True
                else:
                    turned_nut_house_turn2 = True  # nut house, 10 7 (board is 10 10 7 7 in this case)

            # trips
            if turn2_nums[1] in self.num_list:
                turned_trips_turn2 = True
            # underhouse
            if self.num_list.count(turn2_nums[2]) >= 2 or self.num_list.count(turn2_nums[3]) >= 2:
                turned_underhouse_turn2 = True
        else:
            # middle card paired  10 7 7 5
            if turn2_nums[1] == turn2_nums[2]:
                if self.num_list.count(turn2_nums[0]) >= 2:
                    turned_overhouse_turn2 = True  # overhouse, 10 10
                elif self.num_list.count(turn2_nums[1]) >= 2:
                    turned_quads_turn2 = True  # quads, 7 7
                elif turn2_nums[0] in self.num_list and turn2_nums[1] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn2 = True   # house as overhouse avail, 10 7
                elif turn2_nums[1] in self.num_list and turn2_nums[3] in self.num_list:
                    turned_weak_house_turn2 = True  # lower house, 7 5
                elif turn2_nums[1] in self.num_list:  # trips
                    turned_trips_turn2 = True
                if self.num_list.count(turn2_nums[-1]) >= 2:
                    turned_underhouse_turn2 = True
                if self.num_list.count(turn1_nums[0]) >= 1 and self.num_list.count(turn1_nums[1]) >= 1:
                    if turn2_nums.count(turn1_nums[0]) >= 1:
                        turned_nut_house_turn1 = True
                # If I have 10 and 7, and there is a 10 on the other boards too
                if self.num_list.count(turn2_nums[0]) >= 1 and self.num_list.count(turn2_nums[1]) >= 1:
                    if turn1_nums.count(turn2_nums[0]) >= 1:
                        turned_nut_house_turn2 = True
            # bottom card paired  10 7 5 5
            elif turn2_nums[2] == turn2_nums[3]:
                if self.num_list.count(turn2_nums[2]) >= 2:
                    turned_quads_turn2 = True  # quads, 5 5
                elif self.num_list.count(turn2_nums[0]) >= 2:
                    turned_overhouse_turn2 = True   # overhouse, 10 10
                elif self.num_list.count(turn2_nums[1]) >= 2:
                    turned_overhouse_turn2 = True  # overhouse, 7 7
                elif turn2_nums[0] in self.num_list and turn2_nums[2] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn2 = True  # nut house with overhouse avail 10, 5
                elif turn2_nums[1] in self.num_list and turn2_nums[2] in self.num_list:
                    turned_weak_house_turn2 = True  # lower house, 7 5
                elif turn2_nums[2] in self.num_list:
                    turned_trips_turn2 = True  # trips

        # Nullification if I have a stronger boat I null out the weaker one
        if turned_quads_turn1:
            turned_weak_house_turn1, turned_nut_house_with_overhouse_avail_turn1, turned_second_nut_house_turn1,\
            turned_overhouse_turn1, turned_underhouse_turn1, turned_nut_house_turn1, turned_trips_turn1 = False, False, False, False, False, False, False
        if turned_nut_house_turn1:
            turned_weak_house_turn1, turned_second_nut_house_turn1 = False, False
        if turned_quads_turn2:
            turned_weak_house_turn2, turned_nut_house_with_overhouse_avail_turn2, turned_second_nut_house_turn2,\
            turned_overhouse_turn2, turned_underhouse_turn2, turned_nut_house_turn2, turned_trips_turn2 = False, False, False, False, False, False, False
        if turned_nut_house_turn2:
            turned_weak_house_turn2, turned_second_nut_house_turn2 = False, False

        turned_trips_turn1 = False if any([turned_weak_house_turn1, turned_nut_house_with_overhouse_avail_turn1,turned_second_nut_house_turn1,
                turned_overhouse_turn1, turned_quads_turn1, turned_underhouse_turn1, turned_nut_house_turn1]) else turned_trips_turn1

        turned_trips_turn2 = False if any([turned_weak_house_turn2, turned_nut_house_with_overhouse_avail_turn2,turned_second_nut_house_turn2,
                turned_overhouse_turn2, turned_quads_turn2, turned_underhouse_turn2, turned_nut_house_turn2]) else turned_trips_turn2

        return turned_quads_turn1, turned_nut_house_turn1, turned_overhouse_turn1, turned_nut_house_with_overhouse_avail_turn1, \
               turned_second_nut_house_turn1, turned_weak_house_turn1, turned_trips_turn1, turned_underhouse_turn1, \
               turned_quads_turn2, turned_nut_house_turn2, turned_overhouse_turn2, turned_nut_house_with_overhouse_avail_turn2, \
               turned_second_nut_house_turn2, turned_weak_house_turn2, turned_trips_turn2, turned_underhouse_turn2

    def turned_nut_overhouse(self):
        turned_nut_overhouse_turn1 = True if self.turned_overhouse_turn1 and self.num_list.count(self.turn1_nums[0]) >= 2 else False
        turned_nut_overhouse_turn2 = True if self.turned_overhouse_turn2 and self.num_list.count(self.turn2_nums[0]) >= 2 else False

        # e.g. 10 8 2 2 on turn, and I have 8 8 and two other tens accounted for between my hand and other turn
        if self.turn1_nums[0] != self.turn1_nums[1] and (self.turn2_nums.count(self.turn1_nums[0]) + self.num_list.count(self.turn1_nums[0]) >=2):
            if self.num_list.count(self.turn1_nums[1]) >= 2:
                turned_nut_overhouse_turn1 = True
        if self.turn2_nums[0] != self.turn2_nums[1] and (self.turn1_nums.count(self.turn2_nums[0]) + self.num_list.count(self.turn2_nums[0]) >=2):
            if self.num_list.count(self.turn2_nums[1]) >= 2:
                turned_nut_overhouse_turn2 = True
        return turned_nut_overhouse_turn1, turned_nut_overhouse_turn2

    def turned_second_nut_house_with_one_overhouse_avail_turn(self):
        """
        N.B. THere is only ONE possible combination of second nut house with overhouse available on the turn.
        e.g. 9 7 7 5, then 7 5 would be second nut house with overhouse avail.
        """
        turned_second_nut_house_with_one_overhouse_avail_turn1 = False
        turned_second_nut_house_with_one_overhouse_avail_turn2 = False
        if len(set(self.turn1_nums)) == 3 and self.turn1_nums[1] == self.turn1_nums[2]:
            if self.turn1_nums[2] in self.num_list and self.turn1_nums[3] in self.num_list:
                turned_second_nut_house_with_one_overhouse_avail_turn1 = True
        if len(set(self.turn2_nums)) == 3 and self.turn2_nums[1] == self.turn2_nums[2]:
            if self.turn2_nums[2] in self.num_list and self.turn2_nums[3] in self.num_list:
                turned_second_nut_house_with_one_overhouse_avail_turn2 = True
        return turned_second_nut_house_with_one_overhouse_avail_turn1, turned_second_nut_house_with_one_overhouse_avail_turn2

    def turned_locked_house_bcp_above_queen(self):
        turned_locked_house_bcp_above_queen_turn1 = True if self.turn1_nums[0] >= 11 and self.turned_nut_house_with_overhouse_avail_turn1 else False
        turned_locked_house_bcp_above_queen_turn2 = True if self.turn1_nums[0] >= 11 and self.turned_nut_house_with_overhouse_avail_turn2 else False
        return turned_locked_house_bcp_above_queen_turn1, turned_locked_house_bcp_above_queen_turn2

    def turned_trips_non_shared(self):
        """This is if I have trips non-shared, i.e. the other trip card is on the other turn board"""
        turned_trips_non_shared_top_card_paired_turn1 = False
        turned_trips_non_shared_top_card_paired_turn2 = False
        if self.turned_trips_turn1 and self.board_pair_top_card_turn1 and self.turn1_nums[0] in self.turn2_nums:
            turned_trips_non_shared_top_card_paired_turn1 = True
        if self.turned_trips_turn2 and self.board_pair_top_card_turn2 and self.turn2_nums[0] in self.turn1_nums:
            turned_trips_non_shared_top_card_paired_turn2 = True
        return turned_trips_non_shared_top_card_paired_turn1, turned_trips_non_shared_top_card_paired_turn2

    def turned_trips_non_shared_non_tcp(self):
        turned_trips_non_shared_non_top_card_paired_turn1 = False
        turned_trips_non_shared_non_top_card_paired_turn2 = False
        if (self.turn1_nums.count(self.turn1_nums[1]) == 2 and self.turn1_nums[1] in self.turn2_nums) or \
            (self.turn1_nums.count(self.turn1_nums[2]) == 2 and self.turn1_nums[2] in self.turn2_nums) or \
                (self.turn1_nums.count(self.turn1_nums[3]) == 2 and self.turn1_nums[3] in self.turn2_nums):
            turned_trips_non_shared_non_top_card_paired_turn1 = True
        if (self.turn2_nums.count(self.turn2_nums[1]) == 2 and self.turn2_nums[1] in self.turn1_nums) or \
                (self.turn2_nums.count(self.turn2_nums[2]) == 2 and self.turn2_nums[2] in self.turn1_nums) or \
                (self.turn2_nums.count(self.turn2_nums[3]) == 2 and self.turn2_nums[3] in self.turn1_nums):
            turned_trips_non_shared_non_top_card_paired_turn2 = True
        return turned_trips_non_shared_non_top_card_paired_turn1, turned_trips_non_shared_non_top_card_paired_turn2

    def did_i_turn_any_flush(self):
        """
        This function will:
        1) see if either board has a completed flush
        2) if so, if I have any of it and add it to the rating.

        Nut flush will rate it a 7 of course, ever other flush will be rated 5.
        Might be worth making a list of higher flushes and rate them 6, but not sure as I only want to
        play nuts, esp with flush.
        """
        turned_nut_flush_turn1 = False
        turned_some_flush_turn1 = False
        turned_nut_flush_turn2 = False
        turned_some_flush_turn2 = False
        turned_second_nut_flush_turn1 = False
        turned_second_nut_flush_turn2 = False
        # Check if I have nut flush
        my_hand = list(zip(self.num_list, self.suit_list))
        if self.did_flush_completed_on_turn1:
            if (self.nut_flush_nums_turn1, self.nut_flush_suit_turn1) in my_hand:
                turned_nut_flush_turn1 = True
            elif self.suit_list.count(self.nut_flush_suit_turn1) >= 2:
                turned_some_flush_turn1 = True
        if self.did_flush_completed_on_turn2:
            if (self.nut_flush_nums_turn2, self.nut_flush_suit_turn2) in my_hand:
                turned_nut_flush_turn2 = True
            elif self.suit_list.count(self.nut_flush_suit_turn2) >= 2:
                turned_some_flush_turn2 = True

        # Check if I have second nut flush
        if self.did_flush_completed_on_turn1:
            if (self.second_nut_flush_nums_turn1, self.nut_flush_suit_turn1) in my_hand:
                turned_second_nut_flush_turn1 = True
        if self.did_flush_completed_on_turn2:
            if (self.second_nut_flush_nums_turn2, self.nut_flush_suit_turn2) in my_hand:
                turned_second_nut_flush_turn2 = True

        # Check if I actually have the flush and not just the nut flush card!
        if self.suit_list.count(self.nut_flush_suit_turn1) < 2:
            turned_nut_flush_turn1, turned_some_flush_turn1, turned_second_nut_flush_turn1 = False, False, False
        if self.suit_list.count(self.nut_flush_suit_turn2) < 2:
            turned_nut_flush_turn2, turned_some_flush_turn2, turned_second_nut_flush_turn2 = False, False, False

        # Nullification: if board is paired, rate flush as None
        if self.did_board_pair_on_turn1:
            turned_nut_flush_turn1, turned_some_flush_turn1 = False, False
        if self.did_board_pair_on_turn2:
            turned_nut_flush_turn2, turned_some_flush_turn2 = False, False

        return (turned_nut_flush_turn1, turned_some_flush_turn1, turned_nut_flush_turn2, turned_some_flush_turn2,
                turned_second_nut_flush_turn1, turned_second_nut_flush_turn2)

    def turned_nut_flush_blocker(self):
        turned_nut_flush_blocker_flop1 = False
        turned_nut_flush_blocker_flop2 = False
        if (self.nut_flush_nums_turn1, self.nut_flush_suit_turn1) in list(zip(self.num_list, self.suit_list)):
            turned_nut_flush_blocker_flop1 = True
        if (self.nut_flush_nums_turn2, self.nut_flush_suit_turn2) in list(zip(self.num_list, self.suit_list)):
            turned_nut_flush_blocker_flop2 = True
        return turned_nut_flush_blocker_flop1, turned_nut_flush_blocker_flop2


    def turned_second_nut_straight_turn(self):
        turned_second_nut_straight_turn1 = False
        turned_second_nut_straight_turn2 = False
        if len(self.two_card_combi_completing_straight_on_turn1) >= 2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn1[1]):
                turned_second_nut_straight_turn1 = True
        if len(self.two_card_combi_completing_straight_on_turn2) >= 2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn2[1]):
                turned_second_nut_straight_turn2 = True
        return turned_second_nut_straight_turn1, turned_second_nut_straight_turn2

    def did_i_turn_any_straight(self):
        """
        This function will simply return if I have turned the nut straight or some straight on the turn.

        Food for thought:
        N.B. One thing to consider is that if there is a flush draw on board it is actually not bad, because others
        may be just drawing to the flush only and not have the straight, in which case I am DOMINATING.
        So having just the straight is strong, especially with one card to come. Matters a lot what I have on other board.

        N.B. In this function, where I check if any two_card combis are in my hand, if a two_card_combi consists of
        # a 1, I will check if I have a 14 in my hand, because this is a 1!
        """
        turned_nut_straight_turn1 = False
        turned_some_straight_turn1 = False
        turned_nut_straight_turn2 = False
        turned_some_straight_turn2 = False

        # turn 1
        if self.did_straight_complete_on_turn1:
            # temporarily add a 1 to self.num_list if i have a 14 in my hand
            # taking it out at the end of this function
            if 14 in self.num_list:
                self.num_list += [1]
            # Here if I have the nut straight
            if self.two_card_combi_completing_straight_on_turn1:
                if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn1[0]):
                    turned_nut_straight_turn1 = True
                else:
                    if len(self.two_card_combi_completing_straight_on_turn1) >= 2:
                        for two_card_combi in self.two_card_combi_completing_straight_on_turn1[1:]:
                            if all(card in self.num_list for card in two_card_combi):
                                turned_some_straight_turn1 = True
        # turn 2
        if self.did_straight_complete_on_turn2:
            # temporarily add a 1 to self.num_list if i have a 14 in my hand
            # taking it out at the end of this function
            if 14 in self.num_list:
                self.num_list += [1]
            # Here if I have the nut straight
            if self.two_card_combi_completing_straight_on_turn2:
                if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn2[0]):
                    turned_nut_straight_turn2 = True
                else:
                    if len(self.two_card_combi_completing_straight_on_turn2) >= 2:
                        for two_card_combi in self.two_card_combi_completing_straight_on_turn2[1:]:
                            if all(card in self.num_list for card in two_card_combi):
                                turned_some_straight_turn2 = True

        # EDGE CASE: where 4/5 of A K Q J 10 are on the turn.
        # Then the 5th missing card makes the nut straight with lots of combi's, which the above
        # and specifically two_card_combi_completing... doesn't take into account
        if not turned_nut_straight_turn1:
            if len(self.turn1_nums) == 4 and all(num >= 10 for num in self.turn1_nums):
                num_gap = [card for card in [14, 13, 12, 11, 10] if card not in self.turn1_nums]  # should only have one card in here
                other_four_high_cards = [card for card in [14, 13, 12, 11, 10] if card not in num_gap]
                if num_gap[0] in self.num_list and any(card in self.num_list for card in other_four_high_cards):
                    turned_nut_straight_turn1 = True

        if not turned_nut_straight_turn2:
            if len(self.turn2_nums) == 4 and all(num >= 10 for num in self.turn2_nums):
                num_gap = [card for card in [14, 13, 12, 11, 10] if card not in self.turn2_nums]  # should only have one card in here
                other_four_high_cards = [card for card in [14, 13, 12, 11, 10] if card not in num_gap]
                if num_gap[0] in self.num_list and any(card in self.num_list for card in other_four_high_cards):
                    turned_nut_straight_turn2 = True

        
        # NULLIFICATION: if board paired or flush completed , if so rate made straight as 0
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turned_nut_straight_turn1, turned_some_straight_turn1 = False, False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turned_nut_straight_turn2, turned_some_straight_turn2 = False, False

        if 1 in self.num_list:
            self.num_list.remove(1)

        return turned_nut_straight_turn1, turned_some_straight_turn1, turned_nut_straight_turn2, turned_some_straight_turn2

    def top_two_pair_or_two_pair_with_top_pair(self):
        """
        Returns True if I have top two pair.
        """
        turn1_top_two_pair_in_my_hand = False
        turn2_top_two_pair_in_my_hand = False

        # check for top two pair
        turn1_nums = sorted(list(set(self.turn1_nums)), reverse=True)
        turn2_nums = sorted(list(set(self.turn2_nums)), reverse=True)

        if len(turn1_nums) >= 2:
            turn1_top_two_pair_in_my_hand = True if turn1_nums[0] in self.num_list and turn1_nums[1] in self.num_list else False
        if len(turn2_nums) >= 2:
            turn2_top_two_pair_in_my_hand = True if turn2_nums[0] in self.num_list and turn2_nums[1] in self.num_list else False

        # check for top pair with any other pair
        turn1_top_pair_with_another_pair_in_my_hand = True if any(card in self.num_list for card in turn1_nums[1:]) and self.turn1_nums[0] in self.num_list else False
        turn2_top_pair_with_another_pair_in_my_hand = True if any(card in self.num_list for card in turn2_nums[1:]) and self.turn2_nums[0] in self.num_list else False

        # Nullify two pair if board is paired or flush completed or straight completed
        # TODO: nullifying because I don't think I want to nullify; in the analysis I do tend to check that nothing completed**
        # if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1:
        #     turn1_top_two_pair_in_my_hand = False
        #     turn1_top_pair_with_another_pair_in_my_hand = False
        # if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2 or self.did_straight_complete_on_turn2:
        #     turn2_top_two_pair_in_my_hand = False
        #     turn2_top_pair_with_another_pair_in_my_hand = False
        return turn1_top_two_pair_in_my_hand, turn2_top_two_pair_in_my_hand, turn1_top_pair_with_another_pair_in_my_hand, turn2_top_pair_with_another_pair_in_my_hand

    def turned_top_two_pair_above_ten_turn(self):
        nums_above_ten = [14, 13, 12, 11, 10]
        turned_top_two_pair_above_ten_turn1 = True if self.turned_top_two_pair_turn1 and self.turn1_nums[0] in nums_above_ten and self.turn1_nums[1] in nums_above_ten else False
        turned_top_two_pair_above_ten_turn2 = True if self.turned_top_two_pair_turn2 and self.turn2_nums[0] in nums_above_ten and self.turn2_nums[1] in nums_above_ten else False
        return turned_top_two_pair_above_ten_turn1, turned_top_two_pair_above_ten_turn2

    def turned_top_two_pair_first_two_nums_more_than_four_apart_turn(self):
        turned_top_two_pair_first_two_nums_more_than_four_apart_turn1 = True if self.turned_top_two_pair_turn1 and (self.turn1_nums[0] - self.turn1_nums[1]) >= 4 else False
        turned_top_two_pair_first_two_nums_more_than_four_apart_turn2 = True if self.turned_top_two_pair_turn2 and (self.turn2_nums[0] - self.turn2_nums[1]) >= 4 else False
        return turned_top_two_pair_first_two_nums_more_than_four_apart_turn1, turned_top_two_pair_first_two_nums_more_than_four_apart_turn2

    def any_two_pair_on_turn(self):
        """Returns if I have two pair on the turn.
        Also return if I have two pair with A or K as the highest card."""
        num_list_set = set(self.num_list)
        turn1_nums_set = set([card[0] for card in self.turn1])
        turn2_nums_set = set([card[0] for card in self.turn2])
        any_two_pair_turn1 = True if len(turn1_nums_set.intersection(num_list_set)) >= 2 else False
        any_two_pair_turn2 = True if len(turn2_nums_set.intersection(num_list_set)) >= 2 else False

        any_two_pair_with_A_or_K_top_card_turn1 = False
        any_two_pair_with_A_or_K_top_card_turn2 = False

        if (14 in turn1_nums_set and 14 in self.num_list) or (13 in turn1_nums_set and 13 in self.num_list and 14 not in turn1_nums_set):
            if any_two_pair_turn1:
                any_two_pair_with_A_or_K_top_card_turn1 = True
        if (14 in turn2_nums_set and 14 in self.num_list) or (13 in turn2_nums_set and 13 in self.num_list and 14 not in turn1_nums_set):
            if any_two_pair_turn2:
                any_two_pair_with_A_or_K_top_card_turn2 = True

        return any_two_pair_turn1, any_two_pair_turn2, any_two_pair_with_A_or_K_top_card_turn1, any_two_pair_with_A_or_K_top_card_turn2

    def AKQJ10_nut_straight_in_my_hand_turn(self):
        # N.B. Nullification is done when generating the two card completing combis, so no need to do it here
        AKQJ10_nut_straight_in_my_hand_turn1 = False
        AKQJ10_nut_straight_in_my_hand_turn2 = False
        if self.two_cards_completing_AKQJ10_straight_turn1:
            if any(all(card in self.num_list for card in two_card_combi) for two_card_combi in self.two_cards_completing_AKQJ10_straight_turn1):
                AKQJ10_nut_straight_in_my_hand_turn1 = True
        if self.two_cards_completing_AKQJ10_straight_turn2:
            if any(all(card in self.num_list for card in two_card_combi) for two_card_combi in self.two_cards_completing_AKQJ10_straight_turn2):
                AKQJ10_nut_straight_in_my_hand_turn2 = True

        # Nullifying
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            AKQJ10_nut_straight_in_my_hand_turn1 = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            AKQJ10_nut_straight_in_my_hand_turn2 = False

        return AKQJ10_nut_straight_in_my_hand_turn1, AKQJ10_nut_straight_in_my_hand_turn2

    def nut_wrap_or_any_wrap_in_my_hand_turn(self):
        """Returns if I have the nut wrap or any wrap on the turn

        One scenario I didn't initially consider is e.g. A K 6 5 on turn,
        And I have 9 8 7, then I should mark that I have nut wrap on turn.
        (see bot_run25_turn scenario4).

        """
        nut_wrap_in_my_hand_turn1 = False
        any_wrap_in_my_hand_turn1 = False
        nut_wrap_in_my_hand_turn2 = False
        any_wrap_in_my_hand_turn2 = False
        indx_of_last_3_card_combi_first_wrap_turn1 = None
        indx_of_last_3_card_combi_first_wrap_turn2 = None

        # TODO: JUST TO EMPHASIZE I AM REMOVING THE SPECIFIC WORST NUT WRAP WHERE E.G. 8 9 ON BOARD AND I HAVE 5 6 7
        #   couldn't think of a scenario where I would reference this and it would make any difference; it would be rated as straight draw anyway.
        if len(self.list_of_all_three_card_wrap_combi_turn1) > 1:
            for combi in self.list_of_all_three_card_wrap_combi_turn1[:]:
                if combi != self.list_of_all_three_card_wrap_combi_turn1[0]:
                    if combi[0] - combi[1] == 1 and combi[1] - combi[2] == 1:
                        self.list_of_all_three_card_wrap_combi_turn1.remove(combi)
                        break
        if len(self.list_of_all_three_card_wrap_combi_turn2) > 1:
            for combi in self.list_of_all_three_card_wrap_combi_turn2[:]:
                if combi != self.list_of_all_three_card_wrap_combi_turn2[0]:
                    if combi[0] - combi[1] == 1 and combi[1] - combi[2] == 1:
                        self.list_of_all_three_card_wrap_combi_turn2.remove(combi)
                        break

        # See note in function description above, do some work here to determine if there are two 'separate' nut wraps
        # I think simply by comparing 3-card wrap combis, and if the last num of one combi is BIGGER than the
        # first card fo the next combi, then you know it is a different wrap we are considering!
        if self.list_of_all_three_card_wrap_combi_turn1:
            for indx in range(len(self.list_of_all_three_card_wrap_combi_turn1)-1):
                if self.list_of_all_three_card_wrap_combi_turn1[indx][2] > self.list_of_all_three_card_wrap_combi_turn1[indx+1][0]:
                    indx_of_last_3_card_combi_first_wrap_turn1 = indx
                    break
        if self.list_of_all_three_card_wrap_combi_turn2:
            for indx in range(len(self.list_of_all_three_card_wrap_combi_turn2)-1):
                if self.list_of_all_three_card_wrap_combi_turn2[indx][2] > self.list_of_all_three_card_wrap_combi_turn2[indx+1][0]:
                    indx_of_last_3_card_combi_first_wrap_turn2 = indx
                    break
        # turn1
        if self.list_of_all_three_card_wrap_combi_turn1:
            if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn1[0]):
                nut_wrap_in_my_hand_turn1 = True
                any_wrap_in_my_hand_turn1 = True
            if indx_of_last_3_card_combi_first_wrap_turn1 != None:
                if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn1[indx_of_last_3_card_combi_first_wrap_turn1 + 1]):
                    nut_wrap_in_my_hand_turn1 = True
            elif any(all(card in self.num_list for card in wrap) for wrap in self.list_of_all_three_card_wrap_combi_turn1):
                any_wrap_in_my_hand_turn1 = True
        # turn2
        if self.list_of_all_three_card_wrap_combi_turn2:
            if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn2[0]):
                nut_wrap_in_my_hand_turn2 = True
                any_wrap_in_my_hand_turn2 = True
            if indx_of_last_3_card_combi_first_wrap_turn2 != None:
                if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn2[indx_of_last_3_card_combi_first_wrap_turn2 + 1]):
                    nut_wrap_in_my_hand_turn2 = True
            elif any(all(card in self.num_list for card in wrap) for wrap in self.list_of_all_three_card_wrap_combi_turn2):
                any_wrap_in_my_hand_turn2 = True
        
        # Nullification if board paired or flush completed, if so rate wrap draw as None
        # N.B. I got list_of_three_card_wrap_combi to account for straight completing; so no need to nullify here
        nut_wrap_in_my_hand_turn1 = False if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1) else nut_wrap_in_my_hand_turn1
        any_wrap_in_my_hand_turn1 = False if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1) else any_wrap_in_my_hand_turn1
        nut_wrap_in_my_hand_turn2 = False if (self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2) else nut_wrap_in_my_hand_turn2
        any_wrap_in_my_hand_turn2 = False if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1) else any_wrap_in_my_hand_turn2

        return (nut_wrap_in_my_hand_turn1, nut_wrap_in_my_hand_turn2,
                any_wrap_in_my_hand_turn1, any_wrap_in_my_hand_turn2)

    def set_on_turn(self):
        """
        Returns if we have top set or some set on either turns.
        Also checks that board is not paired, if it is then no set, as it will be a house/trips, which is considered elsewhere.

        N.B. If I have top set, I will set some set to True as well, because I use this in other functions.
        And I would want top set to mark some set as true in those cases.

        Added as of bot_run25_turn_scenario2.
        """
        turned_some_set_turn1 = False
        turned_some_set_turn2 = False
        turned_top_set_turn1 = False
        turned_top_set_turn2 = False

        # if turn is paired then set is nullified
        if not self.did_board_pair_on_turn1:
            turned_top_set_turn1 = True if self.num_list.count(self.turn1_nums[0]) >= 2 else False
            # If I have second set with top set blocker, then let's rate it top_set.
            # See bot_run25_scenario2_on_turn
            turned_top_set_turn1 = True if self.turn1_nums[0] in self.num_list and self.num_list.count(
                self.turn1_nums[1]) >= 2 else turned_top_set_turn1

            # Very similar to above but rather than top card blocker in my hand, it is on other board!
            # bot_run47_scenario3
            turned_top_set_turn1 = True if self.turn1_nums[0] in self.turn2_nums and self.num_list.count(
                self.turn1_nums[1]) >= 2 else turned_top_set_turn1
            for num in self.turn1_nums:
                if self.num_list.count(num) >= 2:
                    turned_some_set_turn1 = True
                    break
        if not self.did_board_pair_on_turn2:
            turned_top_set_turn2 = True if self.num_list.count(self.turn2_nums[0]) >= 2 else False
            # If I have second set with top set blocker, then let's rate it top_set.
            # See bot_run25_scenario2_on_turn
            turned_top_set_turn2 = True if self.turn2_nums[0] in self.num_list and self.num_list.count(
                self.turn2_nums[1]) >= 2 else turned_top_set_turn2

            # Very similar to above but rather than top card blocker in my hand, it is on other board!
            # bot_run47_scenario3
            turned_top_set_turn2 = True if self.turn2_nums[0] in self.turn1_nums and self.num_list.count(
                self.turn2_nums[1]) >= 2 else turned_top_set_turn2
            for num in self.turn2_nums:
                if self.num_list.count(num) >= 2:
                    turned_some_set_turn2 = True
                    break
        
        return turned_top_set_turn1, turned_top_set_turn2, turned_some_set_turn1, turned_some_set_turn2

    def top_set_no_made_straight_or_flush_turn(self):
        turned_top_set_no_made_straight_or_flush_turn1 = False
        turned_some_set_no_made_straight_or_flush_turn1 = False
        turned_top_set_no_made_straight_or_flush_turn2 = False
        turned_some_set_no_made_straight_or_flush_turn2 = False
        
        if self.turned_top_set_turn1 and not self.did_flush_completed_on_turn1 and not self.did_straight_complete_on_turn1:
            turned_top_set_no_made_straight_or_flush_turn1 = True
        if self.turned_top_set_turn2 and not self.did_flush_completed_on_turn2 and not self.did_straight_complete_on_turn2:
            turned_top_set_no_made_straight_or_flush_turn2 = True
        if self.turned_some_set_turn1 and not self.did_flush_completed_on_turn1 and not self.did_straight_complete_on_turn1:
            turned_some_set_no_made_straight_or_flush_turn1 = True
        if self.turned_some_set_turn2 and not self.did_flush_completed_on_turn2 and not self.did_straight_complete_on_turn2:
            turned_some_set_no_made_straight_or_flush_turn2 = True

        if self.did_board_pair_on_turn1:
            turned_top_set_no_made_straight_or_flush_turn1, turned_some_set_no_made_straight_or_flush_turn1 = False, False
        if self.did_board_pair_on_turn2:
            turned_top_set_no_made_straight_or_flush_turn2, turned_some_set_no_made_straight_or_flush_turn2 = False, False

        return (turned_top_set_no_made_straight_or_flush_turn1, turned_some_set_no_made_straight_or_flush_turn1,
                turned_top_set_no_made_straight_or_flush_turn2, turned_some_set_no_made_straight_or_flush_turn2)

    def turned_flush_draw_on_turn(self):
        """
        This function will return:
        If I have the nut flush draw or some flush draw.
        """
        turned_nut_flush_draw_turn1 = False
        turned_nut_flush_draw_turn2 = False
        turned_some_flush_draw_on_turn1 = False
        turned_some_flush_draw_on_turn2 = False

        my_hand = list(map(list, zip(self.num_list, self.suit_list)))  # [[10, 'S'], [7, 'C'], ...]

        if self.is_flush_draw_on_turn1:
            if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn1[0][1]) >= 2:  # points to flush draw suit
                if self.list_of_nut_flush_draw_num_suit_on_turn1[0] in my_hand:
                    turned_nut_flush_draw_turn1 = True
                else:
                    turned_some_flush_draw_on_turn1 = True
            if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 2:
                if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn1[1][1]) >= 2:  # points to flush draw suit
                    if self.list_of_nut_flush_draw_num_suit_on_turn1[1] in my_hand:
                        turned_nut_flush_draw_turn1 = True
                    else:
                        turned_some_flush_draw_on_turn1 = True

        if self.is_flush_draw_on_turn2:
            if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn2[0][1]) >= 2:  # points to flush draw suit
                if self.list_of_nut_flush_draw_num_suit_on_turn2[0] in my_hand:
                    turned_nut_flush_draw_turn2 = True
                else:
                    turned_some_flush_draw_on_turn2 = True
            if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 2:
                if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn2[1][1]) >= 2:  # points to flush draw suit
                    if self.list_of_nut_flush_draw_num_suit_on_turn2[1] in my_hand:
                        turned_nut_flush_draw_turn2 = True
                    else:
                        turned_some_flush_draw_on_turn2 = True

        # Nullify if board paired or flush completed!
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turned_nut_flush_draw_turn1 = False
            turned_some_flush_draw_on_turn1 = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turned_nut_flush_draw_turn2 = False
            turned_some_flush_draw_on_turn2 = False

        # need this for other functions, nut flush draw should mark some flush draw be True as well
        turned_some_flush_draw_on_turn1 = True if turned_nut_flush_draw_turn1 else turned_some_flush_draw_on_turn1
        turned_some_flush_draw_on_turn2 = True if turned_nut_flush_draw_turn2 else turned_some_flush_draw_on_turn2

        return turned_nut_flush_draw_turn1, turned_nut_flush_draw_turn2, turned_some_flush_draw_on_turn1, turned_some_flush_draw_on_turn2

    def second_nut_flush_nums_and_suits(self):
        second_nut_flush_num_suit_turn1 = []
        second_nut_flush_num_suit_turn2 = []
        
        count = 1
        for combi in self.list_of_nut_flush_draw_num_suit_on_turn1:
            pot_second_nut_flush_num = combi[0]
            pot_second_nut_flush_suit = combi[1]
            while pot_second_nut_flush_num >= 2:
                pot_second_nut_flush_num = combi[0] - count
                if [pot_second_nut_flush_num, pot_second_nut_flush_suit] not in self.turn1 and [pot_second_nut_flush_num, pot_second_nut_flush_suit] not in self.turn2:
                    second_nut_flush_num_suit_turn1.append([pot_second_nut_flush_num, pot_second_nut_flush_suit])
                    count = 1
                    break
                else:
                    count += 1
        count = 1
        
        for combi in self.list_of_nut_flush_draw_num_suit_on_turn2:
            pot_second_nut_flush_num = combi[0]
            pot_second_nut_flush_suit = combi[1]
            while pot_second_nut_flush_num >= 2:
                pot_second_nut_flush_num = combi[0] - count
                if [pot_second_nut_flush_num, pot_second_nut_flush_suit] not in self.turn1 and [pot_second_nut_flush_num, pot_second_nut_flush_suit] not in self.turn2:
                    second_nut_flush_num_suit_turn2.append([pot_second_nut_flush_num, pot_second_nut_flush_suit])
                    count = 1
                    break
                else:
                    count += 1
        
        return second_nut_flush_num_suit_turn1, second_nut_flush_num_suit_turn2

    def turned_second_nut_flush_draw_turn(self):
        my_hand = list(map(list, zip(self.num_list, self.suit_list)))
        turned_second_nut_flush_draw_turn1 = True if any(combi in my_hand for combi in self.second_nut_flush_nums_and_suits_turn1) else False
        turned_second_nut_flush_draw_turn2 = True if any(combi in my_hand for combi in self.second_nut_flush_nums_and_suits_turn2) else False
        return turned_second_nut_flush_draw_turn1, turned_second_nut_flush_draw_turn2


    def turned_inside_straight_draw(self):
        """
        Below code was copied from fill_my_hand_flop...

        N.B. since inside straight draw is already very weak on turn, only consider the nutted one.
        i.e. I'll only consider the first three card of the turn.

        UNLESS, the first and second card are let's say 4 gaps away.
        so e.g. if second card is 4, and first card is 8 or higher, than can consider last three cards on the turn!
        """
        if 14 in self.num_list:
            self.num_list.append(1)

        turn1_inside_straight_draw = False
        turn2_inside_straight_draw = False

        # turn1_nums_combi = [self.turn1_nums[:3], self.turn1_nums[1:4]]
        # turn2_nums_combi = [self.turn2_nums[:3], self.turn2_nums[1:4]]
        # # See comment above, if third and second card are at least 4 spaces away from each other, then consider last three cards of turn
        # if self.turn1_nums[0] - self.turn1_nums[1] < 4:
        #     del turn1_nums_combi[1]
        # if self.turn2_nums[0] - self.turn2_nums[1] < 4:
        #     del turn2_nums_combi[1]

        turns_combi = [self.turn1_nums, self.turn2_nums]
        # for pos,turn_combi in enumerate(turns_combi):
        for pos,turn_nums in enumerate(turns_combi):
            if turn_nums[0] - turn_nums[1] == 1:  # 10 9
                if turn_nums[0] + 3 in self.num_list and turn_nums[0] + 2 in self.num_list:  # 13 12
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[0] + 3 in self.num_list and turn_nums[0] + 1 in self.num_list:  # 13 11
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[0] + 1 in self.num_list and turn_nums[1] - 2 in self.num_list:  # 11 7
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
            if turn_nums[1] - turn_nums[2] == 1 and turn_nums[0] - turn_nums[1] >= 4:
                if turn_nums[1] + 3 in self.num_list and turn_nums[1] + 2 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[1] + 3 in self.num_list and turn_nums[1] + 1 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[1] - 1 in self.num_list and turn_nums[2] - 2 in self.num_list:  # 8 7 and, 6 would make inside straight
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
            if turn_nums[0] - turn_nums[1] == 2:  # 10 8 ; I have 12 9 or 9 6
                if turn_nums[0] + 2 in self.num_list and turn_nums[1] + 1 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[0] - 1 in self.num_list and turn_nums[1] - 2 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
            if turn_nums[1] - turn_nums[2] == 2 and turn_nums[0] - turn_nums[1] >= 4:
                if turn_nums[1] + 2 in self.num_list and turn_nums[2] + 1 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[1] - 1 in self.num_list and turn_nums[2] - 2 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
            if turn_nums[0] - turn_nums[1] == 3:  # 10 7 ; I have 11 9, 11 8 (could add 9 6, but don't want to be dominated)
                if turn_nums[0] + 1 in self.num_list and turn_nums[0]-1 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[0] + 1 in self.num_list and turn_nums[0]-2 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
            if turn_nums[1] - turn_nums[2] == 3 and turn_nums[0] - turn_nums[1] >= 4:
                if turn_nums[1] + 2 in self.num_list and turn_nums[1]-1 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw
                if turn_nums[1] + 1 in self.num_list and turn_nums[2] + 1 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw

            # new_bot_run23_scenario5; Q 10 3 2 and I have 6 4 in my hand;
            # say second and third nums needs to be 4 or more away
            if turn_nums[1] - turn_nums[2] >= 4 and turn_nums[2] - turn_nums[3] == 1:
                if turn_nums[2] + 1 in self.num_list and turn_nums[2] + 3 in self.num_list:
                    turn1_inside_straight_draw = True if pos == 0 else turn1_inside_straight_draw
                    turn2_inside_straight_draw = True if pos == 1 else turn2_inside_straight_draw

        # Special case for AKQJ10; if there are 3 of them on the turn, and I have one of these 3 cards, and one of
        # the missing ones, then I have an inside straight draw to the nuts.
        # See comments of function - check for edge case
        top_five_cards = [14, 13, 12, 11, 10]
        if not turn1_inside_straight_draw:
            if sum(card in self.turn1_nums for card in top_five_cards) >= 3:
                missing_top_five = [card for card in top_five_cards if card not in self.turn1_nums]
                non_missing_top_five = [card for card in top_five_cards if card in self.turn1_nums]
                if any(card in self.num_list for card in missing_top_five) and any(card in self.num_list for card in non_missing_top_five):
                    turn1_inside_straight_draw = True
        if not turn2_inside_straight_draw:
            if all(card in top_five_cards for card in self.turn2_nums):
                missing_top_five = [card for card in top_five_cards if card not in self.turn2_nums]
                non_missing_top_five = [card for card in top_five_cards if card in self.turn2_nums]
                if any(card in self.num_list for card in missing_top_five) and any(card in self.num_list for card in non_missing_top_five):
                    turn2_inside_straight_draw = True

        # Similar to above bot_run60_scenario3
        # e.g. A K on board and I have any two of 10 11 12
        top_five_cards = [14, 13, 12, 11, 10]
        if not turn1_inside_straight_draw:
            if sum(num in top_five_cards for num in self.turn1_nums) == 2:
                top_five_cards_not_on_turn = [num >= 10 for num in top_five_cards if num not in self.turn1_nums]
                if sum(num in self.num_list for num in top_five_cards_not_on_turn) >= 2:
                    turn1_inside_straight_draw = True
        if not turn2_inside_straight_draw:
            if sum(num in top_five_cards for num in self.turn2_nums) == 2:
                top_five_cards_not_on_turn = [num >= 10 for num in top_five_cards if num not in self.turn2_nums]
                if sum(num in self.num_list for num in top_five_cards_not_on_turn) >= 2:
                    turn2_inside_straight_draw = True

        
        # Nullification board paired or flush complete
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turn1_inside_straight_draw = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turn2_inside_straight_draw = False

        if 1 in self.num_list:
            self.num_list.remove(1)
        
        return turn1_inside_straight_draw, turn2_inside_straight_draw

    def is_straight_flush_on_turn(self):
        straight_flush_turn1 = False
        straight_flush_turn2 = False
        num_suit_list_combined = list(map(list, zip(self.num_list, self.suit_list)))
        for two_card_combi in self.two_card_straight_flush_on_turn_combis:  # [[8, 'C'], [7, 'C']]
            if all(combi in num_suit_list_combined for combi in two_card_combi):
                straight_flush_turn1, straight_flush_turn2 = True, True

        # An edge case when there is 14 in turn_nums need to consider it as 1 as well
        # there is only one combination of straight flush with 1, namely 1 2 3 4 5
        # combis on turn_nums are 1 2 3, 1 2 4, 1 2 5, 1 3 4, 1 3 5, 1 4 5,
        clubs = [[14, 'C'], [5, 'C'], [4, 'C'], [3, 'C'], [2, 'C']]
        hearts = [[14, 'H'], [5, 'H'], [4, 'H'], [3, 'H'], [2, 'H']]
        diamonds = [[14, 'D'], [5, 'D'], [4, 'D'], [3, 'D'], [2, 'D']]
        spades = [[14, 'S'], [5, 'S'], [4, 'S'], [3, 'S'], [2, 'S']]
        suit_combis = [clubs, hearts, diamonds, spades]
        for suit_combi in suit_combis:
            if (sum(combi in self.turn1 for combi in suit_combi) == 3 or sum(combi in self.turn2 for combi in suit_combi)==3) and sum(combi in num_suit_list_combined for combi in suit_combi) == 2:
                straight_flush_turn1, straight_flush_turn2 = True, True
        return straight_flush_turn1, straight_flush_turn2

    def one_toned_turn(self):
        one_toned_turn1 = False
        one_toned_turn2 = False
        if self.AMHOF.flop1_one_toned and self.turn1_nums[0] >= self.AMHOF.flop1_nums[0]:
            one_toned_turn1 = True
        if self.AMHOF.flop2_one_toned and self.turn2_nums[0] >= self.AMHOF.flop2_nums[0]:
            one_toned_turn2 = True
        return one_toned_turn1, one_toned_turn2

    def turned_non_shared_nut_house_on_turn(self):
        turned_non_shared_nut_house_on_turn1 = False
        turned_non_shared_nut_house_on_turn2 = False
        if self.turn1_nums.count(self.turn1_nums[0]) == 2 and self.turn1_nums[0] in self.turn2_nums and self.turn1_nums[0] in self.num_list:
            if self.turn1_nums[2] in self.num_list or self.turn1_nums[3] in self.num_list:
                turned_non_shared_nut_house_on_turn1 = True
        if self.turn2_nums.count(self.turn2_nums[0]) == 2 and self.turn2_nums[0] in self.turn1_nums and self.turn2_nums[0] in self.num_list:
            if self.turn2_nums[2] in self.num_list or self.turn2_nums[3] in self.num_list:
                turned_non_shared_nut_house_on_turn2 = True
        return turned_non_shared_nut_house_on_turn1, turned_non_shared_nut_house_on_turn2

    def turned_trips_tcp_with_overcards(self):
        turned_trips_tcp_with_overcards_turn1 = False
        turned_trips_tcp_with_overcards_turn2 = False
        if self.turn1_nums[0] == self.turn1_nums[1] and self.turn1_nums[0] in self.num_list:
            if any(card > self.turn1_nums[2] for card in self.num_list):
                turned_trips_tcp_with_overcards_turn1 = True
        if self.turn2_nums[0] == self.turn2_nums[1] and self.turn2_nums[0] in self.num_list:
            if any(card > self.turn2_nums[2] for card in self.num_list):
                turned_trips_tcp_with_overcards_turn2 = True
        return turned_trips_tcp_with_overcards_turn1, turned_trips_tcp_with_overcards_turn2

    def turned_trips_tcp_with_three_or_more_overcards_turn(self):
        turned_trips_tcp_with_three_or_more_overcards_turn1 = True if self.turned_trips_tcp_with_overcards_turn1 and sum(num for num in self.num_list if num > self.turn1_nums[2]) >= 3 else False
        turned_trips_tcp_with_three_or_more_overcards_turn2 = True if self.turned_trips_tcp_with_overcards_turn2 and sum(num for num in self.num_list if num > self.turn2_nums[2]) >= 3 else False
        return turned_trips_tcp_with_three_or_more_overcards_turn1, turned_trips_tcp_with_three_or_more_overcards_turn2

    def turned_trips_tcp_with_four_or_more_overcards(self):
        """
        What I did later was remove the trips card; because if it is tcp of course one of the overcards
        will be the trips card, which should not count.
        """
        num_list_without_trips_card_turn1 = [num for num in self.num_list if num != self.turn1_nums[0]]
        num_list_without_trips_card_turn2 = [num for num in self.num_list if num != self.turn2_nums[0]]
        turned_trips_tcp_with_four_or_more_overcards_turn1 = True if self.turned_trips_tcp_with_overcards_turn1 and num_list_without_trips_card_turn1.count(num for num in self.num_list if num > self.turn1_nums[2]) >= 4 else False
        turned_trips_tcp_with_four_or_more_overcards_turn2 = True if self.turned_trips_tcp_with_overcards_turn2 and num_list_without_trips_card_turn2.count(num for num in self.num_list if num > self.turn2_nums[2]) >= 4 else False
        return turned_trips_tcp_with_four_or_more_overcards_turn1, turned_trips_tcp_with_four_or_more_overcards_turn2

    def turned_set_with_something_completed(self):
        turned_top_set_with_something_completed_turn1 = False
        turned_some_set_with_something_completed_turn1 = False
        turned_top_set_with_something_completed_turn2 = False
        turned_some_set_with_something_completed_turn2 = False
        if self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1:
            if self.turned_top_set_turn1:
                turned_top_set_with_something_completed_turn1 = True
            if self.turned_some_set_turn1:
                turned_some_set_with_something_completed_turn1 = True
        if self.did_flush_completed_on_turn2 or self.did_straight_complete_on_turn2:
            if self.turned_top_set_turn2:
                turned_top_set_with_something_completed_turn2 = True
            if self.turned_some_set_turn2:
                turned_some_set_with_something_completed_turn2 = True
        # Board pair is nullified in set functions
        return (turned_top_set_with_something_completed_turn1, turned_some_set_with_something_completed_turn1,
                turned_top_set_with_something_completed_turn2, turned_some_set_with_something_completed_turn2)
    
    def turned_nut_flush_draw_inside_straight_draw(self):
        turned_nut_flush_draw_inside_straight_draw_turn1 = True if self.turned_nut_flush_draw_turn1 and self.turned_inside_straight_draw_turn1 else False
        turned_nut_flush_draw_inside_straight_draw_turn2 = True if self.turned_nut_flush_draw_turn2 and self.turned_inside_straight_draw_turn2 else False
        return turned_nut_flush_draw_inside_straight_draw_turn1, turned_nut_flush_draw_inside_straight_draw_turn2

    def turned_second_nut_flush_draw_straight_draw_turn(self):
        turned_second_nut_flush_draw_straight_draw_turn1 = True if self.turned_second_nut_flush_draw_turn1 and self.turned_nut_straight_draw_turn1 else False
        turned_second_nut_flush_draw_straight_draw_turn2 = True if self.turned_second_nut_flush_draw_turn2 and self.turned_nut_straight_draw_turn2 else False
        return turned_second_nut_flush_draw_straight_draw_turn1, turned_second_nut_flush_draw_straight_draw_turn2

    def turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop(self):
        turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn1 = False
        turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn2 = False
        if self.turned_any_straight_draw_turn1 and self.turned_two_pair_with_top_pair_turn1 and self.did_straight_complete_on_turn1 and self.extra_information.get('checked_on_flop'):
            turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn1 = True
        if self.turned_any_straight_draw_turn2 and self.turned_two_pair_with_top_pair_turn2 and self.did_straight_complete_on_turn2 and self.extra_information.get('checked_on_flop'):
            turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn2 = True
        return turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn1, turned_straight_draw_two_pair_with_top_pair_open_straight_complete_checked_on_flop_turn2

    def turned_overpair_to_any_turn(self):
        # Find pairs in your hand
        pairs = [num for num in set(self.num_list) if self.num_list.count(num) == 2]
        # Check if any pair is higher than all turn cards
        turned_overpair_to_any_turn1 = True if any([num > self.turn1_nums[0] for num in pairs]) else False
        turned_overpair_to_any_turn2 = True if any([num > self.turn2_nums[0] for num in pairs]) else False
        return turned_overpair_to_any_turn1, turned_overpair_to_any_turn2


    def turned_nut_flush_draw_any_wrap(self):
        turned_nut_flush_draw_any_wrap_turn1 = True if self.turned_nut_flush_draw_turn1 and self.turned_some_wrap_draw_turn1 else False
        turned_nut_flush_draw_any_wrap_turn2 = True if self.turned_nut_flush_draw_turn2 and self.turned_some_wrap_draw_turn2 else False

        # No need to nullify - it is done in the individual parts function!
        return turned_nut_flush_draw_any_wrap_turn1, turned_nut_flush_draw_any_wrap_turn2

    def turned_top_set_some_flush_draw_turn(self):
        turned_top_set_some_flush_draw_turn1 = True if self.turned_top_set_turn1 and self.turned_some_flush_draw_on_turn1 else False
        turned_top_set_some_flush_draw_turn2 = True if self.turned_top_set_turn2 and self.turned_some_flush_draw_on_turn2 else False
        return turned_top_set_some_flush_draw_turn1, turned_top_set_some_flush_draw_turn2

    def nut_flush_draw_both_turns_different_suit(self):
        """Returns True if I have two nut flush draws on a given turn"""
        num_suit_list = list(map(list,zip(self.num_list, self.suit_list)))
        turned_double_nut_flush_draw_turn1 = True if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 2 and all(combi in num_suit_list for combi in self.list_of_nut_flush_draw_num_suit_on_turn1) else False
        turned_double_nut_flush_draw_turn2 = True if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 2 and all(combi in num_suit_list for combi in self.list_of_nut_flush_draw_num_suit_on_turn2) else False

        # Check that I actually have the flush draw
        if turned_double_nut_flush_draw_turn1:
            turned_double_nut_flush_draw_turn1 = True if sum(suit in self.suit_list for suit in self.list_of_nut_flush_draw_num_suit_on_turn1[0][1]) >= 2 and sum(suit in self.suit_list for suit in self.list_of_nut_flush_draw_num_suit_on_turn1[1][1]) >= 2 else False
        if turned_double_nut_flush_draw_turn2:
            turned_double_nut_flush_draw_turn2 = True if sum(suit in self.suit_list for suit in self.list_of_nut_flush_draw_num_suit_on_turn2[0][1]) >= 2 and sum(suit in self.suit_list for suit in self.list_of_nut_flush_draw_num_suit_on_turn2[1][1]) >= 2 else False

        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turned_double_nut_flush_draw_turn1 = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turned_double_nut_flush_draw_turn2 = False

        # Nullify if board paired
        turned_double_nut_flush_draw_turn1 = False if self.did_board_pair_on_turn1 else turned_double_nut_flush_draw_turn1
        turned_double_nut_flush_draw_turn2 = False if self.did_board_pair_on_turn2 else turned_double_nut_flush_draw_turn2
        return turned_double_nut_flush_draw_turn1, turned_double_nut_flush_draw_turn2

    def nut_flush_draw_top_set_straight_completed(self):
        turned_nut_flush_draw_top_set_straight_completed_turn1 = False
        turned_nut_flush_draw_top_set_straight_completed_turn2 = False
        if self.turned_nut_flush_draw_turn1 and self.turned_top_set_turn1:
            if self.did_straight_complete_on_turn1:
                turned_nut_flush_draw_top_set_straight_completed_turn1 = True
        if self.turned_nut_flush_draw_turn2 and self.turned_top_set_turn2:
            if self.did_straight_complete_on_turn2:
               turned_nut_flush_draw_top_set_straight_completed_turn2 = True
        return turned_nut_flush_draw_top_set_straight_completed_turn1, turned_nut_flush_draw_top_set_straight_completed_turn2

    def any_set_flush_draw_higher_straight_on_straight_completed_turn(self):
        turned_any_set_flush_draw_higher_straight_on_straight_completed_turn1 = True if self.did_straight_complete_on_turn1 and self.turned_some_flush_draw_on_turn1 and self.turned_some_set_turn1 and \
                                                                                        any([self.turned_any_straight_draw_turn1, self.turned_inside_straight_draw_turn1]) else False
        turned_any_set_flush_draw_higher_straight_on_straight_completed_turn2 = True if self.did_straight_complete_on_turn2 and self.turned_some_flush_draw_on_turn2 and self.turned_some_set_turn2 and \
                                                                                        any([self.turned_any_straight_draw_turn2, self.turned_inside_straight_draw_turn2]) else False
        
        return turned_any_set_flush_draw_higher_straight_on_straight_completed_turn1, turned_any_set_flush_draw_higher_straight_on_straight_completed_turn2

    def top_set_some_flush_draw_straight_completed(self):
        turned_top_set_some_flush_draw_straight_completed_turn1 = True if self.turned_top_set_turn1 and self.turned_some_flush_draw_on_turn1 and self.did_straight_complete_on_turn1 else False
        turned_top_set_some_flush_draw_straight_completed_turn2 = True if self.turned_top_set_turn2 and self.turned_some_flush_draw_on_turn2 and self.did_straight_complete_on_turn2 else False
        return turned_top_set_some_flush_draw_straight_completed_turn1, turned_top_set_some_flush_draw_straight_completed_turn2

    def nut_flush_or_wrap_draw_with_set_or_two_pair(self):
        # N.B. Nullification I'm pretty sure are done in the individual functions, so no need to do it here!
        turned_nut_flush_draw_some_set_no_straight_compl_turn1 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = False
        turned_nut_wrap_draw_some_set_turn1 = False
        turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = False

        turned_nut_flush_draw_some_set_no_straight_compl_turn2 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = False
        turned_nut_wrap_draw_some_set_turn2 = False
        turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = False

        turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn1 = False
        turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn2 = False

        # nut flush draw with some set and straight completed, OR with top two pair/top pair with another pair instead of set
        turned_nut_flush_draw_some_set_with_straight_compl_turn1 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = False
        turned_nut_flush_draw_some_set_with_straight_compl_turn2 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = False
        # turn 1
        if self.turned_nut_flush_draw_turn1 and self.turned_some_set_turn1:
            if not self.did_straight_complete_on_turn1:
                turned_nut_flush_draw_some_set_no_straight_compl_turn1 = True
            else:
                turned_nut_flush_draw_some_set_with_straight_compl_turn1 = True
        if self.turned_nut_flush_draw_turn1:
            if self.turned_top_two_pair_turn1 or self.turned_two_pair_with_top_pair_turn1:
                if not self.did_straight_complete_on_turn1:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = True
                else:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = True
            if self.turned_any_two_pair_in_my_hand_turn1:
                if self.did_straight_complete_on_turn1:
                    turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn1 = True
        if self.turned_nut_wrap_draw_turn1 and self.turned_some_set_turn1:
            turned_nut_wrap_draw_some_set_turn1 = True
        if self.turned_nut_wrap_draw_turn1:
            if self.turned_top_two_pair_turn1 or self.turned_two_pair_with_top_pair_turn1:
                turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = True

        # turn 2
        if self.turned_nut_flush_draw_turn2 and self.turned_some_set_turn2:
            if not self.did_straight_complete_on_turn2:
                turned_nut_flush_draw_some_set_no_straight_compl_turn2 = True
            else:
                turned_nut_flush_draw_some_set_with_straight_compl_turn2 = True
        if self.turned_nut_flush_draw_turn2:
            if self.turned_top_two_pair_turn2 or self.turned_two_pair_with_top_pair_turn2:
                if not self.did_straight_complete_on_turn2:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = True
                else:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = True
            if self.turned_any_two_pair_in_my_hand_turn2:
                if self.did_straight_complete_on_turn2:
                    turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn2 = True
        if self.turned_nut_wrap_draw_turn2 and self.turned_some_set_turn2:
            turned_nut_wrap_draw_some_set_turn2 = True
        if self.turned_nut_wrap_draw_turn2:
            if self.turned_top_two_pair_turn2 or self.turned_two_pair_with_top_pair_turn2:
                turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = True

        actual = turned_nut_flush_draw_some_set_no_straight_compl_turn1, turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1, \
               turned_nut_wrap_draw_some_set_turn1, turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1, turned_nut_flush_draw_some_set_no_straight_compl_turn2, \
               turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2, turned_nut_wrap_draw_some_set_turn2, turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2, \
               turned_nut_flush_draw_some_set_with_straight_compl_turn1, turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1, turned_nut_flush_draw_some_set_with_straight_compl_turn2, \
               turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2, turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn1, turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn2

        return actual

    def turned_any_wrap_and_any_flush_draw(self):
        turned_any_wrap_and_any_flush_gen_turn1 = True if self.turned_some_wrap_draw_turn1 and self.turned_some_flush_draw_on_turn1 else False
        turned_any_wrap_and_any_flush_gen_turn2 = True if self.turned_some_wrap_draw_turn2 and self.turned_some_flush_draw_on_turn2 else False
        # no need to Nullify, individual bits nullified in their functions already
        return turned_any_wrap_and_any_flush_gen_turn1, turned_any_wrap_and_any_flush_gen_turn2

    def nums_completing_nut_straight_on_turns_different_gen(self):
        if self.two_card_combi_completing_straight_on_turn1 and self.two_card_combi_completing_straight_on_turn2:
            if self.two_card_combi_completing_straight_on_turn1[0] == self.two_card_combi_completing_straight_on_turn2[
                0]:
                return False
            else:
                return True
        return None

    def turned_top_pair_with_overcards_that_do_not_complete_any_straight(self):
        """
        e.g. A 9 4 2 - a bit of a weird example because the straight is completed;
        I have A K Q J 10 7 in my hand.
        but the point is to check that my 10 J Q K do not complete any straight;
        so I'll want to check the gaps basically**
        """
        turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn1 = False
        turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn2 = False
        overcards_in_num_list_do_not_complete_straight_turn1 = 0
        overcards_in_num_list_do_not_complete_straight_turn2 = 0

        if not self.did_board_pair_on_turn1:
            if self.turn1_nums[0] in self.num_list:
                overcards = [num for num in self.num_list if num > self.turn1_nums[1]]
                if self.turn1_nums[1] - self.turn1_nums[2] >= 4 and overcards:  # gap of 4 guarantees no overcard completes straight
                    turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn1 = True
                    overcards_in_num_list_do_not_complete_straight_turn1 = len(overcards)

        if not self.did_board_pair_on_turn2:
            if self.turn2_nums[0] in self.num_list:
                overcards = [num for num in self.num_list if num > self.turn2_nums[1]]
                if self.turn2_nums[1] - self.turn2_nums[2] >= 4 and overcards:
                    turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn2 = True
                    overcards_in_num_list_do_not_complete_straight_turn2 = len(overcards)

        return (turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn1, overcards_in_num_list_do_not_complete_straight_turn1,
                turned_top_pair_with_overcards_that_do_not_complete_any_straight_turn2, overcards_in_num_list_do_not_complete_straight_turn2)
