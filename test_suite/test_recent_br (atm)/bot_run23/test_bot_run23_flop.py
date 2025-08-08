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
        I have bottom set on a one-toned straight flop.

        Other flop is DRY and I have top pair that is above 10 (it's a K in this case).
        Can say A or K.

        Full-ring, I am second last to act (IP).

        CODING the above to BET.

        Checked to me, my_spr is very high (which means others is high too- code 10+ SPR), I should BET. (fold to any raise).

        Why am I betting?:
        - I am IP.
        - I have set, which is likely good, and top pair on dry board, which is likely good too.
        - Call it a semi-bluff
        """
        my_position = 5
        num_list = [14, 13, 6, 4, 4, 3]
        suit_list = ['C', 'H', 'C', 'H', 'C', 'S']
        big_blind = 0.1

        flop1, flop2 =[[13, 'C'], [9, 'S'], [5, 'H']], [[11, 'D'], [5, 'C'], [4, 'S']]
        biggest_bet = 0.0
        pot_size = 1.25
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 15.76
        my_SPR_before_any_betting = 15.76
        stack_tracker_start_of_street = {5: 19.7, 6: 18.4, 1: 0, 2: 15.0, 3: 11.1, 4: 17.0}
        stack_tracker_my_turn_on_flop = {5: 19.7, 6: 18.4, 1: 0, 2: 15.0, 3: 11.1, 4: 17.0}
        SPR_of_table_not_including_me = {6: 14.72, 1: 0.0, 2: 12.0, 3: 8.88, 4: 13.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = { 3: False, 1: False, 4: False, 6: False, 2: False}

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
