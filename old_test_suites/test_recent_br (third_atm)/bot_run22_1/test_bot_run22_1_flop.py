from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


class TestFlopScenarios:

    def set_up_fill_flop_ratings(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF

    def analyse_flop(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_flop1_summary, hand_ratings_flop2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor, bet_tracker):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, bet_tracker, no_players_in_pot,
                                                                                pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run22_1 15:31
    def test_bot_run_scenario1(self):
        """
        I have top set noth completed on a relatively dry board, other board straight completed I don't have anything on that board.

        But I am closing the action and there are 3 other people interested in the pot.

        SPR's are huge, I should definitely call.

        Okay, it is calling now :)

        TODO: bet_tracker I think isn't quite right, which makes no_players_to_act_ahead_of_me not quite right.
        I think it all works now, but I've added bet_tracker to logging and printing, so can verify now.
        """
        my_position = 2
        num_list = [13, 7, 7, 6, 3, 2]
        suit_list = ['H', 'S', 'C', 'D', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 =[[7, 'H'], [5, 'C'], [2, 'S']], [[12, 'S'], [11, 'D'], [9, 'C']]
        biggest_bet = 2.0
        pot_size = 3.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 4
        my_SPR = 25.75
        my_SPR_before_any_betting = 17.17
        SPR_of_table_not_including_me = {3: 80, 4: 0, 5: 0, 6: 40, 1: 40}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
        # action_on_flop = FOLD
        bet_tracker = {5: False, 3: True, 1: True, 4: False, 6: True}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition


# bot_run22_1 37:16
    def test_bot_run_scenario2(self):
        """
        I have top set tcp with 4 overcards.

        Other flop I have trips bcp with 4 overcards too.

        Only trips on both flops.

        Someone bet and I am IP to them.

        it's folding....
        """
        my_position = 5
        num_list = [14, 13, 12, 11, 7, 3]
        suit_list = ['D', 'H', 'C', 'S', 'D', 'H']
        big_blind = 0.4

        flop1, flop2 =[[9, 'C'], [3, 'S'], [3, 'C']], [[13, 'D'], [13, 'C'], [8, 'D']]
        biggest_bet = 10.8
        pot_size = 10.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 2.5
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {3: 0, 4: 0, 6: 21, 1: 2.2, 2:5}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'None', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False}
        # action_on_flop = FOLD
        bet_tracker = {1: False, 3: False, 2: True, 4: False, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition