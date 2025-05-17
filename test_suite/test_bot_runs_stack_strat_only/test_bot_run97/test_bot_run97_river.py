from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import (FillMyHandOnRiver)
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


class TestFlopScenarios:

    def set_up_fill_river_ratings(self, num_list, suit_list, river1, river2, my_position, extra_information):
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        (hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary,
         hand_ratings_river2_summary) = AMHOR.my_hand_ratings_on_both_rivers()
        return hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary

    def analyse_river(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                      hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                      extra_information, no_players_to_act_ahead_of_me, my_SPR,
                      my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                      no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me,
                      am_i_in_position_to_bettor):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2, AMHOF, AMHOT, AMHOR)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                                                                       AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                       hand_ratings_river1, hand_ratings_river2,
                                                                                       hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                       has_it_been_three_bet, no_players_in_pot,
                                                                                       my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                                                                       am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 36:49
    # bot_run97_scenario1
    def test_bot_run_scenario1(self):
        """
        This is a great scenario of when I have stuff that is weaker and nullified but likely good,
        depending on the play.

        e.g.
        - Nut straight on board pair river
        - nut flush on board paired river

        Adding:
        - Adding above two situations so that I can use and implement them.
        - Actually, I have some house, was aggressor on turn and opp's SPR is < 50%, should BET it.
        ADDING: should auto bet if I have any sort of house or flush if heads up and opp SPR <= 50%
        """
        my_position = 4
        num_list = [14, 10, 7, 6, 3, 2]
        suit_list = ['D', 'D', 'S', 'S', 'C', 'H']
        big_blind = 0.1

        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'blue', 1: 'blue', 2: 'grey', 3: 'grey'}
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR = 23.522222222222222
        my_SPR_before_any_betting = 23.522222222222222
        stack_tracker = {4: 42.34, 5: 7.2, 6: 0.72, 1: 9.33, 2: 10.51, 3: 3.93}
        SPR_of_table_not_including_me = {4: 0, 5: 4.0, 6: 0.39999999999999997, 1: 5.183333333333334,
                                         2: 5.838888888888889, 3: 2.1833333333333336}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}
        flop1, flop2 = [[12, 'D'], [10, 'H'], [2, 'D']], [[12, 'C'], [5, 'D'], [3, 'H']]
        turn1, turn2 = [[12, 'D'], [10, 'H'], [10, 'C'], [2, 'D']], [[12, 'C'], [5, 'D'], [4, 'D'], [3, 'H']]
        river1, river2 = [[13, 'D'], [12, 'D'], [10, 'H'], [10, 'C'], [2, 'D']], [[12, 'C'], [5, 'D'], [5, 'S'], [4, 'D'], [3, 'H']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

    # 47:42
    # bot_run97_scenario2
    def test_bot_run_scenario2(self):
        """
        I bet on turn with nut straight, opponent called (heads up). Other board paired bottom card.

        Nothing changes on river, I still have nut straight, checked to me -> BET
        """
        my_position = 6
        num_list = [14, 11, 9, 7, 5, 4]
        suit_list = ['S', 'D', 'H', 'D', 'S', 'H']
        big_blind = 0.1

        pot_size = 4.2
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: True, 2: True, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 32.800000000000004
        my_SPR_before_any_betting = 32.800000000000004
        stack_tracker = {6: 45.92, 1: 0, 2: 0, 3: 13.3, 4: 18.04, 5: 6.45}
        SPR_of_table_not_including_me = {6: 0, 1: 0.0, 2: 0.0, 3: 9.500000000000002, 4: 12.885714285714286,
                                         5: 4.607142857142858}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}
        flop1, flop2 = [[7, 'C'], [6, 'S'], [3, 'H']], [[13, 'S'], [8, 'S'], [2, 'D']]
        turn1, turn2 = [[12, 'H'], [7, 'C'], [6, 'S'], [3, 'H']], [[13, 'S'], [8, 'S'], [8, 'C'], [2, 'D']]
        river1, river2 = [[12, 'H'], [7, 'C'], [6, 'S'], [3, 'H'], [2, 'S']], [[13, 'S'], [9, 'C'], [8, 'S'], [8, 'C'], [2, 'D']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

    # 42:09
    # bot_run97_scenario3
    def test_bot_run_scenario3(self):
        """
        This is a multi-street play.

        It's heads up from flop, I am OOP.
        I have nut straight on flop but nothing on other board, he bets I call the flop.
        Flush completes on that board, and other board straight completes. He checks on turn and so do I.
        On river nothing changes, he checks, I check.
        I should BET on the river, he clearly DOES NOT have flush.
        And doesn't have straight on other board since he would definitely have BET.

        It is currently check folding, but should BET.

        This will need to be coded where flush completed function!
        """
        my_position = 2
        num_list = [14, 9, 8, 6, 5, 2]
        suit_list = ['S', 'C', 'H', 'C', 'S', 'H']
        big_blind = 0.1

        pot_size = 4.5
        total_pot_including_bets = 4.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: True, 4: True, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 9.715555555555556
        my_SPR_before_any_betting = 9.715555555555556
        stack_tracker = {2: 43.72, 3: 0, 4: 0, 5: 14.46, 6: 0, 1: 0}
        SPR_of_table_not_including_me = {2: 0, 3: 0.0, 4: 0.0, 5: 3.2133333333333334, 6: 0.0, 1: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}
        flop1, flop2 = [[7, 'D'], [4, 'H'], [3, 'D']], [[9, 'S'], [6, 'H'], [2, 'C']]
        turn1, turn2 = [[13, 'D'], [7, 'D'], [4, 'H'], [3, 'D']], [[9, 'S'], [7, 'S'], [6, 'H'], [2, 'C']]
        river1, river2 = [[13, 'D'], [9, 'H'], [7, 'D'], [4, 'H'], [3, 'D']], [[11, 'C'], [9, 'S'], [7, 'S'], [6, 'H'], [2, 'C']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition