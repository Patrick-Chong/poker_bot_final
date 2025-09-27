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
                     pos_of_bettor_on_turn, chips_detection):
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
                                                                                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, chips_detection)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # scenario1 58:06
    def test_new_coord_bot_run1_scenario1(self):
        """
        This is a very specific scenario.

        Both boards paired from the flop.

        On turn I have trips tcp with 4 or more overs.
        Other turn I don't have anything on turn but on river i have straight but board is paired from flop.
        But importantly, the card that is paired appeared on the river on other river, but as long as this third
        card is on any flop turn or river that will do.

        So on the river I have trips tcp one river and other I have straight but board paired.

        It was checked on the turn, and I am OOP; say SPR >= 4 -> BET

        Codewise:
        - I was initially trying to capture both boards, but it's too specific.
        Let's do this; it was checked on flop and turn, and on turn it is double paired and I have trips tcp with ace.
        And on river the final card is higher than the others (Q in this case), and there is a Q on the other river.

        - And for the other river, say nothing changed between turn and river.
        i.e. if flush completed then flush completed
        board paired then board paired
        or nothing completed on other river.
        """
        my_position = 3
        num_list = [14, 13, 11, 10, 8, 4]
        suit_list = ['D', 'C', 'C', 'H', 'C', 'D']
        big_blind = 4

        pot_size = 20
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {6: 15, 1: 0, 2: 0, 5: 10, 4: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}

        flop1, flop2 = [[12, 'S'], [12, 'H'], [7, 'H']], [[10, 'D'], [3, 'C'], [3, 'S']]
        turn1, turn2 = [[12, 'S'], [12, 'H'], [9, 'S'], [7, 'H']], [[10, 'S'], [10, 'D'], [3, 'C'], [3, 'S']]
        river1, river2 = [[12, 'S'], [12, 'H'], [11, 'D'], [9, 'S'], [7, 'H']], [[12, 'D'], [10, 'S'], [10, 'D'], [3, 'C'], [3, 'S']]

        pos_of_bettor_on_turn = None
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary = self.set_up_fill_river_ratings(num_list, suit_list, river1, river2, my_position, extra_information,
                                                                                                                                            AMHOT, AMHOF)

        action_on_river, check_raise_hand_condition = self.analyse_river(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                         hand_ratings_river1, hand_ratings_river2, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                         extra_information, no_players_to_act_ahead_of_me,
                                                                         my_SPR_before_any_betting, has_it_been_three_bet,
                                                                         no_players_in_pot, river1, river2,
                                                                         flop1, flop2, turn1, turn2, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition
