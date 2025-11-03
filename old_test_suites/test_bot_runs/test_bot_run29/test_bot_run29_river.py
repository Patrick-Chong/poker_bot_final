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

    # bot_run28 - scenario1_rivered nut straight, board paired on other board check on flop turn river
    # I am last to act and i checked too. Should bet.
    # 14:09
    def test_bot_run_scenario1(self):
        """
        Betting as semi-bluff.

        If everyone checked on the turn and again on the river, I should 100% be betting
        if I have nut straight. 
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
