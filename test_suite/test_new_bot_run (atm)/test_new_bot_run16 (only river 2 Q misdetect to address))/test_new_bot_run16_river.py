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
        On the river, if someone had bet, I would should CALL.
        In particular because of the hearts flush.

        Check that I do, and if not, then do. Especially if it has been checked on the flop and turn.

        CODEWISE:
        - one flush completed since flop, and different flush completed on river.
        I have both flushes, doesn't matter how high, I am IP and checked to me, and checked
        on flop and turn.

        Can bet from any position, since I am keeping it tight that flush completed on flop and one on turn.
        """
        my_position = 5
        num_list = [11, 9, 7, 6, 5, 3]
        suit_list = ['S', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.6

        pot_size = 3.6
        total_pot_incl_bets = 3.6
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 18.08
        SPR_of_table_not_including_me = {6: 8.79, 1: 0.0, 2: 27.22, 3: 0.0, 4: 55.14}
        stack_tracker_start_of_street = {5: 65.1, 6: 31.66, 1: 0, 2: 97.98, 3: 0, 4: 198.51}
        stack_tracker_my_turn_on_river = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        flop1, flop2 = [[13, 'S'], [8, 'S'], [7, 'D']], [[12, 'H'], [9, 'H'], [2, 'H']]
        turn1, turn2 = [[13, 'S'], [10, 'S'], [8, 'S'], [7, 'D']], [[12, 'H'], [9, 'H'], [3, 'D'], [2, 'H']]
        river1, river2 = [[13, 'S'], [10, 'S'], [8, 'S'], [7, 'D'], [6, 'S']], [[12, 'H'], [9, 'H'], [5, 'H'], [3, 'D'], [2, 'H']]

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


# scenario2 20:37
    def test_bot_run_scenario2(self):
        """
        Definitely should bet this on the river.

        Since I have second nut straight and blocking 3 of the 9's that make the nut straight.
        And it was checked on turn, though this is a bit inconsequential.
        Yeah it is inconsequential, as straight completed on the river.

        CODEWISE: say I have second nut straight and three of the nut straight cards are accounted for.
        Checked to me IP, then BET.
        """
        my_position = 6
        num_list = [14, 9, 9, 5, 5, 3]
        suit_list = ['C', 'C', 'D', 'S', 'H', 'H']
        big_blind = 0.4

        pot_size = 6.0
        total_pot_incl_bets = 6.0
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR_before_any_betting = 10.97
        SPR_of_table_not_including_me = {1: 15.25, 2: 4.64, 3: 39.41, 4: 3.17, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_flop = CALL

        flop1, flop2 = [[10, 'S'], [7, 'H'], [5, 'C']], [[8, 'D'], [7, 'C'], [2, 'H']]
        turn1, turn2 = [[11, 'S'], [10, 'S'], [7, 'H'], [5, 'C']], [[12, 'C'], [8, 'D'], [7, 'C'], [2, 'H']]
        river1, river2 = [[11, 'S'], [10, 'S'], [9, 'H'], [7, 'H'], [5, 'C']], [[12, 'C'], [8, 'D'], [7, 'C'], [6, 'D'], [2, 'H']]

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


# scenario3 24:34
    def test_bot_run_scenario3(self):
        """
        TODO: come back maybe; I don't hate the fold here actually. But don't hate a call either.
            Only reason to call is nut straight is blocked and straight completed on turn with no one betting.
            below has been changed to the scenario if you decide to add it.

        I would call this, if it was checked on the flop and turn, and
        nothing changed on the board where I have second nut straight,
        but other board completed/changed nuts big time.

        One gripe is that someone could have nut straight on the board where I have second nut
        straight and betting here, but worth a call still IMO given how it is played.
        To be a bit more certain could add that two of the nut straight cards are accounted for (5's)
        """
        my_position = 3
        num_list = [14, 13, 10, 8, 5, 2]
        suit_list = ['S', 'S', 'D', 'D', 'S', 'D']
        big_blind = 0.4

        pot_size = 4.0
        total_pot_incl_bets = 8.0
        biggest_bet = 4.0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 19.23
        SPR_of_table_not_including_me = {4: 23.39, 5: 5.92, 6: 0.0, 1: 3.9, 2: 7.54}
        stack_tracker_start_of_street = {3: 76.9, 4: 93.57, 5: 23.66, 6: 0, 1: 15.6, 2: 30.14}
        stack_tracker_my_turn_on_river = {3: 76.9, 4: 93.57, 5: 23.66, 6: 0, 1: 15.6, 2: 26.14}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}


        flop1, flop2 = [[12, 'D'], [5, 'C'], [3, 'C']], [[12, 'S'], [4, 'H'], [2, 'C']]
        turn1, turn2 = [[12, 'D'], [5, 'C'], [4, 'S'], [3, 'C']], [[12, 'S'], [4, 'H'], [3, 'D'], [2, 'C']]
        river1, river2 = [[12, 'D'], [5, 'C'], [4, 'S'], [4, 'C'], [3, 'C']], [[12, 'S'], [10, 'S'], [4, 'H'], [3, 'D'], [2, 'C']]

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


# scenario4 33.10 /33:40
    def test_bot_run_scenario4(self):
        """
        TODO: misdetected 2 for Q! Exactly the same as before!!! - look for the other scenario where it misdetected 2 of clubs for Q of clubs!!!

        Check that it is calling a BET, and FOLDING to a 3-bet.
        See what happens in this scenario.

        N.B. stop it from raising a BET. It is raising at the moment, when we hit a small overhouse.
        Look at result had we raised.
        N.B. if it was bet on the turn and we hit the overhouse on the river, THEN it's a different story.
        But no one BET.

        And I have nothing on the other board. If I had something then again, different story.
        I do have two pair, but straight is completed.

        CODEWISE:
        - Can say that if I rivered lowest overhouse and no bet on turn, and someone bets then just call.

        Nicee, it's actually folding when I change Q to 2. Or not so nice, I do want it to call.
        """
        my_position = 3
        num_list = [12, 9, 7, 5, 4, 4]
        suit_list = ['C', 'S', 'S', 'D', 'C', 'D']
        big_blind = 0.4

        pot_size = 6.8
        total_pot_incl_bets = 13.6
        biggest_bet = 6.8
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12.07
        SPR_of_table_not_including_me = {4: 13.0, 5: 2.76, 6: 0.0, 1: 3.89, 2: 4.99}
        stack_tracker_start_of_street = {3: 82.08, 4: 88.37, 5: 18.8, 6: 0, 1: 26.42, 2: 33.9}
        stack_tracker_my_turn_on_river = {3: 82.08, 4: 88.37, 5: 18.8, 6: 0, 1: 26.42, 2: 27.1}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}


        flop1, flop2 = [[14, 'C'], [7, 'D'], [4, 'S']], [[13, 'S'], [12, 'D'], [7, 'H']]
        turn1, turn2 = [[14, 'C'], [7, 'D'], [4, 'S'], [2, 'H']], [[13, 'S'], [12, 'D'], [9, 'C'], [7, 'H']]
        river1, river2 = [[14, 'C'], [7, 'D'], [4, 'S'], [2, 'H'], [2, 'S']], [[13, 'S'], [12, 'D'], [9, 'C'], [7, 'H'], [2, 'C']]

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


# scenario5 39:15
    def test_bot_run_scenario5(self):
        """
        Look from flop, imagine you called on flop, it was checked to you on tur and river
        and no one ahead of you, because of the J 10 you should 100% BET.

        CODEWISE:
        - Flop no board pair, one board paired on turn checked to you last to act and I checked, and on river I hit second nut house with overhouse avail checked to you last to act -> BET;
        your spr >= 3
        Fold to a raise (I think)
        """
        my_position = 4
        num_list = [13, 11, 10, 7, 6, 2]
        suit_list = ['D', 'H', 'H', 'H', 'C', 'C']
        big_blind = 0.4

        pot_size = 14.4
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 6
        SPR_of_table_not_including_me = {1:10, 2: 0.0, 3: 1.5, 4: 0.0, 5:0}
        am_i_in_position_to_bettor = False
        biggest_bet = 0
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}


        flop1, flop2 = [[14, 'H'], [11, 'C'], [3, 'H']], [[14, 'D'], [9, 'C'], [8, 'C']]
        turn1, turn2 = [[14, 'H'], [11, 'C'], [10, 'C'], [3, 'H']], [[14, 'D'], [9, 'C'], [9, 'H'], [8, 'C']]
        river1, river2 = [[14, 'H'], [11, 'C'], [11, 'S'], [10, 'C'], [3, 'H']], [[14, 'D'], [9, 'C'], [9, 'H'], [8, 'C'], [2, 'S']]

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
                                                                         biggest_bet)
        breakpoint()
        assert action_on_river == 'BET'
        assert not check_raise_hand_condition


# scenario6 54:53
    def test_bot_run_scenario7(self):
        """
        Should defo be betting this, given how it was played on flop and turn, or at least turn.

        Checked on the flop where one straight completed, and nothing completed on other flop.

        I was aggressor on the turn, and hit the nut straight on the river which wasn't there on the turn.
        Other turn I have two pair.

        Just to note that SPR of opp is 2, and mine is higher. (but no need to code this)

        I think if SPR <= 3, should defo BET if I hit nut straight on the river when anyone bet on the turn, myself or opp,
        because nuts changed!

        It is heads up in this case, so let's add that too. Multi-way I prefer more equity on other board.

        The two pair on the board where straight completed on flop, can add that in to CALL A RAISE!; but to bet the nut straight on one board is enough :)

        Nice, recent other scenario where I added this; no not straight on turn but hit it on river; and I was bettor on turn.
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
       100% should call. Don't hate a raise, but if he has nut flush then I don't love it
        """
        my_position = 6
        num_list = [11, 6, 5, 5, 2, 2]
        suit_list = ['H', 'C', 'S', 'H', 'C', 'D']
        big_blind = 0.2

        pot_size = 1.4
        total_pot_incl_bets = 2.8
        biggest_bet = 1.4
        chips_detection = {6: False, 1: False, 2: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: False, 3: False, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 31.41
        SPR_of_table_not_including_me = {1: 0.0, 2: 8.25, 3: 38.11, 4: 5.33, 5: 0.0}
        stack_tracker_start_of_street = {6: 43.98, 1: 0, 2: 11.55, 3: 53.35, 4: 7.46, 5: 0}
        stack_tracker_my_turn_on_river = {6: 43.98, 1: 0, 2: 11.55, 3: 51.95, 4: 0, 5: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}


        flop1, flop2 = [[13, 'S'], [12, 'C'], [4, 'H']], [[13, 'H'], [10, 'S'], [8, 'H']]
        turn1, turn2 = [[13, 'S'], [12, 'C'], [7, 'C'], [4, 'H']], [[13, 'H'], [10, 'S'], [8, 'H'], [4, 'C']]
        river1, river2 = [[13, 'S'], [12, 'C'], [7, 'C'], [4, 'H'], [3, 'D']], [[13, 'H'], [10, 'S'], [8, 'H'], [6, 'H'], [4, 'C']]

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


# scenario9 1:11:19
    def test_bot_run_scenario9(self):
        """
        If you were ma9mo9, heads up in position, you are IP and checked to you.
        Both rivers completed with same nut straight, crucially on turn, neither of these were the nut straight****
        If there was any betting on flop or turn, on river you HAVE TO BET as a bluff.

        Below, I'll code out the scenario where I DO NOT have the nut straight, and pretend that I was ma9mo9
        And say it was BET on the turn by opp then checked on the river.
        """
        my_position = 5
        num_list = [14, 12, 8, 7, 7, 2]
        suit_list = ['S', 'C', 'H', 'H', 'D', 'D']
        big_blind = 0.4

        pot_size = 43.20
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {6:0, 2: 0.0, 3: 0.0, 4: 0.0, 5:15}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3}


        flop1, flop2 = [[14, 'H'], [7, 'S'], [3, 'H']], [[7, 'C'], [6, 'S'], [5, 'D']]
        turn1, turn2 = [[14, 'H'], [8, 'C'], [7, 'S'], [3, 'H']], [[8, 'D'], [7, 'C'], [6, 'S'], [5, 'D']]
        river1, river2 =  [[14, 'H'], [11, 'S'], [8, 'C'], [7, 'S'], [3, 'H']], [[11, 'S'], [8, 'D'], [7, 'C'], [6, 'S'], [5, 'D']]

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


# scenario10 1:21:33
    def test_bot_run_scenario10(self):
        """
        I like a bet on the river here for sure, after how it was played out on the flop and turn.
        Once opp checks turn AND river, you know he doesn't have much.

        Heads up BET is a must.

        CODEWISE:
        - heads up, I am ip
        - I bet on flop with trips bcp, non-paired card is higher than trips, so potential overhouse out there
        - on the turn it went check check
        - and flush completed on the other river, which wasn't there on flop, or rather a different flush completed on the river, added both.
        - Opp checked on river (or rather min bets)
        my SPR is roughly 2 and opp's is roughly 3; I should for sure BET as bluff.
        """
        my_position = 6
        num_list = [14, 8, 5, 5, 3, 3]
        suit_list = ['D', 'H', 'S', 'D', 'C', 'D']
        big_blind = 0.4

        pot_size = 32
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2
        SPR_of_table_not_including_me = {1:3.3, 2: 0.0, 3: 0.0, 4: 0.0, 5:0}
        am_i_in_position_to_bettor = False
        biggest_bet = 0.4
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}


        flop1, flop2 = [[8, 'D'], [6, 'D'], [2, 'C']], [[11, 'H'], [8, 'S'], [8, 'C']]
        turn1, turn2 = [[14, 'C'], [8, 'D'], [6, 'D'], [2, 'C']], [[11, 'H'], [8, 'S'], [8, 'C'], [7, 'H']]
        river1, river2 = [[14, 'C'], [9, 'C'], [8, 'D'], [6, 'D'], [2, 'C']], [[13, 'C'], [11, 'H'], [8, 'S'], [8, 'C'], [7, 'H']]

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