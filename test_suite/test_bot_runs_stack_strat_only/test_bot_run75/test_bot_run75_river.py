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

    # 1:43
    # bot_run74 scenario1
    def test_bot_run_scenario1(self):
        """
        I was aggressor on the turn with second nut house with one overhouse avail, I am in position.
        Checked on the flop and checked to me on the turn.
        board was not completed on the turn.

        On the river I still have second nut house, other river straight completed weird one and I have second nut straight.

        ADDING:
        - rivered_second_nut_house_with_one_overhouse_avail_river1
        - turned_second_nut_house_with_one_overhouse_avail_turn1

        Also ADDING:
        - If I am bettor on river, and it is raised, then CALL it, IF THERE IS NO ONE ELSE RAISING!
        AND IF IT IS LESS THAN a 2X raise -> CALL!
        """
        my_position = 5
        num_list = [13, 10, 9, 7, 7, 5]
        suit_list = ['S', 'C', 'D', 'C', 'D', 'D']
        big_blind = 0.6

        pot_size = 9.6
        total_pot_including_bets = 9.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'grey', 2: 'blue', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: True, 2: False, 3: True, 4: False, 5: False}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 21.7375
        my_SPR_before_any_betting = 21.7375
        stack_tracker = {5: 52.17, 6: 5.6, 1: 0, 2: 21.97, 3: 0, 4: 29.4}
        SPR_of_table_not_including_me = {5: 0, 6: 2.3333333333333335, 1: 0.0, 2: 9.154166666666667, 3: 0.0, 4: 12.25}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}

        flop1, flop2 = [[14, 'C'], [13, 'C'], [9, 'S']], [[11, 'S'], [10, 'D'], [5, 'S']]
        turn1, turn2 = [[14, 'C'], [13, 'C'], [13, 'D'], [9, 'S']], [[11, 'S'], [10, 'D'], [5, 'S'], [3, 'H']]
        river1, river2 = [[14, 'C'], [13, 'C'], [13, 'D'], [9, 'S'], [4, 'D']], [[11, 'S'], [10, 'D'],[8, 'H'],  [5, 'S'], [3, 'H']]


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

    # 2:47
    # bot_run74 scenario2
    def test_bot_run_scenario2(self):
        """
        I turned nut straight and nut wrap on a rainbow turn.

        On river I still have nut straight on one river, but other turn weird straight completed and I have NOTHING on that river.
        """
        my_position = 3
        num_list = [7, 7, 6, 5, 4, 3]
        suit_list = ['H', 'C', 'H', 'S', 'D', 'C']
        big_blind = 0.6

        pot_size = 28.8
        total_pot_including_bets = 28.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: None, 1: 'blue', 2: None, 3: 'grey', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: True, 6: True}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 1.4
        my_SPR_before_any_betting = 1.4
        stack_tracker = {6: 0.3, 1: 0, 2: 0, 3: 1.4, 4: 0, 5: 0}
        SPR_of_table_not_including_me ={6: 0, 1: 3.1277777777777778, 2: 0.0, 3: 12.538888888888888, 4: 0.0, 5: 0.0}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False, 'checked_on_flop': False,
                             'i_bet_on_turn':True}


        flop1, flop2 = [[12, 'H'], [5, 'C'], [4, 'H']], [[11, 'C'], [6, 'S'], [3, 'H']]
        turn1, turn2 = [[12, 'H'], [8, 'D'], [5, 'C'], [4, 'H']], [[14, 'D'], [11, 'C'], [6, 'S'], [3, 'H']]
        river1, river2 = [[13, 'S'], [12, 'H'], [8, 'D'], [5, 'C'], [4, 'H']], [[14, 'D'], [11, 'C'], [10, 'C'], [6, 'S'], [3, 'H']]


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

     # 6:40
    # bot_run74 scenario3
    def test_bot_run_scenario3(self):
        """
        I turned nut straight one turn and other board was paired from flop.
        I bet on turn and two callers.

        On river I still have nut straight one river, and other river it's still paired.
        I should defo bet, I believe the bot did.
        """
        my_position = 6
        num_list = [14, 11, 11, 7, 6, 2]
        suit_list = ['H', 'S', 'C', 'D', 'S', 'S']
        big_blind = 0.6

        pot_size = 2.4
        total_pot_including_bets = 2.4
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: True, 2: False, 3: False, 4: True, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 28.937500000000004
        my_SPR_before_any_betting = 28.937500000000004
        stack_tracker = {6: 69.45, 1: 0, 2: 16.25, 3: 17.14, 4: 0, 5: 22.5}
        SPR_of_table_not_including_me ={6: 0, 1: 0.0, 2: 6.770833333333334, 3: 7.1416666666666675, 4: 0.0, 5: 9.375}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True, 'my_on_river_action': 'CALL'}


        flop1, flop2 = [[5, 'H'], [4, 'D'], [2, 'C']], [[8, 'S'], [3, 'C'], [3, 'H']]
        turn1, turn2 = [[8, 'C'], [5, 'H'], [4, 'D'], [2, 'C']], [[10, 'C'], [8, 'S'], [3, 'C'], [3, 'H']]
        river1, river2 = [[8, 'C'], [5, 'H'], [4, 'D'], [3, 'S'], [2, 'C']], [[10, 'C'], [8, 'S'], [6, 'C'], [3, 'C'], [3, 'H']]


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
