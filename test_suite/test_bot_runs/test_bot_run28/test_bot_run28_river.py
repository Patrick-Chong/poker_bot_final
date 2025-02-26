from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import (FillMyHandOnRiver)
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


class TestFlopScenarios:

    def set_up_fill_river_ratings(self, num_list, suit_list, river1, river2, my_position, extra_information):
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        (hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary,
         hand_ratings_river2_summary) = AMHOR.my_hand_ratings_on_both_rivers()
        return hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary

    def analyse_river(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                      hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                      extra_information, no_players_to_act_ahead_of_me, my_SPR,
                      my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                      no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                                                                       AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                       hand_ratings_river1, hand_ratings_river2,
                                                                                       hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                       has_it_been_three_bet, no_players_in_pot,
                                                                                       my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run28 - scenario1_rivered_some_straight_and_trips on ob, checked on turn, I am IP, should bet
    # 20:16
    def test_bot_run_scenario1(self):
        """
        Just to confirm that if we get bet into, I would call it.
        """
        guy_to_right_bet_size = 0
        pot_size = 10.8
        total_pot_including_bets = 0.8
        my_position = 6
        num_list = [14, 9, 8, 7, 6, 2]
        suit_list = ['H', 'H', 'D', 'C', 'S', 'C']
        big_blind = 2
        fold_tracker = {1:True, 2: True, 3: True, 4: True, 5:False, 6: False}

        flop1, flop2 = [[9,'C'], [4,'H'], [3,'H']], [[10,'D'], [8,'S'], [5,'C']]
        turn1, turn2 = [[11,'S'], [9,'C'], [4,'H'], [3,'H']], [[13,'H'], [10,'D'], [8,'S'], [5,'C']]
        river1, river2 = [[11,'S'], [9,'C'], [9,'D'], [4,'H'], [3,'H']], [[13,'H'], [10,'D'], [8,'S'], [6,'C'], [5,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 6.5
        my_SPR_before_any_betting = 6.5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:6.5, 6: 5}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                       flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run28 - scenario2_rivered_overhouse_checked_on_turn
    # 20:16
    def test_bot_run_scenario2(self):
        """
        Rivered overhouse but folded when it was not 3-bet on river.
        Now calling it.
        """
        guy_to_right_bet_size = 10
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 6
        num_list = [12, 12, 11, 7, 6, 6]
        suit_list = ['H', 'D', 'D', 'H', 'S', 'D']
        big_blind = 0.6
        fold_tracker = {1: True, 2: False, 3: False, 4: True, 5: False, 6: False}

        flop1, flop2 = [[9, 'C'], [4, 'H'], [3, 'H']], [[10, 'D'], [8, 'S'], [5, 'C']]
        turn1, turn2 = [[11, 'S'], [9, 'C'], [4, 'H'], [3, 'H']], [[13, 'H'], [10, 'D'], [8, 'S'], [5, 'C']]
        river1, river2 = [[11, 'H'], [9, 'H'], [8, 'S'], [7, 'C'], [4, 'C']], [[14, 'H'], [12, 'S'], [3, 'S'], [3, 'D'], [2, 'S']]
        extra_information = {'checked_on_turn': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 25
        my_SPR_before_any_betting = 25
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: 'blue', 3: 'blue', 4: 'orange', 5: 'grey', 6: None}
        SPR_of_table = {1: 0, 2: 25, 3: 25, 4: 0, 5: 25, 6: 25}
        no_players_in_pot = 4
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                        my_position, num_list, suit_list, big_blind,
                                                                        hand_ratings_river1, hand_ratings_river2,
                                                                        hand_ratings_river1_summary,
                                                                        hand_ratings_river2_summary,
                                                                        extra_information,
                                                                        no_players_to_act_ahead_of_me, my_SPR,
                                                                        my_SPR_before_any_betting,
                                                                        has_it_been_three_bet, player_plaques,
                                                                        SPR_of_table,
                                                                        no_players_in_pot, total_pot_including_bets,
                                                                        river1, river2, fold_tracker,
                                                                        flop1, flop2, turn1, turn2,
                                                                        SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

    # bot_run28 - scenario3_rivered_nut_house_with_overhouse_avail
    # 56:40
    def test_bot_run_scenario3(self):
        """
        Checked on the turn and I hit nut house with overhouse avail, last to act someone bet, no 3-bet.
        I folded, should have called.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 6
        num_list = [14, 13, 12, 9, 8, 4]
        suit_list = ['H', 'S', 'D', 'D', 'D', 'C']
        big_blind = 0.6
        fold_tracker = {1: True, 2: False, 3: False, 4: True, 5: False, 6: False}

        flop1, flop2 = [[9, 'C'], [4, 'H'], [3, 'H']], [[10, 'D'], [8, 'S'], [5, 'C']]
        turn1, turn2 = [[11, 'S'], [9, 'C'], [4, 'H'], [3, 'H']], [[13, 'H'], [10, 'D'], [8, 'S'], [5, 'C']]
        river1, river2 = [[11, 'H'], [9, 'H'], [8, 'S'], [7, 'C'], [4, 'C']], [[14, 'H'], [12, 'S'], [3, 'S'],
                                                                               [3, 'D'], [2, 'S']]
        extra_information = {'checked_on_turn': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 25
        my_SPR_before_any_betting = 25
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: 'blue', 3: 'blue', 4: 'orange', 5: 'grey', 6: None}
        SPR_of_table = {1: 0, 2: 25, 3: 25, 4: 0, 5: 25, 6: 25}
        no_players_in_pot = 4
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                        my_position, num_list, suit_list, big_blind,
                                                                        hand_ratings_river1, hand_ratings_river2,
                                                                        hand_ratings_river1_summary,
                                                                        hand_ratings_river2_summary,
                                                                        extra_information,
                                                                        no_players_to_act_ahead_of_me, my_SPR,
                                                                        my_SPR_before_any_betting,
                                                                        has_it_been_three_bet, player_plaques,
                                                                        SPR_of_table,
                                                                        no_players_in_pot, total_pot_including_bets,
                                                                        river1, river2, fold_tracker,
                                                                        flop1, flop2, turn1, turn2,
                                                                        SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition