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

    # dr16 scenario1 00:00
    def test_bot_run_scenario1(self):
        """
        I am IP full ring, open-ended straight draw with top pair rainbow flop.
        Other flop I have nut flush draw with middle pair; I think backdoor wrap.

        Checked to me and I am IP, my SPR is 8. Should defo BET.

        Code it out as per above. I for sure have enough equity to go all-in if someone reraises.

        What makes my hand strong(er) is that the board where I have nut flush draw is one-toned flush! CODE THIS.

        TODO: add backdoor non-nut wraps, like in this case a 9 gives me a backdoor wrap.
        TODO: also a J gives me a nut backdoor wrap - but it is not detected.
        """
        my_position = 3
        num_list = [14, 13, 10, 8, 7, 6]
        suit_list = ['H', 'H', 'D', 'D', 'C', 'D']
        big_blind = 0.4

        flop1, flop2 = [[8, 'S'], [5, 'H'], [2, 'C']], [[12, 'D'], [7, 'H'], [2, 'H']]
        biggest_bet = 0
        pot_size =7.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 8
        my_SPR_before_any_betting = 8
        SPR_of_table_not_including_me = {4: 20, 5: 0, 6: 0, 1:4, 2:6, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3}
        bet_tracker = {5: False, 2: False, 3: False, 1:False, 6: False}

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

# dr16 scenario2 03:00
    def test_bot_run_scenario2(self):
        """
        I have top two pair (three paired in fact but code top two), rainbow flop, nothing completed.
        Other flop I have inside straight draw to nuts, ace high pair (thought this is important but it's not unless I have two pair?)
        and second nut flush draw.

        Last to act, checked to me, full-ring.
        If SPR of myself or opp is <= 5 and someone re-raises I would get it in; code this too.

        N.B. came across this quite a few times, when 'low' straight completed; this looks scary to a lot of players.
        So under the straight_completed function in analyse flop, add another function to deal with this.
        """
        my_position = 6
        num_list = [14, 12, 11, 8, 6, 4]
        suit_list = ['D', 'C', 'D', 'D', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[11, 'C'], [8, 'S'], [6, 'D']], [[14, 'C'], [5, 'C'], [2, 'D']]
        biggest_bet = 0.0
        pot_size = 10.8
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 570.37
        my_SPR_before_any_betting = 570.37
        SPR_of_table_not_including_me = {6: 0, 1: 1151.85, 2: 1467.59, 3: 723.15, 4: 226.85, 5: 384.26}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        bet_tracker = {5: False, 2: False, 3: False, 1:False, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# dr16 scenario3 04:39
    def test_bot_run_scenario3(self):
        """
        I have middle set on one flop nothing completed, rainbow.

        Other flop board paired low card paired, I have trips with 2 overcards.

        Someone bet and I am IP to them, they SPR of 4.
        I should defo call at least once.

        Even if I am OOP, I should call at least once, as I have a set, and if that board pairs, I am happy to get it in.

        TODO: consider folding too? Not so sure, it is dangerous when SPR is 4 on the flop, because if you call
        it will be 1 on the turn, and that 1 is quite a lot, and I will be going in with almost anything!

        TODO: come back, I don't hate.
        TODO: SO THE GENERAL THING HERE IS THAT IF SPR IS ROUGHLY 4-6 ON THE FLOP, YOU NEED TO BE QUITE SURE YOU WANT TO GET IT IN.
        BECAUSE 99% OF THE TIME STACKS ARE GOING IN.

        AFTER SOME THOUGHT I AM GOING TO NOT CODE THIS. I WAS ACTUALLY IN TERRIBLE SHAPE GETTING ROLLED;
        it worked out in this case but in general I am behind.
        """
        my_position = 6
        num_list = [14, 12, 11, 8, 6, 4]
        suit_list = ['D', 'C', 'D', 'D', 'S', 'C']
        big_blind = 0.4

        flop1, flop2 = [[11, 'C'], [8, 'S'], [6, 'D']], [[14, 'C'], [5, 'C'], [2, 'D']]
        biggest_bet = 0.0
        pot_size = 10.8
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 570.37
        my_SPR_before_any_betting = 570.37
        SPR_of_table_not_including_me = {6: 0, 1: 1151.85, 2: 1467.59, 3: 723.15, 4: 226.85, 5: 384.26}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        bet_tracker = {5: False, 2: False, 3: False, 1:False, 6: False}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, bet_tracker)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition