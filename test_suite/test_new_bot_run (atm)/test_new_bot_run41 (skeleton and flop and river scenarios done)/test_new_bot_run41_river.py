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

    # scenario1 13:41
    def test_bot_run_scenario1(self):
        """
        Had I not hit straight flush check that I am just calling**

        Nope it's folding.

        Codewise: I have second nut straight on turn and nothing changed on the river.
        Other flop I have some flush on turn, again nothing changed on river, it is short-handed/heads up,
        someone bet on the river, I should call.
        """
        my_position = 5
        num_list = [14, 11, 10, 6, 5, 4]
        suit_list = ['H', 'D', 'S', 'H', 'H', 'S']
        big_blind = 0.2

        pot_size = 10.5
        total_pot_incl_bets = 21.0
        biggest_bet = 10.5
        stack_tracker_start_of_street = {5: 25.2, 6: 0, 1: 107.45, 2: 0, 3: 39.98, 4: 0}
        stack_tracker_my_turn_on_river = {5: 25.2, 6: 0, 1: 96.95, 2: 0, 3: 0, 4: 0}
        chips_detection = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: True, 1: False, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.4
        SPR_of_table_not_including_me = {6: 0.0, 1: 10.23, 2: 0.0, 3: 3.81, 4: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 4.2,
                             'total_pot_incl_bets_on_flop': 8.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 4.2,
                             'total_pot_incl_bets_on_turn': 8.4, 'my_on_river_action': 'BET'}
        # action_on_river = BET
        short_stack_all_in_bet = False

        flop1, flop2 = [[9, 'D'], [8, 'C'], [7, 'H']], [[6, 'S'], [4, 'D'], [2, 'S']]
        turn1, turn2 = [[11, 'H'], [9, 'D'], [8, 'C'], [7, 'H']], [[14, 'S'], [6, 'S'], [4, 'D'], [2, 'S']]
        river1, river2 = [[11, 'H'], [9, 'D'], [8, 'C'], [7, 'H'], [3, 'C']], [[14, 'S'], [6, 'S'], [4, 'D'], [3, 'S'], [2, 'S']]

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
