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

    # scenario1 24:42 TIMING is not right, but doesn't matter, the river run out of time is fixed.
    def test_bot_run_scenario1_1(self):
        """
        TODO: MONITOR - Ran out of time to BET!

        Should be fixed by now; seen lots of scenarios where I have been first to act on river.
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


# scenario1 26:17
    def test_bot_run_scenario1(self):
        """
        TODO: POTENTIALLY COME BACK TO BELOW; some reason for calling but a fold isn't aweful
            since I have absolutely nothing on other board, so it is literally a bluff catcher
            one thing worth considering is that it is the LAST guy who bet, and that I am closing the action.
        Not sure about this one, I bet the turn, not even sure I should be betting the turn;
        if I was LAST to act, then I don't mind turn bet. CHANGED IT****** to exactly this; the next day when I thought about it.

        I added a turn scenario, it should NOT be betting. I think because it was IP.
        Yeah I defo don't like the bet, unless I was LAST to act, even then not loving it but acceptable.
        See note above, I changed it to only bet if I am last to act and short-handed/heads up.

        So I wouldn't really be in this position.
        """
        my_position = 4
        num_list = [9, 7, 6, 5, 5, 2]
        suit_list = ['H', 'S', 'S', 'H', 'C', 'H']
        big_blind = 0.2

        pot_size = 16.8
        total_pot_incl_bets = 33.6
        biggest_bet = 16.8
        chips_detection = {4: False, 5: True, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: True, 1: True, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.17
        SPR_of_table_not_including_me = {5: 1.4, 6: 0.0, 1: 0.0, 2: 1.8, 3: 0.0}
        stack_tracker_start_of_street = {4: 36.5, 5: 23.48, 6: 0, 1: 0, 2: 30.18, 3: 0}
        stack_tracker_my_turn_on_river = {4: 0.0, 5: 30.18, 6: 0, 1: 0, 2: 0, 3: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}

        flop1, flop2 = [[9, 'S'], [8, 'S'], [3, 'H']], [[12, 'H'], [10, 'D'], [6, 'C']]
        turn1, turn2 = [[13, 'C'], [9, 'S'], [8, 'S'], [3, 'H']], [[12, 'H'], [10, 'D'], [6, 'C'], [5, 'D']]
        river1, river2 = [[14, 'D'], [13, 'C'], [9, 'S'], [8, 'S'], [3, 'H']], [[12, 'H'], [10, 'D'], [10, 'S'], [6, 'C'], [5, 'D']]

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

# scenario2 34:33
    def test_bot_run_scenario2(self):
        """
        I actually folded a few streets ago, but pretending I haven't folded**

        Heads up or short-handed if checked to me last to act, and checked on the turn,
        make sure I BET here on the river. Or CALLING a single BET.

        Nicee it is betting.

        Ahh but it is folding to a bet.

        CODEWISE:
        - if checked on the flop and turn, and on river we are short-handed, it has been bet but not 3-bet.
        - I have second nut house with overhouse avail
        - And trips on other board
        CALL a bet.

        TODO: add that on the board where I have trips no straight or flush completed? - I prefer this.
           because in this scenario the flush completes and I don't love the call
        """
        my_position = 3
        num_list = [10, 8, 7, 7, 6, 3]
        suit_list = ['D', 'D', 'S', 'D', 'D', 'C']
        big_blind = 0.2

        pot_size = 2.6
        total_pot_incl_bets = 10.6
        biggest_bet = 0.6999999999999993
        chips_detection = {2: False, 3: False, 4: True, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {3: 0, 4: 10, 5: 5, 6: 0.0, 1: 10}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}

        flop1, flop2 = [[13, 'H'], [10, 'S'], [7, 'H']], [[12, 'H'], [3, 'S'], [3, 'H']]
        turn1, turn2 = [[13, 'H'], [10, 'S'], [7, 'H'], [5, 'D']], [[12, 'H'], [4, 'D'], [3, 'S'], [3, 'H']]
        river1, river2 = [[13, 'H'], [10, 'H'], [10, 'S'], [7, 'H'], [5, 'D']], [[12, 'H'], [4, 'D'], [4, 'H'], [3, 'S'], [3, 'H']]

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
