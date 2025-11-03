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
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me):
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
                                                                                       my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 2:24
    # bot_run82 scenario1
    def test_bot_run_scenario1(self):
        """

        """
        my_position = 6
        num_list = [13, 10, 8, 5, 3, 2]
        suit_list = ['S', 'S', 'S', 'C', 'C', 'C']
        big_blind = 0.2

        pot_size = 210.0
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 210.0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'orange', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 0.19323809523809524
        my_SPR_before_any_betting = 0.19323809523809524
        stack_tracker = {6: 40.58, 1: 43.43, 2: 0, 3: 0, 4: 0, 5: 0}
        SPR_of_table_not_including_me = {1: -1.7731904761904762, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'CALL'}
        flop1, flop2 = [[14, 'C'], [7, 'H'], [4, 'D']], [[13, 'D'], [11, 'C'], [6, 'H']]
        turn1, turn2 = [[14, 'C'], [7, 'H'], [5, 'H'], [4, 'D']], [[13, 'D'], [11, 'C'], [6, 'H'], [2, 'H']]
        river1, river2 = [[14, 'C'], [11, 'S'], [7, 'H'], [5, 'H'], [4, 'D']], [[14, 'S'], [13, 'D'], [11, 'C'], [6, 'H'], [2, 'H']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

    # 3:42
    # bot_run82 scenario2
    def test_bot_run_scenario2(self):
        """
        It didn't happen, but I want to check that I do call on the river if
        opponent had BET.

        Nope I am folding, I shoudl defo call.
        I was aggressor on turn, and I have nut house with overhouse avail one river,
        otherwise I hit some flush that wasn't there on the turn.

        It is heads up, I checked to opponent who has position.
        """
        my_position = 5
        num_list = [13, 10, 6, 5, 5, 3]
        suit_list = ['D', 'D', 'H', 'S', 'D', 'S']
        big_blind = 0.2

        pot_size = 13.5
        total_pot_including_bets = 13.5
        guy_to_right_bet_size = 13.5
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: True, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 2.588148148148148
        my_SPR_before_any_betting = 2.588148148148148
        stack_tracker = {5: 34.94, 6: 39.89, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me = {5: 0, 6: 2.954814814814815, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}
        flop1, flop2 = [[11, 'D'], [10, 'C'], [10, 'S']], [[14, 'H'], [6, 'S'], [2, 'H']]
        turn1, turn2 = [[11, 'D'], [10, 'C'], [10, 'S'], [7, 'C']], [[14, 'H'], [8, 'S'], [6, 'S'], [2, 'H']]
        river1, river2 = [[13, 'H'], [11, 'D'], [10, 'C'], [10, 'S'], [7, 'C']], [[14, 'H'], [11, 'S'], [8, 'S'], [6, 'S'], [2, 'H']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'CALL'
        assert not check_raise_hand_condition