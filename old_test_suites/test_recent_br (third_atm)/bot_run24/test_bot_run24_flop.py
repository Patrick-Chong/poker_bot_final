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

    # bot_run24 00:42
    def test_bot_run_scenario1(self):
        """
        I have top set on toned straight board, other flop closed straight completed where I am blocking two of the straight completing cards,
        and I have straight draw (to non nuts).
        i.e. 8 8 7 in my hand and the flop is 9 7 6.

        SPR has very high, like 17+ or higher. (in Code I would say SPR >= 13 then BET)

        I am OOP full-ring, or 4 of us. I should bet if it has not been bet before me, and call any raise?
        Or just code the betting for now, can deal with raises later when we hit that scenario.

        In this case I bet manually and everyone folded.

        CODING:
        - Creating new flop attribute where I am blocking the straight completing cards.
        See two_straight_blockers_in_my_hand_flop1
        """
        my_position = 1
        num_list = [14, 11, 11, 8, 8, 7]
        suit_list = ['C', 'H', 'D', 'S', 'H', 'H']
        big_blind = 0.2

        flop1, flop2 =[[9, 'H'], [7, 'C'], [6, 'D']], [[11, 'C'], [10, 'H'], [5, 'D']]
        pot_size = 1.20
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 20
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {6: 14.72, 1: 0.0, 2: 12.0, 3: 8.88, 4: 13.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = { 3: False, 1: False, 4: False, 6: False, 2: False}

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

# bot_run24 12:51
    def test_bot_run_scenario2(self):
        """
        Need to sort out pot_size when it is < 1 and bb is 0.2.

        Pot_size is 0.72, this happens sometimes.

        Yepp got it sorted, I had a bit of a debug in the pot_size*100 logic.
        Now it's fixed; in this case it now won't multiply it by 100, since bb is 0.1.
        """



# bot_run24 24:20
    def test_bot_run_scenario3(self):
        """
        Another flow issues - biggest_bet was detected as 23.3, it's because first time stacks was like 23.3,
        and by the time it is mu turn stack, stack is 0.
<<<<<<< HEAD
        But in app_old.py I calculate biggest_bet by filtering out players who have folded.
||||||| e8ffbae
        But in app.py I calculate biggest_bet by filtering out players who have folded.
=======
        But in app_new.py I calculate biggest_bet by filtering out players who have folded.
>>>>>>> 263bd42b1f11efc33f0a503ac82d15ac77356462

        So how/why??

        If you look at fold_tracker, they actually haven't folded in this case which is correct.
        But then why is their stack set to 0?


        biggest_bet = 23.3
        pot_size = 210.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 0.94
        my_SPR_before_any_betting = 0.1
        stack_tracker_start_of_street = {6: 21.8, 1: 33.6, 2: 56.03, 3: 3.7, 4: 23.3, 5: 19.7}
        stack_tracker_my_turn_on_flop = {6: 21.8, 1: 33.6, 2: 56.0, 3: 3.7, 4: 0, 5: 0}
        SPR_of_table_not_including_me ={1: 0.16, 2: 0.27, 3: 0.02, 4: 0.11, 5: 0.09}
        am_i_in_position_to_bettor =False

        TODO: add that if someone has gone all-in, make a noise; by looking at the stacks first time on street vs. my_turn.
        TODO: AND if total_pot_size is not greater than equal to those all-ins
        """
