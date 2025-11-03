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
                      my_SPR_before_any_betting, has_it_been_three_bet,
                      no_players_in_pot, river1, river2, fold_tracker,
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me,
                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, bet_tracker):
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
                                                                                       am_i_in_position_to_bettor, pos_of_bettor_on_turn, bet_tracker)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run6_recent 29.10
    def test_detection_rec_scenario1(self):
        """
        Just want to check that I am BETTING on the river.

        It's a follow on from the flop and turn where I was aggressor and we have been heads up all the way through.

        Right, I am folding, which is NOT the right thing.
        """
        my_position = 4
        num_list = [11, 10, 8, 7, 7, 5]
        suit_list = ['H', 'D', 'S', 'C', 'D', 'H']
        big_blind = 0.4

        pot_size = 39
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: True, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 0.97
        my_SPR_before_any_betting = 0.97
        SPR_of_table_not_including_me = {4: 0, 5: 0.70, 6: 0,
                                         2: 0, 3: 0, }
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             }
        pos_of_bettor_on_turn = None
        bet_tracker = {3: False, 5: True, 6: False, 2: False, 4: False}

        flop1, flop2 = [[10, 'S'], [10, 'C'], [2, 'D']], [[6, 'C'], [5, 'C'], [4, 'H']]
        turn1, turn2 = [[10, 'S'], [10, 'C'], [3, 'H'], [2, 'D']], [[14, 'S'], [6, 'C'], [5, 'C'], [4, 'H']]
        river1, river2 = [[12, 'H'], [10, 'S'], [10, 'C'], [3, 'H'], [2, 'D']], [[14, 'S'], [6, 'C'], [6, 'S'], [5, 'C'], [4, 'H']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition
