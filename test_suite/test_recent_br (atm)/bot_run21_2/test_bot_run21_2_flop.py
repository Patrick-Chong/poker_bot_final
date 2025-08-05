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

    # bot_run21_2 14:06
    def test_bot_run_scenario1(self):
        """
        I have to two pair above ten on both flops, one rainbow one has flush draw that I don't have.

        It has been three-bet and I am getting it in?

        I would have actually won it in this case, but I don't want to get it in for sure.
        CALL at most, but preferably fold.
        And set has you in pretty bad shape, especially if it's a set with one of the two cards
        where you have top two pairs.

        Right... it is because pot size and biggest bet are not being detected correctly; rather than
        the analysis saying to 3-bet which I kinda knew it doesn't.
        """
        my_position = 3
        num_list = [12, 10, 8, 6, 6, 2]
        suit_list = ['H', 'H', 'C', 'H', 'D', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [10, 'S'], [4, 'C']], [[12, 'C'], [10, 'D'], [7, 'H']]
        biggest_bet = 1.3000000000000007
        pot_size = 1.25
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 66.31
        my_SPR_before_any_betting = 68.96
        stack_tracker_start_of_street = {2: 86.2, 3: 20.7, 4: 0, 5: 4719.0, 6: 65.5, 1: 6.9}
        stack_tracker_my_turn_on_flop = {2: 86.2, 3: 20.7, 4: 0, 5: 4719.0, 6: 65.5, 1: 5.6}
        SPR_of_table_not_including_me = {3: 16.56, 4: 0.0, 5: 3775.2, 6: 52.4, 1: 5.52}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1}
        # action_on_flop = FOLD
        bet_tracker = {5: False, 3: False, 1: True, 4: False, 6: False}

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
