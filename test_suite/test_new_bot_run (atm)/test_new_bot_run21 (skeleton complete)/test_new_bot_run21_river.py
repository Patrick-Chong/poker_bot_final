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

    # scenario1 15:02
    def test_bot_run_scenario1(self):
        """
        TODO: not added yet below is from annother bot run.

        NOTHING TO ADD, but maybe. See the situation where the last guy to acts on the river
        after nuts change BETs and get's others to fold.

        Note the follow up from the turn where he wasn't the one who BET, but someone else and
        the other river where nut straight had completed on the turn didn't change, but guy
        didn't bet on river either and his SPR was around 1, surely he would if he had the nut straight.
        """
        my_position = 1
        num_list = [13, 12, 9, 8, 5, 4]
        suit_list = ['D', 'D', 'H', 'D', 'D', 'C']
        big_blind = 1

        pot_size = 18
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 13
        SPR_of_table_not_including_me = {6:0, 2: 0.0, 3: 0.0, 4: 0.0, 5:15}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}


        flop1, flop2 = [[14, 'S'], [11, 'D'], [3, 'S']], [[8, 'H'], [8, 'C'], [5, 'H']]
        turn1, turn2 = [[14, 'S'], [11, 'D'], [4, 'H'], [3, 'S']], [[8, 'H'], [8, 'C'], [7, 'D'], [5, 'H']]
        river1, river2 = [[14, 'S'], [13, 'C'], [11, 'D'], [4, 'H'], [3, 'S']], [[12, 'C'], [8, 'H'], [8, 'C'], [7, 'D'], [5, 'H']]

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


# scenario1 34:43
    def test_bot_run_scenario2(self):
        """
        TODO: not added yet below is from annother bot run.

        Look from turn to river then SPR.

        Heads up, think about what opp could be calling with. ANd you have double flush on river.
        """
        my_position = 1
        num_list = [13, 12, 9, 8, 5, 4]
        suit_list = ['D', 'D', 'H', 'D', 'D', 'C']
        big_blind = 1

        pot_size = 18
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 13
        SPR_of_table_not_including_me = {6:0, 2: 0.0, 3: 0.0, 4: 0.0, 5:15}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}


        flop1, flop2 = [[14, 'S'], [11, 'D'], [3, 'S']], [[8, 'H'], [8, 'C'], [5, 'H']]
        turn1, turn2 = [[14, 'S'], [11, 'D'], [4, 'H'], [3, 'S']], [[8, 'H'], [8, 'C'], [7, 'D'], [5, 'H']]
        river1, river2 = [[14, 'S'], [13, 'C'], [11, 'D'], [4, 'H'], [3, 'S']], [[12, 'C'], [8, 'H'], [8, 'C'], [7, 'D'], [5, 'H']]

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