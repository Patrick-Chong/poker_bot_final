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
    def test_bot_run_scenario1_1(self):
        """
        Check that had the Q on the river been on other river,
        i.e. I hit nut house with overhouse avail, that I am BETTING.

        Since it was min bet on flop and turn, and we are short handed,
        I am second last to act.

        I think I should BET with second nut flush in position too!
        Note however that my second nut flush was not on flop, but
        started on turn and completed on river. Not sure that matters actually,
        but yes second nut flush in position, IMPORTANTLY it was completed
        on the river.

        In this scenario I'll check the Q pairing, and scenario below this second
        nut flush.
        LET'S MAKE IT SHORT HANDED*** for second nut flush.

        And for nut house with overhouse avail, any position.

        Nice it does bet.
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

    # scenario1 7:27
    def test_bot_run_scenario1_2(self):
        """
        See test function comments above, where I have second nut flush made on river.
        checked on flop and turn, short-handed.
        Don't think I need ot be IP.

        Other board let's say was paired since the flop.

        CODEWISE:
        - checked on flop and turn (min-bet in this case but treated as check)
        - On river I made second nut flush, and other board was paired since the flop.
        - Short handed we are, <= 3 people in pot.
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
        river1, river2 = [[13, 'S'], [12, 'C'], [6, 'H'], [4, 'C'],  [3, 'C']], [[12, 'H'], [9, 'D'], [9, 'S'], [8, 'S'],
                                                                                   [8, 'C']]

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