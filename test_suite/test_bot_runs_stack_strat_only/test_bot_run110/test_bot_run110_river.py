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
                      flop1, flop2, turn1, turn2, SPR_of_table_not_including_me,
                      am_i_in_position_to_bettor):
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
                                                                                       am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 00:40
    # bot_run110_scenario1
    def test_bot_run_scenario1(self):
        """
        This is an exploit/semi-bluff spot heads up.

        It was checked on the turn where nothing completed one flop, and other flop straight completed.
        It was checked on the turn or I bet on turn, on the river board pairs on non-completed turn, and other turn I made
        nut or second nut straight. ** THIS IS IMPORTANT NUT OR SECOND NUT
        If heads up, should bet OOP and if IP and checked to me should BET too.

        If any resistance, fold.
        I am very likely good, with the straight.

        Ahh to add as well that a non-obvious straight completed on the river.


        ADDING THE ABOVE TO BOARD PAIRED FUNCTION.

        N.B. I did not add non-obvious straight completing, I think it's enough if it was checked on turn if I bet on turn and it wasn't
        raised that the straight is good.
        """
        my_position = 5
        num_list = [12, 9, 7, 7, 5, 5]
        suit_list = ['D', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.6

        pot_size = 18.2
        total_pot_including_bets = 18.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: None, 6: None, 1: 'grey', 2: 'grey', 3: 'grey'}
        fold_tracker = {5: False, 6: False, 1: True, 2: True, 3: True, 4: True}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 2.4
        my_SPR_before_any_betting = 2.4
        stack_tracker = {4: 0, 5: 59, 6: 71.77, 1:0, 2: 0, 3: 0}
        SPR_of_table_not_including_me = {4: 0, 5: 2.4, 6: 3.5, 1: 0,
                                         2: 0, 3: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'BET'}
        flop1, flop2 = [[14, 'S'], [12, 'H'], [2, 'C']], [[14, 'C'], [6, 'H'], [4, 'D']]
        turn1, turn2 = [[14, 'S'], [12, 'H'], [6, 'D'], [2, 'C']], [[14, 'C'], [7, 'S'], [6, 'H'], [4, 'D']]
        river1, river2 = [[14, 'S'], [12, 'H'], [6, 'C'], [6, 'D'], [2, 'C']], [[14, 'C'], [8, 'S'], [7, 'S'], [6, 'H'], [4, 'D']]


        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                         no_players_in_pot, total_pot_including_bets, river1, river2, fold_tracker,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition
