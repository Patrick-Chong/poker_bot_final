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

    # 05:40
    # bot_run120_scenario1
    def test_bot_run_scenario1(self):
        """
        Spot where I should raise but it calls.

        I have nut straight on top, and hit house on the river on other river.
        Both were hit on the river, but I had nut straight on turn too on the one where I have nut straight on river,
        the nut straight just changed.


        ADDING:
        - If nothing completed on other turn where it paired on the river, and oppp was not aggressor -> GET IT IN on the river.
        - If opp was aggressor and anything completed and board not paired, GET IT IN ON THE river.

        - If I am IP and checked to me -> BET and get it in.
        Or if I am heads up, then just get it in too!
        """
        my_position = 5
        num_list = [14, 12, 11, 8, 4, 4]
        suit_list = ['H', 'D', 'H', 'D', 'C', 'D']
        big_blind = 0.1

        pot_size = 15.0
        total_pot_including_bets = 30.0
        guy_to_right_bet_size = 15.0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'orange', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: False, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 1.1086666666666667
        my_SPR_before_any_betting = 1.1086666666666667
        stack_tracker = {5: 16.63, 6: 6.84, 1: 41.04, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me = {6: 0.456, 1: 3.7359999999999998, 2: 0, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        flop1, flop2 = [[13, 'D'], [10, 'H'], [9, 'D']], [[10, 'D'], [8, 'H'], [4, 'S']]
        turn1, turn2 = [[13, 'D'], [10, 'H'], [9, 'D'], [6, 'S']], [[10, 'D'], [8, 'H'], [7, 'D'], [4, 'S']]
        river1, river2 = [[13, 'D'], [12, 'C'], [10, 'H'], [9, 'D'], [6, 'S']], [[10, 'D'], [8, 'H'], [8, 'S'], [7, 'D'], [4, 'S']]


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
