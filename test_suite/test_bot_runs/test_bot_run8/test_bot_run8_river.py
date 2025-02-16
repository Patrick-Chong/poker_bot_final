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

    # bot_run8 - scenario1_nut_flush_on_river
    # 00:00 -> 00:25
    def test_bot_run_scenario1(self):
        """
        Did not detect that I had nut flush on river, and it checked.

        Nothing to do- logs say to fold on flop.

        From this I will log flop turn river to see that nothing is being misdetected.
        """
        guy_to_right_bet_size = 0
        pot_size = 0.9
        total_pot_including_bets = 0.9
        my_position = 5
        num_list = [14, 13, 12, 8, 7, 2]
        suit_list = ['S', 'S', 'H', 'D', 'C', 'H']
        big_blind = 2
        fold_tracker = {1:False, 2: False, 3: False, 4: False, 5:False, 6: False}

        flop1, flop2 = [[10,'D'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [4,'C']]
        turn1, turn2 = [[12,'D'], [10,'D'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [4,'C'], [2,'S']]
        river1, river2 = [[12,'D'], [10,'D'], [9,'C'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [8,'S'], [4,'C'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:4.5, 2: 9, 3: 9, 4: 1.3, 5:10, 6: 9.3}
        no_players_in_pot = 6
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                       flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run8 - scenario2_nut_flush_on_river_made_on_turn
    # 07:17 -> 08:02
    def test_bot_run_scenario2(self):
        """
        I made the nut flush on the turn, which was not detected.

        And on the river nothing changes, but it only detected that I had 'some' flush
        rather than the nut flush, from the logs.

        It does bet when I recreate the scenario - it must have misdetected the turn card.
        I am now printing and logging flop turn rivers, so I'll know if anything misdetected.
        """
        guy_to_right_bet_size = 0.65
        pot_size = 2.7
        total_pot_including_bets = 4
        my_position = 5
        num_list = [14, 13, 12, 11, 10, 8]
        suit_list = ['H', 'C', 'D', 'C', 'D', 'D']
        big_blind = 2
        fold_tracker = {1: False, 2: False, 3: True, 4: True, 5: False, 6: False}

        flop1, flop2 = [[5, 'H'], [4, 'S'], [3, 'H']], [[14, 'C'], [7, 'H'], [6, 'C']]
        turn1, turn2 = [[9, 'S'], [5, 'H'], [4, 'C'], [3, 'H']], [[14, 'C'], [7, 'H'], [6, 'C'], [3, 'C']]
        river1, river2 = [[9, 'S'], [5, 'H'], [4, 'C'], [4, 'S'], [3, 'H']], [[14, 'C'], [7, 'H'], [6, 'C'], [3, 'C'], [2, 'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 18
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1: 'orange', 2: 'green', 3: 'grey', 4: 'grey', 5: None, 6: None}
        SPR_of_table = {1: 4.5, 2: 9, 3: 9, 4: 1.3, 5: 10, 6: 9.3}
        no_players_in_pot = 4
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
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
                                                                        flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        assert action_on_river == 'BET'
        assert check_raise_hand_condition