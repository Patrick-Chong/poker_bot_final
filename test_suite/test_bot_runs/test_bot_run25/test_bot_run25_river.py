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

    # bot_run25 - scenario1
    # 06:15
    def test_bot_run_scenario1(self):
        """
        Checking that I fold, I think fold is good.

        I have trips on one board, but opp was betting on flop and turn, so adds are my trips is no good.
        And I have NOTHING on the other river.

        My bot does fold which is good.
        """
        guy_to_right_bet_size = 31.35
        pot_size = 32.4
        total_pot_including_bets = 63.75
        my_position = 1
        num_list = [14, 11, 10, 9, 8, 7]
        suit_list = ['H', 'D', 'D', 'C', 'C', 'C']
        big_blind = 0,6
        fold_tracker = {1:False, 2: False, 3: True, 4: True, 5:True, 6: True}

        flop1, flop2 = [[10,'D'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [4,'C']]
        turn1, turn2 = [[12,'D'], [10,'D'], [6,'C'], [3,'C']], [[12,'C'], [9,'S'], [4,'C'], [2,'S']]
        river1, river2 = [[13,'H'], [12,'S'], [8,'D'], [5,'H'], [3,'S']], [[14,'D'], [14,'C'], [13,'S'], [6,'D'], [5,'S']]
        extra_information = {'opp_bet_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 0.9
        my_SPR_before_any_betting = 1.7
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'grey', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:1.7, 2: 0, 3: 0, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                       flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition
