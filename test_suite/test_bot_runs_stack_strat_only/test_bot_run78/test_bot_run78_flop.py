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
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run78 04:45
    def test_bot_run_scenario1(self):
        """
        This is just to show an example of both pot_size and total_pot_size_incl bets
        being misdetected at 3.2.

        I've noticed a lot of the time if it is misdetected it is 3.2, otherwise once I remember
        it being 1.6.
        So for now set it to 3.2 and log it!

        FOR NOW, I will only add it to the flop, if I add it to turn and river and a bigger pot size and total_bet
        is misdetected it could be bad if I set it to 3.2.

        I will set both pot_size and total_pot_size to 3.2 if no chips detected, i.e. if not one bet.
        """
        my_position = 5
        num_list = [14, 14, 12, 11, 8, 3]
        suit_list = ['S', 'C', 'H', 'H', 'S', 'H']
        big_blind = 0.2

        flop1, flop2 = [[12, 'S'], [8, 'D'], [8, 'C']], [[9, 'C'], [4, 'C'], [3, 'D']]
        #########  WARNING:  pot_size detected as 0 ##########################

