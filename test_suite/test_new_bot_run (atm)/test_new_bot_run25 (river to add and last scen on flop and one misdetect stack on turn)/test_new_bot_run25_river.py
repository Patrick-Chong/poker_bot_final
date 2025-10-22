from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import (FillMyHandOnRiver)
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


class TestFlopScenarios:

    def set_up_fill_river_ratings(self, num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF):
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2, AMHOT, AMHOF)
        (hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary,
         hand_ratings_river2_summary) = AMHOR.my_hand_ratings_on_both_rivers()
        return hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary

    def analyse_river(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, river1, river2,
                     flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     pos_of_bettor_on_turn, chips_detection, biggest_bet):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2, AMHOT, AMHOF)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2, AMHOF, AMHOT, AMHOR)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(my_position, guy_to_right_bet_size, extra_information,
                                                                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                      hand_ratings_river1, hand_ratings_river2,
                                                                                      hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                      has_it_been_three_bet, no_players_in_pot,
                                                                                      my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                                                                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, chips_detection,
                                                                                      biggest_bet)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 7:27
    def test_bot_run_scenario1(self):
        """
        TODO: change below

        Check that had the Q on the river been on other river,
        i.e. I hit nut house with overhouse avail, that I am BETTING.

        Since it was min bet on flop and turn, and we are short handed,
        I am second last to act.
        """
        my_position = 6
        num_list = [9, 8, 6, 6, 4, 2]
        suit_list = ['S', 'H', 'S', 'D', 'S', 'H']
        big_blind = 0.2

        pot_size = 3.6
        total_pot_incl_bets = 7.2
        biggest_bet = 3.6
        chips_detection = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10.94
        SPR_of_table_not_including_me = {1: 5.12, 2: 2.24, 3: 5.95, 4: 6.42, 5: 2.36}
        stack_tracker_start_of_street = {6: 39.4, 1: 18.42, 2: 8.06, 3: 21.41, 4: 23.12, 5: 8.49}
        stack_tracker_my_turn_on_river = {6: 39.4, 1: 14.82, 2: 0, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_river = CALL

        flop1, flop2 = [[7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [6, 'C'], [2, 'S']]
        turn1, turn2 = [[13, 'C'], [7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [10, 'S'], [6, 'C'], [2, 'S']]
        river1, river2 = [[13, 'C'], [13, 'D'], [7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [10, 'S'], [7, 'C'], [6, 'C'], [2, 'S']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, chips_detection,
                                                                         biggest_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario2 19:46
    def test_bot_run_scenario2(self):
        """
        TODO: change below

        Folding on river when I would defo call in person
        """
        my_position = 6
        num_list = [9, 8, 6, 6, 4, 2]
        suit_list = ['S', 'H', 'S', 'D', 'S', 'H']
        big_blind = 0.2

        pot_size = 3.6
        total_pot_incl_bets = 7.2
        biggest_bet = 3.6
        chips_detection = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10.94
        SPR_of_table_not_including_me = {1: 5.12, 2: 2.24, 3: 5.95, 4: 6.42, 5: 2.36}
        stack_tracker_start_of_street = {6: 39.4, 1: 18.42, 2: 8.06, 3: 21.41, 4: 23.12, 5: 8.49}
        stack_tracker_my_turn_on_river = {6: 39.4, 1: 14.82, 2: 0, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_river = CALL

        flop1, flop2 = [[7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [6, 'C'], [2, 'S']]
        turn1, turn2 = [[13, 'C'], [7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [10, 'S'], [6, 'C'], [2, 'S']]
        river1, river2 = [[13, 'C'], [13, 'D'], [7, 'H'], [4, 'H'], [3, 'S']], [[14, 'S'], [10, 'S'], [7, 'C'], [6, 'C'], [2, 'S']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, chips_detection,
                                                                         biggest_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario3 20:03
    def test_bot_run_scenario3(self):
        """
        Continuation from turn scenario3

        Where I turned second nut house, and trips bcp on other turn,
        only the trips bcp was paired on the flop, the other board flush was completed on flop.
        It checked around on flop.
        Someone bet and I called on turn in position to him.

        On the river I hit some house on the other turn.
        And he bets, we are hu, I should 100% CALL. Or BET if checked to me.
        """
        my_position = 4
        num_list = [14, 13, 9, 4, 3, 2]
        suit_list = ['H', 'H', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        pot_size = 4.5
        total_pot_incl_bets = 9.0
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 8.49
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 4.39, 2: 0.0, 3: 0.0}
        stack_tracker_start_of_street = {4: 38.2, 5: 0, 6: 0, 1: 19.77, 2: 0, 3: 0}
        stack_tracker_my_turn_on_river = {4: 38.2, 5: 0, 6: 0, 1: 15.27, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
                             'my_on_river_action': 'FOLD'}

        flop1, flop2 = [[13, 'S'], [11, 'S'], [9, 'S']], [[5, 'C'], [2, 'S'], [2, 'D']],
        turn1, turn2 = [[13, 'S'], [13, 'C'], [11, 'S'], [9, 'S']], [[12, 'S'], [5, 'C'], [2, 'S'], [2, 'D']]
        river1, river2 = [[13, 'S'], [13, 'C'], [11, 'S'], [9, 'S'], [8, 'C']], [[12, 'S'], [5, 'C'], [4, 'H'], [2, 'S'], [2, 'D']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information, AMHOT, AMHOF)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size,
                                                                         my_position, num_list, suit_list,
                                                                         big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2,
                                                                         hand_ratings_river1_summary,
                                                                         hand_ratings_river2_summary,
                                                                         extra_information,
                                                                         no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting,
                                                                         has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2,
                                                                         SPR_of_table_not_including_me,
                                                                         am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, chips_detection,
                                                                         biggest_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition