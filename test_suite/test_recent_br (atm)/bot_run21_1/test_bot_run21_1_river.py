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

    # bot_run21_recent 6:00
    def test_detection_rec_scenario1(self):
        """
        This is a continuation from scenario2 on the turn, where I had a second nut closed straight with top set (top set is irrelevant).
        It was checked on the flop where the closed straight was made, and I had second nut straight.

        On the river i still ahve second nut straight on that board.
        Other board I hit second nut straight too.

        In this scenario the guy bet about 1/3 pot or just over it actually so it would count as a real bet (20% or more is a real bet).

        We are heads up, make sure that I do call a BET.
        Just on the second nut straight alone if I am closing the action.

        Otherwise I'd want something on the other river too, like a second nut straight rivered.

        Nice, I am calling as it is.

        In this case it is calling because it is heads up.
        I'll create another scenario below this, assuming the guy inbetween us who folded called. I want to call this for sure.
        """
        my_position = 6
        num_list = [11, 11, 10, 9, 7, 7]
        suit_list = ['S', 'C', 'S', 'H', 'H', 'D']
        big_blind = 0.2

        biggest_bet = 5.4
        pot_size = 14
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: False, 1: False, 2: True, 3: True, 4: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 4
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {4: 0, 5: 0, 1: 0.35, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_river = CALL
        pos_of_bettor_on_turn = 1
        bet_tracker = {3: False, 5: False, 6: False, 2: False, 1: True}

        flop1, flop2 = [[11, 'H'], [9, 'D'], [8, 'D']], [[13, 'H'], [12, 'C'], [5, 'D']]
        turn1, turn2 = [[11, 'H'], [9, 'D'], [8, 'D'], [3, 'S']], [[13, 'H'], [12, 'C'], [5, 'D'], [2, 'S']]
        river1, river2 = [[11, 'H'], [9, 'D'], [8, 'D'], [5, 'H'], [3, 'S']], [[13, 'H'], [12, 'C'], [10, 'C'], [5, 'D'], [2, 'S']]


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

    # bot_run21_recent - continuation of above scenario see bottom of function description
    def test_detection_rec_scenario2(self):
        """

        """
        my_position = 6
        num_list = [11, 11, 10, 9, 7, 7]
        suit_list = ['S', 'C', 'S', 'H', 'H', 'D']
        big_blind = 0.2

        biggest_bet = 5.4
        pot_size = 14
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: False, 1: False, 2: True, 3: True, 4: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 4
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {4: 5, 5: 5, 1: 0.35, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_river = CALL
        pos_of_bettor_on_turn = 1
        bet_tracker = {3: False, 5: True, 6: False, 2: False, 1: True}

        flop1, flop2 = [[11, 'H'], [9, 'D'], [8, 'D']], [[13, 'H'], [12, 'C'], [5, 'D']]
        turn1, turn2 = [[11, 'H'], [9, 'D'], [8, 'D'], [3, 'S']], [[13, 'H'], [12, 'C'], [5, 'D'], [2, 'S']]
        river1, river2 = [[11, 'H'], [9, 'D'], [8, 'D'], [5, 'H'], [3, 'S']], [[13, 'H'], [12, 'C'], [10, 'C'],
                                                                               [5, 'D'], [2, 'S']]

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
                                                                         no_players_in_pot, river1, river2,
                                                                         fold_tracker,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

# bot_run21_recent 8:55
    def test_detection_rec_scenario3(self):
        """
        I hit nut straight on the turn, and was aggressor.
        On the river I still have nut straight on that board.

        On other river, some straight completed, turn was K J 5 3 and 7 on the river.

        It is heads up on the river, and I am OOP.
        I should BET for sure and fold to a real 3-bet.

        But like in this scenario, if I BET (12), opp has 20 in his stack, so even if they go all in, I should be calling it off.
        """
        my_position = 3
        num_list = [14, 10, 10, 9, 6, 2]
        suit_list = ['C', 'H', 'C', 'S', 'S', 'H']
        big_blind = 0.2

        biggest_bet = 0.12
        pot_size = 12.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 626.67
        my_SPR_before_any_betting = 6.27
        stack_tracker_start_of_street = {3: 75.2, 4: 20.9, 5: 0, 6: 0, 1: 0, 2: 0}
        stack_tracker_my_turn_on_river = {3: 75.2, 4: 20.9, 5: 0, 6: 0, 1: 0, 2: 0}
        SPR_of_table_not_including_me = {4: 1.74, 5: 0.0, 6: 0.0, 1: 0.0, 2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_river = CALL
        pos_of_bettor_on_turn = 1
        bet_tracker = {3: False, 5: True, 6: False, 2: False, 1: True}

        flop1, flop2 = [[12, 'D'], [11, 'S'], [4, 'C']], [[13, 'C'], [11, 'D'], [5, 'S']]
        turn1, turn2 = [[13, 'S'], [12, 'D'], [11, 'S'], [4, 'C']], [[13, 'C'], [11, 'D'], [5, 'S'], [3, 'H']]
        river1, river2 = [[13, 'S'], [12, 'D'], [11, 'S'], [4, 'C'], [3, 'D']], [[13, 'C'], [11, 'D'], [7, 'C'], [5, 'S'], [3, 'H']]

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
                                                                         no_players_in_pot, river1, river2,
                                                                         fold_tracker,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, bet_tracker)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition