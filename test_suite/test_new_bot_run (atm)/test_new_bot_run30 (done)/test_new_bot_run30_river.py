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
                     pos_of_bettor_on_turn, chips_detection, biggest_bet, short_stack_all_in_bet):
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
                                                                                      biggest_bet, short_stack_all_in_bet)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 12:33
    def test_bot_run_scenario1(self):
        """
        ERROR hit few seconds after - it has been fixed.
        """
        my_position = 2
        num_list = [13, 12, 11, 5, 3, 2]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'C']
        big_blind = 0.2

        pot_size = 9.9
        total_pot_incl_bets = 10.6
        biggest_bet = 0.6999999999999993
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 4.45
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 1.85, 6: 0.0, 1: 1.04}
        stack_tracker_start_of_street = {2: 44.08, 3: 0, 4: 0, 5: 18.35, 6: 0, 1: 10.28}
        stack_tracker_my_turn_on_river = {2: 44.08, 3: 0, 4: 0, 5: 18.35, 6: 0, 1: 9.58}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}

        flop1, flop2 = [[13, 'S'], [12, 'C'], [6, 'H']], [[9, 'D'], [8, 'S'], [8, 'C']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [6, 'H'], [4, 'C']], [[9, 'D'], [9, 'S'], [8, 'S'], [8, 'C']]
        river1, river2 = [[13, 'S'], [12, 'H'], [12, 'C'], [6, 'H'], [4, 'C'], ], [[9, 'D'], [9, 'S'], [8, 'S'], [8, 'C'], [3, 'C']]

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


# scenario2 22:28
    def test_bot_run_scenario2(self):
        """
        Check that I am just calling.

        Yes, it is just calling.
        """
        my_position = 6
        num_list = [14, 12, 9, 9, 5, 4]
        suit_list = ['D', 'C', 'C', 'D', 'C', 'C']
        big_blind = 0.6

        pot_size = 9.6
        total_pot_incl_bets = 19.2
        biggest_bet = 9.6
        chips_detection = {6: False, 1: False, 2: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.0, 3: 9, 4: 0, 5: 0}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 2.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 2.4,
                             'total_pot_incl_bets_on_turn': 7.2}
        # action_on_turn = BET

        flop1, flop2 = [[11, 'D'], [10, 'H'], [5, 'H']], [[11, 'C'], [7, 'S'], [7, 'H']]
        turn1, turn2 = [[11, 'D'], [10, 'H'], [5, 'H'], [2, 'H']], [[11, 'C'], [9, 'H'], [7, 'S'], [7, 'H']]
        river1, river2 = [[12, 'D'], [11, 'D'], [10, 'H'], [5, 'H'], [2, 'H']], [[11, 'C'], [9, 'H'], [8, 'D'], [7, 'S'], [7, 'H']]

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
                                                                         biggest_bet, short_stack_all_in_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario3 58:28
    def test_bot_run_scenario3(self):
        """
        Continuation from turn scenario9 and flop scenario 14.

        In actual scenario all in, but say my bet was called on the turn.
        Then say someone BET on the river and my SPR <= 1.5?

        Or checked to me - make sure I am BETTING with nut straight on one of them.

        Nice it is betting if checked to me.
        Even if I am NOT in position and multi-way, which is great and what I would do with low SPR and nuts
        on one river.

        Ohh damn but if SPR was a bit higher, I would fold to a bet, which is not right.
        ADDED on river if I hit nut straight on river that wasn't there on turn and it has been bet but not 3-bet, then call.

        CODEWISE:
        - if hit nut straight on the river that wasn't there on the turn, and it has been bet, CALL (can deal with 3-bets later)
        """
        my_position = 4
        num_list = [11, 10, 8, 6, 4, 4]
        suit_list = ['H', 'H', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        pot_size = 48
        total_pot_incl_bets = 0
        biggest_bet = 48
        chips_detection = {6: False, 1: False, 2: True, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.5
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.7, 3: 1.6, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 2.4, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 2.4,
                             'total_pot_incl_bets_on_turn': 7.2}
        # action_on_turn = BET

        flop1, flop2 = [[13, 'D'], [7, 'D'], [4, 'H']], [[10, 'C'], [6, 'D'], [2, 'S']]
        turn1, turn2 = [[13, 'D'], [7, 'D'], [4, 'H'], [3, 'S']], [[10, 'C'], [6, 'D'], [3, 'C'], [2, 'S']]
        river1, river2 = [[13, 'D'], [7, 'D'], [5, 'S'], [4, 'H'], [3, 'S']], [[10, 'C'], [7, 'H'], [6, 'D'], [3, 'C'], [2, 'S']]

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
                                                                         biggest_bet, short_stack_all_in_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario4
    def test_bot_run_scenario4(self):
        """
        Continuation from turn scenario4.

        I am making the below up to cover the scenario:

        First check that if nothing completed and I have top set that I am raising or BETTING.
        YES it is, not many cards that don't complete a straight.

        Then check next that if only one combi of straight, that I am calling a BET, or BETTING if checked to me.

        TODO: not directly related, but don't rate any overpair absoluate_nuts, if that's what I am doing on the river, check it.
        """
        my_position = 4
        num_list = [14, 10, 10, 8, 6, 4]
        suit_list = ['S', 'S', 'D', 'H', 'S', 'D']
        big_blind = 0.6

        pot_size = 27
        total_pot_incl_bets = 0
        biggest_bet = 0
        chips_detection = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2
        SPR_of_table_not_including_me = {1: 4, 2: 0, 3: 1.6, 5: 0, 6: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 2.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 1, 'pot_size_on_turn': 2.4,
                             'total_pot_incl_bets_on_turn': 27}
        # action_on_turn = BET

        flop1, flop2 = [[11, 'S'], [5, 'C'], [4, 'H']], [[10, 'C'], [3, 'H'], [2, 'C']]
        turn1 = [[11, 'S'], [11, 'C'], [5, 'C'], [4, 'H']]
        turn2 = [[10, 'C'], [7, 'D'], [3, 'H'], [2, 'C']]
        river1, river2 = [[11, 'S'], [11, 'C'], [10, 'C'], [5, 'C'], [4, 'H']], [[11, 'D'], [10, 'C'], [7, 'D'], [3, 'H'], [2, 'C']]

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
                                                                         biggest_bet, short_stack_all_in_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition
