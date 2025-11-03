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

    # bot_run32 - scenario1
    # 1:12
    def test_bot_run_scenario1(self):
        """
        Expected play was done by bot but testing other scenarios.

        I hit nut straight one turn, and nothing on other board.
        But it was checked on the turn, and flop.
        I am first to act with 3 others ahead of me to act.

        The bot bet out.

        Nice, I tested if someone bet, I would call and if someone 3-bet I would fold.
        """
        guy_to_right_bet_size = 2.4
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 1
        num_list = [11, 11, 5, 5, 4, 3]
        suit_list = ['H', 'C', 'S', 'H', 'S', 'S']
        big_blind = 0.6
        fold_tracker = {1:False, 2: False, 3: True, 4: True, 5:False, 6: False}

        flop1, flop2 = [[12,'C'], [9,'D'], [2,'S']], [[8,'S'], [8,'C'], [7,'H']]
        turn1, turn2 = [[14,'C'], [12,'C'], [9,'D'], [2,'S']], [[10,'C'], [8,'S'], [8,'C'], [7,'H']]
        river1, river2 = [[14,'C'], [12,'C'], [9,'D'], [3,'D'], [2,'S']], [[14,'D'], [10,'C'], [8,'S'], [8,'C'], [7,'H']]
        extra_information = {'checked_on_turn':True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 50
        my_SPR_before_any_betting = 50
        has_it_been_three_bet = True
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 23, 3: 0, 4: 0, 5:20, 6: 25}
        no_players_in_pot = 4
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


