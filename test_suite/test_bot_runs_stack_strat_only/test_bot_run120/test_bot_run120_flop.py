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

    # bot_run120 20:14
    def test_bot_run_scenario1(self):
        """
        Edge case this one, it was full ring, then someone last to act fake-bet, but when
        it comes round to me, it BETs because I am 'in-position', but actually with new
        code it shouldn't because I check if we are heads up, then I am IP only if
        no_players_to_act_ahead_of_me==0.

        It was BETTING to semi-bluff, which is not terrible.

        Nope it is still betting, I thought after the above chnage it wouldn't, but this is
        recorded quite recently so it would have the latest code.

        AHHH it's because it is a fake BET. So the plaque is still orange.

        I think one semi-bluff if okay, BUT DON'T DO IT AGAIN ON THE NEXT STREET!

        Flop is OKAY, but TURN bet I don't understnad because then I am not IP, and in the logs
        it says so too, so why is it betting? - will create a scenario.

        Ahh because it is heads up.
        """
        my_position = 3
        num_list = [14, 12, 11, 7, 6, 3]
        suit_list = ['S', 'S', 'C', 'D', 'D', 'D']
        big_blind = 0.4

        flop1, flop2 = [[10, 'D'], [9, 'S'], [6, 'S']], [[14, 'H'], [8, 'H'], [2, 'H']]
        pot_size = 3.0
        total_pot_including_bets = 3.4
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'orange', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: True, 5: False, 6: True, 1: True, 2: True, 3: False}
        chips_detection = {3: False, 4: False, 5: True, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 16.294117647058822
        my_SPR_before_any_betting = 16.294117647058822
        stack_tracker = {3: 55.4, 4: 0, 5: 105.94, 6: 0, 1: 0, 2: 0}
        SPR_of_table_not_including_me = {3: 0, 4: 0.0, 5: 31.158823529411766, 6: 0.0, 1: 0.0, 2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

# bot_run120 21:03
    def test_bot_run_scenario2(self):
        """
        I am betting on top two pair one board, and second nut flush draw other board IP chcked to me
        full ring table - I don't hate it but I don't love it either.

        I need to change it to only do this with a set, I think since then I have changed it
        to remove made_hand_but_pot_dominated from SEMI-Bluffing, I think heads up or three ways
        I can do this, but not full ring. TOO RISKY.

        It's still betting.

        I actually don't hate it, doing it IP. It is flowing through the blanked SEMI-bluff code.
        Can change it later. Left a note in the code.
        """
        my_position = 5
        num_list = [13, 11, 6, 5, 3, 2]
        suit_list = ['C', 'S', 'S', 'C', 'H', 'C']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [7, 'C'], [4, 'S']], [[13, 'D'], [11, 'H'], [5, 'S']]
        pot_size = 10.8
        total_pot_including_bets = 10.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'blue', 3: 'grey', 4: 'grey'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR = 5.250925925925926
        my_SPR_before_any_betting = 5.250925925925926
        stack_tracker = {5: 56.71, 6: 25.4, 1: 132122.0, 2: 54.21, 3: 95.78, 4: 99.86}
        SPR_of_table_not_including_me = {5: 0, 6: 2.3518518518518516, 1: 12233.518518518518, 2: 5.019444444444444,
                                         3: 8.868518518518519, 4: 9.246296296296295}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition