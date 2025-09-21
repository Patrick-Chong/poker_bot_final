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
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, river1, river2,
                     flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     pos_of_bettor_on_turn, chips_detection):
        # below are not relevant to what I am testing, so 'mock' them out
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
        AFD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2, AMHOF, AMHOT, AMHOR)
        action_on_flop, check_raise_hand_condition = AFD.analyse_my_hand_against_river(my_position, guy_to_right_bet_size, extra_information,
                                                                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                                                                      hand_ratings_river1, hand_ratings_river2,
                                                                                      hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                      has_it_been_three_bet, no_players_in_pot,
                                                                                      my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                                                                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, chips_detection)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 10:41
    def test_bot_run_scenario1(self):
        """
        I hit small house on the river, and someone bet < 1/3 pot, and I folded.

        It's because biggest_bet is calculated as the pot size, when it is not.
        And so the bot considers it a Real bet rather than a Fake bet.

        Corrected now*
        In biggest_bet_calculation I was returning the pot_size rather than each_plyr_potential_bet.
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 8, 8]
        suit_list = ['C', 'C', 'D', 'H', 'S', 'D']
        big_blind = 0.2

        pot_size = 22.2
        total_pot_incl_bets = 22.2
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 0.81
        SPR_of_table_not_including_me = {1: 1.61, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
        stack_tracker_start_of_street = {6: 17.9, 1: 35.84, 2: 0, 3: 0, 4: 0, 5: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}


        flop1, flop2 = [[13, 'S'], [11, 'S'], [8, 'C']], [[12, 'D'], [10, 'D'], [8, 'H']]
        turn1, turn2 = [[13, 'S'], [11, 'S'], [8, 'C'], [7, 'D']], [[12, 'D'], [10, 'D'], [8, 'H'], [6, 'S']]
        river1, river2 = [[13, 'S'], [11, 'S'], [8, 'C'], [7, 'D'], [4, 'C']], [[12, 'D'], [10, 'D'], [8, 'H'], [6, 'S'], [2, 'C']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

    # scenario2 21:40
    def test_bot_run_scenario2(self):
        """
        I am not in the hand but interesting hand and pot wise.

        Someone betting OOP, with nut straight on the turn completed, and other turn nothing completed.

        One guy in position called and on the river both flushes complete, he checks, other guy bets full
        pot, and he folds.

        TODO: consider adding the above, even though I was not in the hand.
        """

    # scenario3 28:50
    def test_bot_run_scenario3(self):
        """
        I hit quads on river and am checking...

        Annoying, it does recognise I have quads, but non-shared nuts rating was below
        flush completed and board paired analysis for some reason.. I've moved it up now.
        """
        my_position = 6
        num_list = [13, 12, 11, 9, 8, 8]
        suit_list = ['C', 'C', 'D', 'H', 'S', 'D']
        big_blind = 0.2

        pot_size = 16.8
        total_pot_incl_bets = 16.8
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.4
        SPR_of_table_not_including_me = {5: 4.16, 6: 0.0, 1: 4.31, 2: 0.0, 3: 0.0}
        stack_tracker_start_of_street = {4: 23.5, 5: 69.91, 6: 0, 1: 72.48, 2: 0, 3: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
                             'my_on_river_action': 'CALL'}

        flop1, flop2 = [[14, 'C'], [8, 'C'], [7, 'D']], [[4, 'D'], [3, 'C'], [3, 'D']]
        turn1, turn2 = [[14, 'C'], [8, 'C'], [7, 'D'], [3, 'H']], [[4, 'D'], [4, 'C'], [3, 'C'], [3, 'D']]
        river1, river2 = [[14, 'C'], [8, 'C'], [8, 'S'], [7, 'D'], [3, 'H']], [[10, 'S'], [4, 'D'], [4, 'C'], [3, 'C'], [3, 'D']]

        pos_of_bettor_on_turn = None
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(
            num_list, suit_list, river1, river2, my_position, extra_information)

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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition