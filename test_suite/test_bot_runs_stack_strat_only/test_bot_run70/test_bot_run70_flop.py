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

    # bot_run60 36:49
    def test_bot_run_scenario1(self):
        """
        I have top set, one toned flop - believe it is one toned 10 7 3 rainbow.

        Other flop Q J 4 two clubs, I have no clubs but I have 10 9 and backdoor spades.
        Someone bet and I called. I should raise it.

        The combination of:
        - top set on one toned board +
        any of:
            - straight + flush draw
            - straight + backdoor flush draw

        COME BACK - I'm not actually so sure if getting it in is right, it feels right, but not sure.
        Getting it in with flush + straight draw on the other flop, yes 100% but with my weaker backdoor flush draw,
        not sure actually, I think calling is right.

        Actually no!!! I have top two pair on other flop too!; 100000% should get it in.

        Checking if it does get it in if I have open ended-straight draw + flush draw.
        NOPE, still only just calling, I think it should defo raise.
        It should defo get it in in both cases.


        ADDING:
        - I have top set on one toned straight flop
        - other flop open_ended straight with flush draw -> GET IT IN
        """
        my_position = 4
        num_list = [12, 11, 10, 10, 9, 3]
        suit_list = ['D', 'H', 'S', 'H', 'H', 'S']
        big_blind = 0.1

        flop1, flop2 = [[10, 'C'], [7, 'H'], [3, 'D']], [[12, 'S'], [11, 'C'], [4, 'C']]
        pot_size = 1.8
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 1.8
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'orange'}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 26.199999999999996
        my_SPR_before_any_betting = 26.199999999999996
        stack_tracker = {4: 47.16, 5: 0, 6: 3.64, 1: 8.88, 2: 0, 3: 13.06}
        SPR_of_table_not_including_me = {4: 0, 5: 0, 6: 0, 1: 4.933333333333334, 2: 0, 3: 7.2555555555555555}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # bot_run60 47:25
    def test_bot_run_scenario2(self):
        """
        I have nut straight with wrap re-draw one flop rainbow flop.
        Other flop, I have top two pairs with flush draw on straight completed flop.
        """
        my_position = 6
        num_list = [14, 10, 7, 6, 4, 3]
        suit_list = ['D', 'D', 'S', 'C', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[5, 'C'], [4, 'H'], [2, 'D']], [[14, 'S'], [4, 'C'], [2, 'C']]
        pot_size = 4.8
        total_pot_including_bets = 9.6
        guy_to_right_bet_size = 4.8
        has_it_been_three_bet = False
        player_plaques = {4: 'blue', 5: 'orange', 6: None, 1: 'blue', 2: 'grey', 3: 'grey'}
        chips_detection = {4: False, 5: True, 6: False, 1: False, 2: False, 3: True}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 12
        my_SPR_before_any_betting = 12
        stack_tracker = {4: 86.66, 5: 74, 6: 62.8, 1: 155.9, 2: 0, 3: 0}
        SPR_of_table_not_including_me = {4: 25, 5: 20, 6: 0, 1: 30, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# bot_run60 48:45
    def test_bot_run_scenario3(self):
        """
        I have flush above 10 one flop other flop is paired.
        Checked to me in position.
        I do not have any of the paired flop, but it being paired makes it
        harder for others to have it!

        I should BET as semi bluff.
        """
        my_position = 5
        num_list = [13, 11, 9, 9, 3, 2]
        suit_list = ['S', 'H', 'S', 'H', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [10, 'D'], [6, 'D']], [[14, 'H'], [13, 'H'], [2, 'H']]
        pot_size = 10.8
        total_pot_including_bets = 10.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'blue', 2: 'blue', 3: 'grey', 4: 'grey'}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR = 7.055555555555555
        my_SPR_before_any_betting = 7.055555555555555
        stack_tracker = {5: 76.2, 6: 206.31, 1: 118.2, 2: 169.29, 3: 13.29, 4: 112.59}
        SPR_of_table_not_including_me = {5: 7.055555555555555, 6: 19.102777777777778, 1: 10.944444444444445,
                                         2: 15.674999999999999, 3: 1.2305555555555554, 4: 10.424999999999999}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
