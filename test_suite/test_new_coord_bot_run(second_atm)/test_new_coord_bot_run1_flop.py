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
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor, bet_tracker):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, bet_tracker, no_players_in_pot,
                                                                                pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # new_coord_bot_run1 3:17
    def test_new_coord_bot_run_scenario1(self):
        """
        On the flop, I am last to act, there's a bet and a call.

        I have top set one board, two-toned draw heavy board.

        Other board I have a second nut wrap but it has flush draw that I DO NOT have.

        I get it in, and lose quite badly;
        What I want to change is this.
        - In this situation NOW in real life I would 100% call rather than get it in.
        - I should get it in if I have a combo draw on the other board, if it is wet
        OR I should have a big wrap draw on a rainbow board / top two pair or set with
        wrap/straight draw on rainbow board.
        - OR I have wrap draw like I do in this hand on draw heavy board with flush draw.
        BUT on my top set board it is raiinbow.

        - ANOTHER CONSIDERATION is if I am IP, if I am IP, calling is usually much better,
        especially if SPR is >= 3.
        - If I am OOP, then there is a stronger argument for raising, since it's not great
        playing OOP on later streets.

        Ohh it is calling... I intervened and raised...
        """
        my_position = 6
        num_list = [13, 10, 9, 9, 8, 8]
        suit_list = ['H', 'D', 'S', 'H', 'H', 'D']
        big_blind = 0.2

        flop1, flop2 = [[8, 'C'], [7, 'S'], [3, 'C']], [[12, 'D'], [11, 'S'], [6, 'S']]
        pot_size = 6.0
        total_pot_incl_bets = 18.0
        biggest_bet = 6.0
        chips_detection = {6: False, 1: False, 2: True, 3: False, 4: False, 5: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 9.5
        SPR_of_table_not_including_me = {1: 4.2, 2: 6.47, 3: 0.0, 4: 11.0, 5: 3.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_flop = CALL
        bet_tracker = {5: True, 3: False, 1: False, 4: False, 2: True}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition


# new_coord_bot_run2 4:13
    def test_new_coord_bot_run_scenario2(self):
        """
        I would check this in the past, but with my new mindset I would 100% bet this.

        I am second last to act (IP) in a full-ring game.

        One flop, closed-straight is completed with flush draw on board; 3 4 7
        Other flop is rainbow K J 5 nothing completed, I have top two pair with
        full wrap; A K Q J 10 4.

        Checked to me. I should 10000% bet. SINCE I AM IP; this is the most important factor.
        I should say if SPR >= 3. But I think I'd bet even if it was lower.
        If you think about who can/should continue it's someone who has set with strong flush draw,
        or set with made straight, which is not easy to have.
        """
        my_position = 5
        num_list = [14, 13, 12, 11, 10, 4]
        suit_list = ['H', 'C', 'C', 'H', 'D', 'C']
        big_blind = 0.2

        flop1, flop2 = [[7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [5, 'S']]
        pot_size = 3.5
        total_pot_incl_bets = 3.5
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {6: 7.0, 1: 18.94, 2: 0.0, 3: 18.66, 4: 10.49}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_flop = CALL
        bet_tracker = {5: False, 3: False, 1: False, 4: False, 2: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert check_raise_hand_condition