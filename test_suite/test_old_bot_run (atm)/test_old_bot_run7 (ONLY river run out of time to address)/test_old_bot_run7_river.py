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
                                                                                      biggest_bet, pot_size)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 24:42
    def test_bot_run_scenario1_1(self):
        """
        TODO: MONITOR / TODO
        Ran out of time to BET!

        FIXED: I have put stuff in so that it doesn't need to run detection for pot_size and total_pot_incl_bets
        if it wasn't bet on previous street, but in this case it was... hmmm not sure

        Yepp most recent bot run when I watched it just about made it.
        But not sure if someone was aggressor on prev street, because if they were then river takes a bti more
        time since it calc pot_size and total_pot_size_incl_bets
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


# scenario1 1:05:11
    def test_bot_run_scenario1(self):
        """
        I love the call given SPR and play on turn, but interested to see why.

        It is calling or betting because of the low (0.46 SPR) that I have.

        CODEWISE:
        - if I have nut straight both boards (and they both paired on river and no flush completed on either).
        OR nut straight on the turn on one of them and nut straight on river on the other.
        Heads up, and someone bets, then call
        - HEADS UP
        - If checked to me on river and SPR <= 1.5 -> BET.

        # TODO: check board is not paired with same top card? or similar cards that complete the straight?


        ADDED: no_players_in_pot; add that if someone's stack is 0 and they have no chips in front of them,
        do not consider them as a player in pot, as it will affect my decision.
        """
        my_position = 3
        num_list = [12, 10, 10, 9, 8, 6]
        suit_list = ['H', 'S', 'D', 'D', 'C', 'D']
        big_blind = 0.2

        pot_size = 28.26
        total_pot_incl_bets = 74.84
        biggest_bet = 74.84
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1
        SPR_of_table_not_including_me = {4: 0.0, 5: 0.0, 6: 0.0, 1: 3.45, 2: 0.0}
        stack_tracker_start_of_street = {3: 13.05, 4: 0, 5: 0, 6: 0, 1: 97.58, 2: 0}
        stack_tracker_my_turn_on_river = {3: 13.05, 4: 0.0, 5: 0, 6: 0, 1: 0.0, 2: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}

        flop1, flop2 = [[11, 'S'], [10, 'H'], [4, 'H']], [[11, 'C'], [7, 'H'], [5, 'D']]
        turn1, turn2 = [[11, 'S'], [10, 'H'], [8, 'S'], [4, 'H']], [[11, 'C'], [9, 'C'], [7, 'H'], [5, 'D']]
        river1, river2 = [[13, 'S'], [13, 'S'], [10, 'H'], [8, 'C'], [4, 'H']], [[11, 'C'], [9, 'C'], [9, 'S'], [7, 'H'], [5, 'D']]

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

