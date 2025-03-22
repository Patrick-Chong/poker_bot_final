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

    # bot_run38
    # 34:13
    def test_bot_run_scenario1(self):
        """
        I have absolute nut house on river1 but I checked.
        I did bet on turn which is great.

        Okay more recent code BETs as expected, so nothing to do.

        But against a bet is just calls - should be raising I have absolute nuts.

        It just so happens in another scenario I was coding up 'absolute_ovehouse'
        where e.g. board is 10 7 7 3 2 and I have 10 10 7 in my hand.

        Okay, the logic was such that it was being overridden, but now it's fixed and it will bet and get it
        in as expected!
        """
        guy_to_right_bet_size = 10
        pot_size = 9
        total_pot_including_bets = 9
        my_position = 6
        num_list = [14, 11, 11, 9, 5, 3]
        suit_list = ['S', 'H', 'C', 'S', 'S', 'C']
        big_blind = 0.1
        fold_tracker = {1:True, 2: True, 3: True, 4: True, 5:False, 6: False}

        flop1, flop2 = [[5,'D'], [5,'C'], [3,'H']], [[14,'D'], [12,'D'], [6,'S']]
        turn1, turn2 = [[11,'S'], [5,'D'], [5,'C'], [3,'H']], [[14,'D'], [12,'D'], [6,'S'], [2,'S']]
        river1, river2 = [[11,'S'], [5,'D'], [5,'C'], [3,'H'], [3,'D']], [[14,'D'], [12,'D'], [6,'S'], [2,'S'], [2,'D']]
        extra_information = {'checked_on_turn':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 2.3
        my_SPR_before_any_betting = 2.3
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:0.5, 6: 2.3}
        no_players_in_pot = 2
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_river == 'BET'
        assert check_raise_hand_condition


