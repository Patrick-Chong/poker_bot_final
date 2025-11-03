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

    # dr18 16:24
    def test_detection_rec_scenario1(self):
        """
        Just want to check that I am calling down on the river.

        Yes, it is in fact betting over the bet, but that's because of SPR.

        Damn, it's folding if SPR's are higher. It should not fold.

        N.B. In the real game SPR was shallow and I checked and it does CALL or rather just BET's.
        In this imaginary scenario it is the same but I am making SPR's higher, to make sure that
        I am calling a BET.
        """
        my_position = 1
        num_list = [14, 9, 6, 5, 4, 3]
        suit_list = ['D', 'C', 'D', 'C', 'H', 'H']
        big_blind = 0.4

        pot_size = 36.4
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: False, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 1.1
        my_SPR_before_any_betting = 2
        SPR_of_table_not_including_me = {4: 7, 5: 0.5, 6: 0,
                                         2: 0, 3: 0.5}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             }
        pos_of_bettor_on_turn = 5
        bet_tracker = {3: False, 5: True, 6: False, 2: False, 4: False}

        flop1, flop2 = [[13, 'D'],[11, 'S'], [5, 'D']],[[7, 'D'], [5, 'H'], [2, 'H']]
        turn1, turn2 = [[13, 'D'],[11, 'S'], [5, 'D'], [4, 'D']],[[14, 'S'], [7, 'D'], [5, 'H'], [2, 'H']]
        river1, river2 = [[13, 'D'], [13, 'D'], [11, 'S'], [5, 'D'], [4, 'D']],[[14, 'S'], [7, 'D'], [5, 'H'], [5, 'S'], [2, 'H']]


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

# dr18 20:21
    def test_detection_rec_scenario2(self):
        """
        I had nut flush one turn, other board paired on flop and was checked around on flop.
        I bet on turn with nut flush and there was one caller.

        I am OOP on the river and still have nut flush, but it checks - it should defo BET!
        """
        my_position = 4
        num_list = [14, 14, 10, 9, 4, 3]
        suit_list = ['S', 'D', 'S', 'S', 'H', 'C']
        big_blind = 0.4

        biggest_bet = 0.0
        pot_size = 0.18
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: True, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 406.11
        my_SPR_before_any_betting = 406.11
        stack_tracker_start_of_street = {4: 73.1, 5: 67.7, 6: 0, 1: 0, 2: 0, 3: 0}
        stack_tracker_my_turn_on_river = {4: 73.1, 5: 67.7, 6: 0, 1: 0, 2: 0, 3: 0}
        SPR_of_table_not_including_me = {4: 0, 5: 376.11, 6: 0.0, 1: 0.0, 2: 0.0, 3: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        pos_of_bettor_on_turn = None
        bet_tracker = {3: False, 5: False, 6: False, 2: False, 4: False}

        flop1, flop2 = [[13, 'H'], [8, 'S'], [2, 'S']], [[5, 'D'], [5, 'C'], [2, 'H']]
        turn1, turn2 = [[13, 'H'], [8, 'S'], [3, 'S'], [2, 'S']], [[9, 'D'], [5, 'D'], [5, 'C'], [2, 'H']]
        river1, river2 = [[13, 'H'], [9, 'C'], [8, 'S'], [3, 'S'], [2, 'S']], [[10, 'C'], [9, 'D'], [5, 'D'], [5, 'C'], [2, 'H']]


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