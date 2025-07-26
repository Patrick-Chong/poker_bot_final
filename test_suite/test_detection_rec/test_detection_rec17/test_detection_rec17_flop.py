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

    # dr17 scenario1 00:00
    def test_bot_run_scenario1(self):
        """
        I have nut straight closed with higher than 10 flush draw.

        Other board is rainbow, I have open ended straight draw, with top pair (two backdoor flushes).

        Someone BET and I am in position to them, they have SPR of 5 or just above it. I have SPR much higher.
        Any SPR <= 6, defo get it in on the following:

        - Nut straight closed with 10 or higher flush draw.
        - Other flop any straight draw rainbow flop
        - SPR <= 6 between myself and OPP -> GET IT IN.
        """
        my_position = 4
        num_list = [13, 12, 9, 7, 5, 2]
        suit_list = ['H', 'D', 'D', 'C', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[9, 'C'], [4, 'H'], [3, 'D']], [[8, 'C'], [6, 'D'], [5, 'D']]
        biggest_bet = 15.000000000000007
        pot_size = 15
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 9.92
        my_SPR_before_any_betting = 992.0
        SPR_of_table_not_including_me = {4: 0, 5: 0.0, 6: 7.55, 1: 4.59, 2: 15.37, 3: 4.1}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3}
        bet_tracker = {5: False, 2: False, 3: False, 1:True, 6: False}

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

    # dr17 scenario2 00:50
    def test_bot_run_scenario2(self):
        """
        I have top set nothing completed rainbow flop.

        Other flop straight completed, but I have straight draw to higher straight, rainbow flop too.

        Not sure about getting it in, but I don't hate getting it in.
        Because I could be getting rolled. Or I could be rolling opp.

        I don't mind a call actually, but I do like a raise. In two minds on this one.
        I think get it in. My thinking is that if it is multi-way and opp's likely have the nut straight.
        Then I am getting in my money more than good, and heads up, I'm 99% sure I have 50% or more on the flop, overall.

        Actually, I like the call, IF I had two pair or set on the straight draw board, THEN GET IT IN.
        I'LL CODE THIS UP.

        Right - it is getting it in, check where this is driven from.
        """
        my_position = 3
        num_list = [13, 13, 9, 8, 7, 3]
        suit_list = ['H', 'D', 'H', 'C', 'H', 'H']
        big_blind = 0.6

        flop1, flop2 = [[13, 'C'], [12, 'S'], [2, 'H']], [[8, 'D'], [6, 'C'], [4, 'S']]
        biggest_bet = 3.6
        pot_size = 3.6
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 30
        my_SPR_before_any_betting = 60
        SPR_of_table_not_including_me = {4: 0, 5: 30, 6: 0, 1: 50, 2: 20}
        am_i_in_position_to_bettor = True
        extra_information = {'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}
        bet_tracker = {5: False, 2: True, 3: False, 1:False, 6: False}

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

# dr17 scenario3 7:28
    def test_bot_run_scenario3(self):
        """
        I have trips tcp with 4/5 overcards;

        Other board I have inside straight draw on rainbow board, two backdoor flush draws.
        IDEA: should we say at least 3 cards higher than 10 get it in?

        Check in this scenario that I am getting it in, I bet and someone raises! - what a dream.

        Two things:
        1) It's FOLDING
        2) But pot_size detected as 0.162, but with most recent code it detect 16.2, which is the correct value.

        N.B. it is getting it in if I had nut wrap on rainbow flop.
        It's folding to open ended straight draw - I'll correct that here too, call at least, if not get it in!



        TODO: SPR of others in pot not incl me seems to be calculating SPR based on the largest BET amount.
        TODO: ABOVE TO DO IS SOLVED, SEE BELOW;
        But I think I just want it to be their stack / pot size?
        But it is calculating it with the assumption to someone 3-bet, so think if this is right in fact.

        Yeah.. it is wrong, no matter what the Opp's SPR should always be their stack_size / pot_size.
        Don't care about any other SPR's than this if you think about it. This tells you everything you need to
        know in terms of SPR.
        """
        my_position = 5
        num_list = [14, 13, 11, 11, 9, 5]
        suit_list = ['S', 'C', 'H', 'D', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[12, 'S'], [9, 'C'], [6, 'D']], [[5, 'H'], [5, 'D'], [2, 'D']]
        biggest_bet = 81.0
        pot_size = 16.2
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 3
        my_SPR = 2.02
        my_SPR_before_any_betting = 1008.64
        SPR_of_table_not_including_me = {5: 0, 6: 0.24, 1: 1.96, 2: 1.67, 3: 2.25, 4: 1.73}
        am_i_in_position_to_bettor = True
        extra_information = {'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        bet_tracker = {5: False, 2: True, 3: False, 1:False, 6: False}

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

# dr17 scenario4 13:08
    def test_bot_run_scenario4(self):
        """
        Just checking that I am betting, and I am.

        It is getting it in, which is expected, so nothing to do.
        """
        my_position = 1
        num_list = [13, 9, 9, 4, 3, 2]
        suit_list = ['S', 'H', 'C', 'S', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[11, 'H'], [5, 'D'], [3, 'S']], [[9, 'S'], [6, 'D'], [4, 'C']]
        biggest_bet = 0
        pot_size = 9.6
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 30
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {5: 0, 6: 11, 2: 12, 3: 0, 4: 11}
        am_i_in_position_to_bettor = False
        extra_information = {'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        bet_tracker = {5: False, 2: False, 3: True, 6: False}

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

# dr17 scenario5 13:47
    def test_bot_run_scenario5(self):
        """
        Just checking that I am betting. It is betting.

        Actually it is getting it in from something I added recently, not sure about that.

        I prefer to get it in if I have two pair and flush draw, but just flush draw, nah defo not.
        Can call a 3-bet IP. But not get it in.

        What I coded before was that on the board I have top set, if it is one-toned, then I will get it in
        with a weaker_draw on the other board. Not so sure.
        """
        my_position = 6
        num_list = [13, 13, 13, 7, 6, 4]
        suit_list = ['H', 'C', 'D', 'D', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'S'], [11, 'H'], [5, 'C']], [[11, 'C'], [10, 'C'], [8, 'S']]
        biggest_bet = 0
        pot_size = 4.2
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 70
        my_SPR_before_any_betting = 70
        SPR_of_table_not_including_me = {5: 30, 1:30, 2: 0, 3: 30, 4: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        bet_tracker = {5: False, 2: True, 3: False, 6: False, 1:False}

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

# dr17 scenario5 13:52
    def test_bot_run_scenario6(self):
        """
        Just checking that I am betting.

        Second last to act, checked to me.
        I have closed nut straight with nut flush draw one flop.
        Other flop straight completed but I dont have it, I have two pair with backdoor nut flush draw.

        More of a semi-bluff ish, flop where I have nut closed straight one of the straight making cards is on the other flop.
        So only two out there.

        Nice, it is betting.

        But not so nice, it is raising a BET? Changed it so it is not.
        """
        my_position = 5
        num_list = [14, 13, 8, 7, 6, 2]
        suit_list = ['H', 'S', 'C', 'D', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 =[[10, 'C'], [8, 'S'], [7, 'D']], [[8, 'H'], [5, 'H'], [4, 'D']]
        biggest_bet = 0
        pot_size = 8.4
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 30
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {1:0, 2: 10, 3: 0, 4: 10, 6:10}
        am_i_in_position_to_bettor = False
        extra_information = {'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        bet_tracker = {5: False, 2: False, 3: False, 6: False, 1:False}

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