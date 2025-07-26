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

    # 14:27
    def test_detection_rec_scenario1(self):
        """
        I am calling a BET on river with nothing??

        Ahh nope it is folding, not sure, it is a flow issue.

        TODO: two instances where FLOW issue was bad - it only detected FIRST TIME ON STREET, and not
        even the analysis, and it is calling BETS? I think it's becuase the clicker is left on!
        The second 9 wasn't clicked, so it is hitting the 'CALL' button.
        But this is old code, I don't think it does it now anymore.
        """
        my_position = 4
        num_list = [13, 13, 12, 12, 11, 9]
        suit_list = ['C', 'D', 'S', 'C', 'S', 'D']
        big_blind = 0.4

        pot_size = 8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: True, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 6
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {4: 5, 6: 10, 1: 0,
                                         2: 10, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             }
        pos_of_bettor_on_turn = None
        bet_tracker = {3: False, 4: True, 6: False, 1: False, 2: False}

        flop1, flop2 = [[9, 'H'], [8, 'D'], [6, 'H']], [[14, 'C'], [14, 'H'], [8, 'H']]
        turn1, turn2 = [[9, 'H'], [8, 'D'], [8, 'C'], [6, 'H']], [[14, 'C'], [14, 'H'], [10, 'C'], [8, 'H']]
        river1, river2 = [[9, 'H'], [8, 'D'], [8, 'C'], [6, 'H'], [4, 'H']], [[14, 'C'], [14, 'H'], [10, 'C'], [10, 'S'], [8, 'H']]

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
