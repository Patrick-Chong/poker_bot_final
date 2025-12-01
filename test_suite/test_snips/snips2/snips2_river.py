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

    # scenario1 continuation turn scenario1
    def test_bot_run_scenario1(self):
        """
        I hit second nut house bcp on turn and was aggressor in position heads up.
        Other board straight 3 of same nums is blocked and i have flush draw.

        On river, a higher card hit, I have third nut house bcp.
        And other board paired too where straight was completed, and I have trips there.

        Checked to me again on river and SPR is 3;
        There is a case for checking, but I like a BET.

        It's checking.

        The only scary thing is that my second nut house bcp on the river is third house.
        But I still think BET. If nuts

        I don't hate checking because I have showdown; so perhaps code up on OTHER board
        what I would BET. I would say like in this case where straight was completed and board paired.
        OR if flush completed and I have flush. Or I hit any trips or house on other board;
        if it is checked to me -> BET. And fold to a raise.

        I actually like a BET on ANY river as long as it is checked to me and I was aggressor and have house.

        In the spirit of playing equity, if I have anything on other board, then BET if checked to me.
        """
        my_position = 5
        num_list, suit_list = [12, 9, 6, 5, 3, 3], ['D', 'S', 'D', 'H', 'S', 'C']
        big_blind = 0.2

        pot_size = 32.66
        biggest_bet = 0
        stack_tracker_start_of_street = {5: 25.2, 6: 0, 1: 107.45, 2: 0, 3: 39.98, 4: 0}
        stack_tracker_my_turn_on_river = {5: 25.2, 6: 0, 1: 96.95, 2: 0, 3: 0, 4: 0}
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 8
        SPR_of_table_not_including_me = {6: 0.0, 1: 0, 2: 3, 3: 0, 4: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 14,
                             'total_pot_incl_bets_on_flop': 14, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 6, 'pot_size_on_turn': 32.66,
                             'total_pot_incl_bets_on_turn': 32.66,}
        short_stack_all_in_bet = False

        flop1, flop2 = [[13, 'D'], [12, 'S'], [12, 'H']], [[11, 'S'], [9, 'D'], [8, 'C']]
        turn1, turn2 = [[13, 'H'], [12, 'H'], [12, 'S'], [6, 'D']], [[11, 'D'], [9, 'S'], [8, 'C'], [7, 'S']]
        river1, river2 = [[13, 'D'], [12, 'H'], [12, 'S'], [10, 'C'], [6, 'D']],[[11, 'S'], [9, 'C'], [9, 'D'], [8, 'C'], [7, 'S']]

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


# scenario2 00:33
    def test_bot_run_scenario2(self):
        """
        Interesting one.

        I am OOP heads up.

        Where opp bet on the flop where neither board is paired, one board pairs on turn, opp checks.
        On river I have any house (underhouse in this case).
        And other board 3 straight cards (can code 2) blocked.

        SPR is 2, I like a BET here, with any SPR to be fair.
        CODE UP the blocking, it is important, or code up nothing completed, or unusual straight completed**

        CODEWISE:
        - opp bet on flop no board paired, on turn paired and opp checked; on river I have house on board that is paired
        - other board either nothing completed, i am blocking nut straights (2 of same nums), or unusual straight completed
        """
        my_position = 4
        num_list, suit_list = [12, 12, 10, 5, 5, 4], ['S', 'H', 'S', 'C', 'D', 'C']
        big_blind = 2

        pot_size = 40
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {6: 2, 1: 0, 2: 3, 3: 0, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 10, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 40,
                             'total_pot_incl_bets_on_turn': 40,}
        short_stack_all_in_bet = False

        flop1, flop2 = [[13, 'H'], [9, 'H'], [6, 'S']],[[14, 'C'], [10, 'H'], [9, 'D']]
        turn1, turn2 = [[13, 'D'], [13, 'H'], [9, 'H'], [6, 'S']],[[14, 'C'], [10, 'H'], [9, 'D'], [5, 'S']]
        river1, river2 = [[13, 'D'], [13, 'H'], [12, 'C'], [9, 'H'], [6, 'S']],[[14, 'C'], [10, 'H'], [9, 'D'], [8, 'D'], [5, 'S']]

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


# scenario3 00:36
    def test_bot_run_scenario3(self):
        """
        Continuation from turn scenario3.

        Perfect, I am betting.

        I am calling a BET and folding to 3-bet, I don't like either.

        Given how it was played on the turn, I'd love to get this in!

        TODO:
            I think generally you want it like this:
            - if I was aggressor on turn, and I have nut straight on one river, and second nuts whatever on other,
            AND the nut straight completed on river, you like to get this in. Or CALL a 3-bet at the very least.
            - Only other nuts/second nuts can be houses? e.g. if you have some house on turn and were aggressor, and on river you still have that
            AND on other river you hit nut straight, you should be willing to CALL a 3-bet at least.
            (see scenario4 below)

            - Also added just below this scenario in the river analysis code;
            If checked on the turn and I hit second nut straight one river and the nut straight on the other river;
            if it has been three bet I will check that the nut straight cards are not made up of the same cards;
            Otherwise I will call any bet or bet myself if it has been checked before me.
        """
        my_position = 4
        num_list = [14, 11, 8, 7, 5, 4]
        suit_list = ['D', 'S', 'S', 'C', 'C', 'S']  # didn't change, doesn't matter I have no flush draw or flush
        big_blind = 2

        pot_size = 32.66
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {6: 3, 1: 0, 2: 3, 3: 0, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 10, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 10,
                             'total_pot_incl_bets_on_turn': 10}
        short_stack_all_in_bet = False

        flop1, flop2 = [[12, 'D'], [9, 'H'], [5, 'C']],  [[14, 'H'], [10, 'S'], [5, 'D']]
        turn1, turn2 = [[12, 'D'], [10, 'D'], [9, 'H'], [5, 'C']],  [[14, 'H'], [10, 'S'], [6, 'C'], [5, 'D']]
        river1, river2 = [[12, 'D'], [10, 'D'], [9, 'H'], [5, 'C'], [2, 'S']],  [[14, 'H'], [10, 'S'], [6, 'C'], [5, 'D'], [4, 'D']]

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

    # scenario4 continuation from river scenario3 above
    def test_bot_run_scenario4(self):
        """
        See scenario3 above I describe this scenario there where I am aggressor with any house on the turn
        and on river I hit nut straight on one river and still have house on other river;
        I should be willing to raise/call a 3-bet here.

        I am coding so that i hit underhouse on turn.

        Nice it is betting and getting it in!
        Yepp there was a scenario similar to it/
        """
        my_position = 4
        num_list = [14, 11, 8, 7, 5, 5]
        suit_list = ['D', 'S', 'S', 'C', 'C', 'S']  # didn't change, doesn't matter I have no flush draw or flush
        big_blind = 2

        pot_size = 32.66
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 6.3
        SPR_of_table_not_including_me = {6: 3, 1: 0, 2: 3, 3: 0, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 10, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 10,
                             'total_pot_incl_bets_on_turn': 10}
        short_stack_all_in_bet = False

        flop1, flop2 = [[12, 'D'], [9, 'H'], [5, 'C']], [[14, 'H'], [10, 'S'], [5, 'D']]
        turn1, turn2 = [[10, 'D'], [10, 'C'], [9, 'H'], [5, 'C']], [[14, 'H'], [10, 'S'], [6, 'C'], [5, 'D']]
        river1, river2 = [[10, 'D'], [10, 'C'], [9, 'H'], [5, 'C'], [2, 'S']], [[14, 'H'], [10, 'S'], [6, 'C'],
                                                                                [5, 'D'], [4, 'D']]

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


# scenario5 1:14
    def test_bot_run_scenario5(self):
        """
        I hit nut straight on one river that wasn't there on turn, and other board paired ON RIVER and I have any house,
        And either myself or opp were aggressors on turn, on river I am IP it has been bet -> RAISE.

        It is indeed raising! Nope is a mistake in code for a particular scenario, but corrected now and it is calling.

        But I like a raise for sure, so let's code it up.

        CODEWISE:
        - I hit nut straight and some house on the river that was not there on the turn, and either myself or
        opp bet on turn.
        """
        my_position = 6
        num_list = [14, 13, 6, 5, 3, 2]
        suit_list = ['S', 'H', 'D', 'C', 'H', 'H']
        big_blind = 2

        pot_size = 90
        biggest_bet = 45
        chips_detection = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {1: 1.5, 2: 3, 3: 0, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 30, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 6, 'pot_size_on_turn': 30,
                             'total_pot_incl_bets_on_turn': 30}
        short_stack_all_in_bet = False

        flop1, flop2 = [[12, "S"], [10, "S"], [6, "H"]], [[11, "C"], [10, "H"], [4, "H"]]
        turn1, turn2 = [[12, "S"], [10, "S"], [6, "H"], [2, "S"]], [[11, "C"], [10, "H"], [4, "H"], [3, "D"]]
        river1, river2 = [[12, "S"], [10, "S"], [6, "H"], [2, "S"], [2, "C"]], [[12, "C"], [11, "C"], [10, "H"], [4, "H"], [3, "D"]]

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


# scenario6 1:23
    def test_bot_run_scenario6(self):
        """
        Check that I am betting with ANY house and nut straight on other river.
        If I am IP checked to me.

        Or IF IT HAS BEEN BET, code this:
            For heads up;
            - if house was there on turn already OR nut straight on turn already and checked around, then RAISE on river
            - if both were made on river and heads up, RAISE
            - if multiway, call.

        It is betting if checked to me IP heads up.
        Let's see if he bets heads up. It is only calling, I like a raise.

        """
        my_position = 6
        num_list = [8, 6, 6, 5, 5, 4]
        suit_list = ['D', 'D', 'H', 'C', 'S', 'H'] # didn't change, doesn't matter I have no flush draw or flush
        big_blind = 2

        pot_size = 32.66
        biggest_bet = 0
        chips_detection = {5: True, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {6: 3, 1: 0, 2: 3, 3: 0, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 8, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 2, 'pot_size_on_turn': 8,
                             'total_pot_incl_bets_on_turn': 8}
        short_stack_all_in_bet = False

        flop1, flop2 = [[13, "D"], [13, "H"], [10, "D"]], [[14, "C"], [6, "C"], [3, "S"]]
        turn1, turn2 = [[14, "D"], [13, "D"], [13, "H"], [10, "D"]], [[14, "C"], [7, "H"], [6, "C"], [3, "S"]]
        river1, river2 = [[14, "D"], [13, "D"], [13, "H"], [10, "D"], [6, "S"]], [[14, "C"], [13, "S"], [7, "H"], [6, "C"], [3, "S"]]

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


# scenario7 2:14 continuation6 from turn scenario
    def test_bot_run_scenario7(self):
        """
        Continuation from turn scenario6 where I bet into the whole table,
        and on river I am IP to one opponent heads up.

        I had top two pair above ten, where top pair is ace on the turn.
        Other board I had a big draw where straight completed (I am representing straight too).

        Board paired on straight board, and on board where i have top two pair straight completed
        it is closed without one combination and the board pair blocks two of the nut straight nums.
        (This second part is crucial!)

        It is checked to me with SPR of about 2; I think even if 1 I bet? I really like a bet here (I think)
        GO for it.

        NOTE: even if board DID not pair, I would bluff the same, but say one of the 8's is in my hand,
        i.e. two of the same nums that complete the nut straight accounted for.
        Which makes up the nut straight that only has one combi where i have top two pair with the ACE;
        as this is likely good.

        """
        my_position = 4
        num_list = [14, 11, 10, 5, 5, 2]
        suit_list = ['C', 'D', 'H', 'H', 'D', 'C']
        big_blind = 0.6

        pot_size = 48.6
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.1
        SPR_of_table_not_including_me = {6: 3, 1: 0, 2: 0, 3: 4, 4: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 4, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 12.5,
                             'total_pot_incl_bets_on_turn': 12.5}
        short_stack_all_in_bet = False

        flop1, flop2 = [[9, "D"], [6, "C"], [3, "C"]],[[11, "H"], [9, "C"], [3, "D"]]
        turn1, turn2 = [[9, "D"], [8, "S"], [6, "C"], [3, "C"]],[[14, "S"], [11, "H"], [9, "C"], [3, "D"]]
        river1, river2 = [[9, "D"], [8, "S"], [8, "D"], [6, "C"], [3, "C"]], [[14, "S"], [11, "H"], [9, "C"], [7, "H"], [3, "D"]]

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