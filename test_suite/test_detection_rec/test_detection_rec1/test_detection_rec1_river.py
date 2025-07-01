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
                      no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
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

    # 11:05
    def test_detection_rec_scenario1(self):
        """
        Want to check that I'm not bluffing here.

        Nice, it checks and gives up as I did.
        """
        my_position = 6
        num_list = [12, 9, 9, 7, 3, 2]
        suit_list = ['H', 'S', 'C', 'D', 'C', 'H']
        big_blind = 0.6

        pot_size = 26.12
        total_pot_including_bets = 26.12
        guy_to_right_bet_size =0
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 8
        my_SPR_before_any_betting = 8
        SPR_of_table_not_including_me = {6: 8, 1:0, 2: 0, 3: 0, 4: 0, 5: 9}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': None}
        pos_of_bettor_on_turn = None
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}

        flop1, flop2 = [[13, 'S'], [12, 'S'], [6, 'H']], [[9, 'D'], [8, 'D'], [2, 'C']]
        turn1, turn2 = [[14, 'C'], [13, 'S'], [12, 'S'], [6, 'H']], [[10, 'D'], [9, 'D'], [8, 'D'], [2, 'C']]
        river1, river2 = [[14, 'C'], [13, 'S'], [12, 'S'], [6, 'H'], [4, 'C']], [[10, 'D'], [9, 'D'], [8, 'D'], [6, 'D'], [2, 'C']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

    # 14:21
    def test_detection_rec_scenario2(self):
        """
        3-handed. I am second last to act.
        On the turn straight completed on both boards.

        I have set on one turn. And nothing much on other turn.

        On river, I still have set on one turn - same straight completed.
        Other turn I river trips (important I reckon that it wasn't top card that paired).

        First guy checks - I should bet; guy in front has SPR < 1 and other guy who checked
        has huge SPR.
        """
        my_position = 4
        num_list = [11, 10, 6, 3, 2, 2]
        suit_list =['H', 'S', 'H', 'D', 'S', 'C']
        big_blind = 0.6

        pot_size = 21.6
        total_pot_including_bets = 21.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: False, 4: False, 5: True}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 6
        my_SPR_before_any_betting = 6
        SPR_of_table_not_including_me = {6: 0.5, 1: 0, 2: 0, 3: 15, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': None}
        pos_of_bettor_on_turn = None
        bet_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}

        flop1, flop2 = [[12, 'C'], [11, 'C'], [9, 'H']], [[9, 'C'], [5, 'S'], [2, 'H']]
        turn1, turn2 = [[14, 'S'], [12, 'C'], [11, 'C'], [9, 'H']], [[9, 'C'], [8, 'S'], [5, 'S'], [2, 'H']]
        river1, river2 = [[14, 'S'], [12, 'C'], [11, 'C'], [11, 'D'], [9, 'H']], [[13, 'C'], [9, 'C'], [8, 'S'], [5, 'S'], [2, 'H']]

        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position,
                                                                         num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet,
                                                                         no_players_in_pot, total_pot_including_bets,
                                                                         river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition