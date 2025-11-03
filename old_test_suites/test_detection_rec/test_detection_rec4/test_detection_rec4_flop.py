from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


class TestFlopScenarios:

    def set_up_fill_flop_ratings(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF

    def analyse_flop(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_flop1_summary, hand_ratings_flop2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor, bet_tracker):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, bet_tracker, no_players_in_pot,
                                                                                pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # dr4 scenario1 03:03
    def test_bot_run_scenario1(self):
        """
        I have top set one board - one toned flush.
        Other board I have second nut flush draw on one-toned flush board, and backdoor wrap draw.

        full-ring table, I am second last to act, there is a BET and a call behind me. SPR's a relatively shallow,
        some players deeper, my_SPR before any betting is 6. With this SPR I should 100% get it in.

        In Code I reckon, top set one-toned one board, if I have second nut flush draw or nut flush draw other board,
        then I should just get it in.

        Important thing is that on my top set it is one toned, this makes it less likely that I am dominated.

        In game it is only calling with the above scenario.

        ACTUALLY!!!! if you look at the hand by the river.
        My CALL on flop was much much better than a raise.

        Going to leave this for now.

        Just need to make sure that on the turn I am calling it off, because I have a TON of equity.
        """
        my_position = 5
        num_list = [12, 12, 11, 10, 9, 8]
        suit_list = ['S', 'D', 'S', 'S', 'H', 'C']
        big_blind = 0.1

        flop1, flop2 =[[12, 'H'], [4, 'S'], [2, 'H']], [[13, 'S'], [7, 'D'], [2, 'S']]
        biggest_bet = 3.0
        pot_size = 3.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 6.566666666666666
        my_SPR_before_any_betting = 6.566666666666666
        stack_tracker_start_of_street = {5: 19.7, 6: 5.0, 1: 24.4, 2: 11.4, 3: 8.4, 4: 94.2}
        stack_tracker_my_turn_on_flop = {5: 19.7, 6: 5.0, 1: 24.4, 2: 11.4, 3: 5.4, 4: 91.2}
        SPR_of_table_not_including_me = {5: 0, 6: 1.6666666666666667, 1: 8.133333333333333, 2: 3.8000000000000003,
                                         3: 2.8000000000000003, 4: 31.400000000000002}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        bet_tracker = {1: False, 2: False, 3: True, 4: True, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr4 scenario2 05:26
    def test_bot_run_scenario2(self):
        """
        Full-ring I am second last to act (IP), and have nut straight closed one flop, there is a flush draw that I do not have.
        Other board I have open-ended straight draw on rainbow flow with top pair. (And backdoor wrap on lowest cards).

        I should 100% BET; my SPR is 4.5, if I BET, and someone CALLs, ONE person, then it is basically all in on the turn,
        which is what I want. Or I take it down here.

        Code:
        - SPR <= 4.5
        - nut straight closed
        - Other board rainbow, top pair, open-ended straight draw, rainbow flop
          (OR Any two pair with open-ended straight draw)

        Above, GET IT IN.

        Added on flop analysis: low_spr_strat_on_flop
        """
        my_position = 5
        num_list = [12, 11, 10, 6, 5, 3]
        suit_list = ['C', 'S', 'D', 'C', 'C', 'H']
        big_blind = 0.4

        flop1, flop2 =[[13, 'D'], [11, 'D'], [9, 'C']], [[11, 'C'], [9, 'H'], [4, 'S']]
        biggest_bet = 0
        pot_size = 12
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR = 4.5
        my_SPR_before_any_betting = 4.5
        SPR_of_table_not_including_me = {5: 0, 6: 1.6666666666666667, 1: 6, 2: 11, 3: 1.1, 4: 1.1}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        bet_tracker = {1: False, 2: False, 3: False, 4: False, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition

# dr4 scenario3 06:17
    def test_bot_run_scenario3(self):
        """
        I have second set, second nut flush draw one flop, other flop I just have top pair and inside straight draw to second nut straight, and it is draw heavy.

        Some with SPR of 7ish BET, it two players call inbetween and I am last to act and fold.

        IDK it feels like I should call at least once.

        Just to mention on the turn the top card paired on the flop where I had second set.
        And oon other board nothing completed but I have second nut flush draw now, where I had nothing on the flop.

        TODO:comeback I don't hate the fold, what am I hoping to hit on the turn? Literally nothing is good, because I am not drawing to nuts.
        We are not short-handed and SPR is large enough for me to defo get away.

        After some thought I don't mind the FOLD.
        """
        return

# dr4 scenario4 08:30
    def test_bot_run_scenario4(self):
        """
        I have top two pair on rainbow flop, and nut wrap, nothing completed of course.
        Other flop nothing is completed, I have backdoor second nut flush draw and middle pair on the flop. I also have backdoor wrap draw.
        There is a flush draw on the flop which I don't have on the second flop.

        I am NOT IP, someone BET who has SPR of 25ish, should defo call at least once.
        """
        my_position = 2
        num_list = [13, 10, 9, 9, 8, 7]
        suit_list = ['H', 'D', 'S', 'D', 'H', 'S']
        big_blind = 0.4

        flop1, flop2 = [[13, 'S'], [7, 'D'], [6, 'H']], [[12, 'C'], [7, 'C'], [4, 'H']]
        biggest_bet = 4.8
        pot_size = 4.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 11.500000000000002
        my_SPR_before_any_betting = 11.500000000000002
        SPR_of_table_not_including_me = {2: 0, 3: 14.729166666666668, 4: 6.4375, 5: 23.4375, 6: 4.500000000000001,
                                         1: 7.104166666666667}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        bet_tracker = {1: False, 3: False, 4: False, 5:True, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition