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

    # scenario1 1:26
    def test_bot_run_scenario1(self):
        """
        TODO:change below it has not been updated.

        On the river, if someone had bet, I would should CALL.
        In particular because of the hearts flush.

        Check that I do, and if not, then do. Especially if it has been checked on the flop and turn.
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario2 20:37
    def test_bot_run_scenario2(self):
        """
        TODO:change below it has not been updated.

        Definitely should bet this on the river.

        Since I have second nut straight and blocking 3 of the 9's that make the nut straight.
        And it was checked on turn, though this is a bit inconsequential.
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario3 24:34
    def test_bot_run_scenario3(self):
        """
        TODO:change below it has not been updated.

        I would call this, if it was checked on the flop and turn, and
        nothing changed on the board where I have second nut straight,
        but other board completed/changed nuts big time.

        One gripe is that someone could have nut straight on the board where I have second nut
        straight and betting here, but worth a call still IMO given how it is played.
        To be a bit more certain could add that two of the nut straight cards are accounted for (5's)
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario4 33.10 /33:40
    def test_bot_run_scenario4(self):
        """
        TODO:change below it has not been updated.

        Check that it is calling a BET, and FOLDING to a 3-bet.
        See what happens in this scenario.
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario5 39:15
    def test_bot_run_scenario5(self):
        """
        TODO:change below it has not been updated.

        Look from flop, imagine you called on flop, it was checked to you on tur and river
        and no one ahead of you, because of the J 10 you should 100% BET.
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition

# scenario6 50:25
    def test_bot_run_scenario6(self):
        """
        Should be raising, after checked on flop and turn, but code out turn only, makes it so
        that it covers more scenarios and still makes a lot of sense.
        """
        my_position = 2
        num_list = [14, 13, 10, 4, 4, 3]
        suit_list = ['S', 'S', 'D', 'H', 'C', 'D']
        big_blind = 0.2

        pot_size = 2.0
        total_pot_incl_bets = 4.0
        biggest_bet = 2.0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 19.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 1.73, 5: 26.32, 6: 0.0, 1: 53.6}
        stack_tracker_start_of_street = {2: 39.8, 3: 0, 4: 3.45, 5: 52.64, 6: 0, 1: 107.2}
        stack_tracker_my_turn_on_river = {2: 39.8, 3: 0, 4: 3.45, 5: 52.64, 6: 0, 1: 105.2}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}


        flop1, flop2 = [[13, 'D'], [7, 'D'], [6, 'D']], [[11, 'D'], [9, 'S'], [6, 'H']]
        turn1, turn2 = [[13, 'D'], [10, 'H'], [7, 'D'], [6, 'D']], [[12, 'D'], [11, 'D'], [9, 'S'], [6, 'H']]
        river1, river2 = [[13, 'D'], [11, 'H'], [10, 'H'], [7, 'D'], [6, 'D']], [[12, 'D'], [11, 'D'], [9, 'S'], [7, 'C'], [6, 'H']]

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
                                                                         pot_size)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario6 54:53
    def test_bot_run_scenario7(self):
        """
        TODO:change below it has not been updated.

        Should defo be betting this, given how it was played on flop and turn, or at least turn.

        I was aggressor on the turn, and hit the nut straight on the river which wasn't there on the turn.
        Other turn I have two pair.

        Just to note that SPR of opp is 2, and mine is higher.

        I think if SPR <= 3, should defo BET if I hit nut straight on the river when anyone bet on the turn, myself or opp,
        because nuts changed!

        It is heads up in this case, so let's add that too. Multi-way I prefer more equity on other board.
        """
        my_position = 3
        num_list = [14, 12, 11, 10, 8, 3]
        suit_list = ['C', 'S', 'D', 'H', 'C', 'S']
        big_blind = 0.2

        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 10.89
        SPR_of_table_not_including_me = {4: 0.0, 5: 2.11, 6: 0.0, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 39.19, 4: 0, 5: 7.6, 6: 0, 1: 0, 2: 0}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        flop1, flop2 = [[13, 'S'], [9, 'C'], [6, 'H']], [[6, 'C'], [3, 'H'], [2, 'C']]
        turn1, turn2 = [[13, 'S'], [9, 'C'], [6, 'H'], [3, 'C']], [[13, 'D'], [6, 'C'], [3, 'H'], [2, 'C']]
        river1, river2 = [[13, 'S'], [9, 'C'], [7, 'H'], [6, 'H'], [3, 'C']], [[13, 'D'], [12, 'H'], [6, 'C'], [3, 'H'], [2, 'C']]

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


# scenario8 57:22
    def test_bot_run_scenario8(self):
        """
        TODO:change below it has not been updated.

       100% should call. Don't hate a raise, but if he has nut flush then I don't love it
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario9 1:11:19
    def test_bot_run_scenario9(self):
        """
        TODO:change below it has not been updated.

        If you were ma9mo9, heads up in position.
        Both rivers completed with same nut straight, checked to you.
        If there was any betting on flop or turn, on river you HAVE TO BET as a bluff.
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario10 1:21:33
    def test_bot_run_scenario10(self):
        """
        TODO:change below it has not been updated.

        I like a bet on the river here for sure, after how it was played out on the flop and turn.
        Once opp checks turn AND river, you know he doesn't have much.

        Heads up BET is a must.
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
                                                                         pos_of_bettor_on_turn, chips_detection)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario11 7:16
    def test_bot_run_scenario11(self):
        """
        Continuation from flop scenario2, where the bot folded but changing it so that it calls.

        On the river after it has been checked on the turn; someone with SPR <= 1.5 has BET.
        And I am last to act (even if I was not last to act, guy who bet was not guy who bet on the flop).
        When board paired on the turn. I should call it off, checking if I do call it off here.

        It's folding.
        """
        my_position = 3
        num_list = [13, 11, 10, 8, 5, 2]
        suit_list = ['C', 'H', 'D', 'C', 'S', 'C']
        big_blind = 0.6

        pot_size = 14.4
        biggest_bet = 14.4
        chips_detection = {3: False, 4: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {4: 1.2, 5: 0.0, 6: 0, 1: 0.0, 2:0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}


        flop1, flop2 = [[9, 'S'], [4, 'H'], [3, 'D']], [[13, 'S'], [10, 'H'], [2, 'H']]
        turn1, turn2 = [[9, 'S'], [4, 'H'], [3, 'D'], [2, 'D']], [[13, 'S'], [10, 'H'], [2, 'H'], [2, 'S']]
        river1, river2 = [[12, 'C'], [9, 'S'], [4, 'H'], [3, 'D'], [2, 'D']], [[13, 'S'], [10, 'H'], [4, 'D'], [2, 'H'], [2, 'S']]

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