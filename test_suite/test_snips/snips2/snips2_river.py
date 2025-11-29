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