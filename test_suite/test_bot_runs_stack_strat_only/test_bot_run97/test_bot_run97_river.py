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
        my_position = 6
        num_list = [13, 13, 10, 10, 6, 4]
        suit_list = ['H', 'C', 'H', 'D', 'H', 'D']
        big_blind = 0.1

        pot_size = 7.5
        total_pot_including_bets = 7.5
        guy_to_right_bet_size = 10
        has_it_been_three_bet = True
        player_plaques = {5: 'grey', 6: None, 1: 'blue', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: False, 2: True, 3: True, 4: True, 5: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3.3
        my_SPR_before_any_betting = 3.3
        stack_tracker = {5: 0, 6: 8.45, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me ={5: 0, 6: 3.1, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0}
        am_i_in_position_to_bettor =False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False, 'checked_on_turn': False, 'my_on_river_action': 'BET'}

        flop1, flop2 = [[12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [7, 'H'], [5, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [7, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'],  [7, 'H'], [5, 'S']]
        # Scenario1
        river1, river2 = [[13, 'S'], [12, 'C'], [7, 'D'], [4, 'D'], [3, 'H']], [[9, 'H'], [8, 'C'],  [7, 'H'], [5, 'S'], [4, 'C']]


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
