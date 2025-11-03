from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, bet_tracker={}):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run1_turn_scenario1 continuation from flop scenario1
    def test_detection_rec_scenario1(self):
        """
        Continuation from the flop scenario1.

        I was aggressor on the flop IP, with top two pair with AKQJ10 wrap on rainbow board.
        Other flop closed straight completed with flush draw.

        I actually folded in the real game on flop, but let's say I continued and was aggressor.

        Exploring:
        nothing changed on top two pair board (in game I actually have nut flush too now), and explore
            1) flush completed on straight board,
            2) nothing changed on either boards
        In both cases, if SPR >= 2.5 I should continue with a call if I am last to act and bet into me.
        And I should BET if checked to me.

        In this unit test cover flush completed on straight board (which is what happened in the real game).

        In all above cases say I am last to act.

        Interesting... it does BET.
        """

        my_position = 5
        num_list = [14, 13, 12, 11, 10, 4]
        suit_list = ['H', 'C', 'C', 'H', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[8, 'S'], [7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [6, 'H'], [5, 'S']]
        pot_size = 3.5
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: True, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {6: 7.0, 1: 18.94, 2: 0.0, 3: 18.66, 4: 10.49}
        stack_tracker_start_of_street = {5: 51.3, 6: 24.5, 1: 66.29, 2: 0, 3: 65.3, 4: 36.72}
        stack_tracker_my_turn_on_turn = {5: 51.3, 6: 24.5, 1: 66.29, 2: 0, 3: 65.3, 4: 33.22}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_turn = FOLD

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


    def test_detection_rec_scenario2(self):
        """
        Exact same as scenario1 above, but let's say I bet and someone gets it in with <= 3 SPR.

        Check that I do get it in with my hand.

        It's folding, so I'll add something in the code to get it in <= 3 SPR with this hand.

        ACTUALLY, THERE IS AN ARGUMENT FOR FOLDING.
        I am dead on one flop, you are continuing only because he has short stack.
        But I think better to fold in MOST cases here. Even though this is very special and I am
        99% good on the other turn.

        Yeah so let it fold if someone can raise it all in.
        """

        my_position = 5
        num_list = [14, 13, 12, 11, 10, 4]
        suit_list = ['H', 'C', 'C', 'H', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[8, 'S'], [7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [6, 'H'], [5, 'S']]
        pot_size = 3.5
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 0.0, 3: 0, 4: 2.86}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_turn = FOLD

        bet_tracker = {5: False, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run1_turn_scenario1 continuation from flop scenario1
    def test_detection_rec_scenario3(self):
        """
        Continuation from the turn scenario1.

        Covering where straight is still the nuts on turn1, and the flush did not complete.

        I am IP and checked to me last to act.

        Nice it is BETTING, which is what I'd expect.
        """

        my_position = 5
        num_list = [14, 13, 12, 11, 10, 4]
        suit_list = ['H', 'C', 'C', 'H', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[8, 'C'], [7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [6, 'H'], [5, 'S']]
        pot_size = 3.5
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {6: 7.0, 1: 18.94, 2: 0.0, 3: 18.66, 4: 10.49}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_turn = FOLD

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    def test_detection_rec_scenario4(self):
        """
        Same as turn scenario3 directly above this.

        Difference is someone is betting into me.

        It's folding... but I want a call for sure.

        So I was aggressor on flop, and on other turn I have top two pair with nut wrap on rainbow turn,
        or I have nut flush draw on that turn.
        Someone bets into me, and I am IP.

        Reason I am calling is that other flop might change with flush draw or board pair, and
        the guy is saying he has straight. I am very likely good on the other turn, and there aren't
        many bad river cards for my board as there are for his.

        And I am IP, so very easy to BET when he checks to me on river. OR can confidently call it off on river
        if he bets again.
        """

        my_position = 5
        num_list = [14, 13, 12, 11, 10, 4]
        suit_list = ['H', 'C', 'C', 'H', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[8, 'C'], [7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [6, 'H'], [5, 'S']]
        pot_size = 3.5
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 14.66
        SPR_of_table_not_including_me = {6: 7.0, 1: 18.94, 2: 0.0, 3: 18.66, 4: 10.49}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}


        bet_tracker = {6: False, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'S'], [4, 'S'], [3, 'H']], [[13, 'H'], [11, 'C'], [5, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)

        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition