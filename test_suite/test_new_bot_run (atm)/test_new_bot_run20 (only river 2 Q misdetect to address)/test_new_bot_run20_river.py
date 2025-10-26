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

    # scenario1 11:22
    def test_bot_run_scenario1(self):
        """
        Look at river card and from my turn bet, it's much easier to have nut straight; should not be betting on the river.

        On the turn I have nut AKQJ10 straight and was aggressor;
        the turn cards had K J 10 5, and on river the Q hit, no flush completed.
        (Note that the AKQJ10 straight was completed on flop! And checked around.
        Which is why I bet on the turn)

        Other turn straight completed too K J 5 9;
        And I just have top pair of kings

        The SPR on the turn was 7 for most.

        If I had two pair with top pair on the other river, then given SPR no issue betting,
        but with just top pair should not bet, see the results.

        CODEWISE:
        - if there is a 4 card straight on the river where turn had 3 of those straight cards.
        Check (consider folding) if on other board I don't have much, as odds are I am getting 3/4ed.

        If a full SPR bet of 1 on the river, when other turn did not change nuts, fold.
        Or since I am OOP, check.
        I coded it as >= 0.65 pot size then FOLD.

        ******
        N.B. TIP: way to code it is to check that the straight is closed, then on the river,
        check two_card_combi_complete_straight_on_turn[0] and if one of those cards hits on
        the river, then you have this situation.
        *****
        """
        my_position = 2
        num_list = [14, 13, 12, 7, 4, 3]
        suit_list = ['S', 'S', 'C', 'H', 'D', 'S']
        big_blind = 0.4

        pot_size = 28.8
        total_pot_incl_bets = 28.8
        biggest_bet = 20
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: True, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.48
        SPR_of_table_not_including_me = {3: 0.33, 4: 0.0, 5: 0.0, 6: 1.41, 1: 0.0}
        stack_tracker_start_of_street = {2: 42.54, 3: 9.47, 4: 0, 5: 0, 6: 40.7, 1: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}

        flop1, flop2 = [[13, 'H'], [11, 'D'], [10, 'D']], [[13, 'D'], [11, 'S'], [5, 'C']]
        turn1, turn2 = [[13, 'H'], [11, 'D'], [10, 'D'], [5, 'S']], [[13, 'D'], [11, 'S'], [9, 'C'], [5, 'C']]
        river1, river2 = [[13, 'H'], [12, 'S'], [11, 'D'], [10, 'D'], [5, 'S']], [[13, 'D'], [11, 'S'], [9, 'C'], [8, 'D'], [5, 'C']]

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

# scenario2 43:10
    def test_bot_run_scenario2(self):
        """
        Continuation from turn scenario6.

        Not sure why it is betting on the river, I don't have much, only thing I can think of
        is SEMI-bluff.

        TODO: it's because it misdetected 2 of clubs on the river2_nums as Q of clubs.
            See new_bot_run21 scenario2 on turn also a misdetect
            Check if it is saving down the misdetected screenshot.

        ADDED: Raising Exception if two of the exact same cards appear on the river, like it has in this case!
            there is already a Q of clubs!

        """
        my_position = 5
        num_list = [13, 13, 12, 6, 5, 3]
        suit_list = ['S', 'H', 'H', 'C', 'S', 'H']
        big_blind = 0.4

        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: True, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 42.96
        SPR_of_table_not_including_me = {6: 4.91, 1: 0.0, 2: 0.0, 3: 45.11, 4: 0.0}
        stack_tracker_start_of_street = {5: 77.33, 6: 8.83, 1: 0, 2: 0, 3: 81.2, 4: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}


        flop1, flop2 = [[10, 'S'], [8, 'C'], [2, 'H']], [[9, 'C'], [8, 'S'], [4, 'H']]
        turn1, turn2 = [[13, 'D'], [10, 'S'], [8, 'C'], [2, 'H']], [[12, 'C'], [9, 'C'], [8, 'S'], [4, 'H']]
        river1, river2 = [[13, 'D'], [10, 'S'], [9, 'H'], [8, 'C'], [2, 'H']], [[12, 'C'], [12, 'C'], [9, 'C'], [8, 'S'], [4, 'H']]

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