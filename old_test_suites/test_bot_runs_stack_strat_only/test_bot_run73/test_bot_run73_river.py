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

    # 8:47
    # bot_run74 scenario1
    def test_bot_run_scenario1(self):
        """
        Not sure why I am calling a BET on the river, I have nothing.

        Yepp, somewhere in the river analysis I checked if I had made a flush instead of whether a flush had
        completed on the river, which is why it was calling because a flush did complete and I did not have a flush!
        """
        my_position = 4
        num_list = [14, 10, 10, 9, 8, 6]
        suit_list = ['C', 'H', 'C', 'S', 'D', 'D']
        big_blind = 0.2

        pot_size = 4.8
        total_pot_including_bets = 4.8
        guy_to_right_bet_size = 4.8
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 8.15
        my_SPR_before_any_betting = 8.15
        stack_tracker = {4: 39.12, 5: 39.76, 6: 0, 1: 0, 2: 0, 3: 18.92}
        SPR_of_table_not_including_me ={4: 8.15, 5: 8.283333333333333, 6: 0.0, 1: 0.0, 2: 0.0, 3: 3.9416666666666673}
        am_i_in_position_to_bettor =False
        fold_tracker = {4: False, 5: False, 6: True, 1: True, 2: True, 3: True}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True, 'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True, 'my_on_river_action': 'CALL'}
        flop1, flop2 = [[7, 'S'], [5, 'C'], [3, 'S']], [[14, 'D'], [11, 'H'], [9, 'H']]
        turn1, turn2 = [[14, 'H'], [7, 'S'], [5, 'C'], [3, 'S']], [[14, 'D'], [12, 'D'], [11, 'H'], [9, 'H']]
        river1, river2 = [[14, 'H'], [7, 'S'], [5, 'C'], [3, 'S'], [3, 'D']], [[14, 'D'], [12, 'D'], [11, 'H'], [9, 'H'], [6, 'H']]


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
