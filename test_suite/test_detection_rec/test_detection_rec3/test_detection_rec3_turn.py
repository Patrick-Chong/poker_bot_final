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
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, bet_tracker={}):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # dr3_turn scenario1 00:26
    def test_detection_rec_scenario1(self):
        """
        On flop one flop paired, other flop nothing completed; on turn the third 8 came out on the paired board.

        And my straight 9 10 (J Q) K hit on the turn,
        I have the ace, and the nut flush redraw;

        It checks to me on the turn. I should BET, and ONLY FOLD to any reasonable three-bet.
        I can code that up now with the information I have.

        No matter what hits on other turn that was paired on the flop, I am betting. And only folding
        to any reasonable huge three-bet.

        Hmm but is this good play? - not sure, you are SEMI-bluffing still.

        ACTUALLY - DO THIS IF my_spr or opp's is <= 5.5; which is what it is in this case :)
        """
        my_position = 4
        num_list = [14, 12, 11, 4, 4, 3]
        suit_list = ['H', 'C', 'S', 'H', 'C', 'S']
        big_blind = 0.4

        turn1, turn2 = [[8, 'C'], [8, 'S'], [8, 'D'], [4, 'S']], [[13, 'S'], [10, 'H'], [9, 'D'], [2, 'H']]
        biggest_bet = 0.0
        pot_size = 10.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 5.4
        my_SPR_before_any_betting = 5.4
        stack_tracker_start_of_street = {4: 54.0, 5: 24.1, 6: 28.8, 1: 0, 2: 76.9, 3: 41.1}
        stack_tracker_my_turn_on_turn = {4: 54.0, 5: 24.1, 6: 28.8, 1: 0, 2: 76.9, 3: 41.1}
        SPR_of_table_not_including_me = {4: 0, 5: 2.41, 6: 2.88, 1: 0.0, 2: 7.69, 3: 4.11}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'C'], [8, 'S'], [4, 'S']], [[10, 'H'], [9, 'D'], [2, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, extra_information.get('pos_of_bettor_on_flop'))
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

# dr3_turn scenario2 3:28
    def test_detection_rec_scenario2(self):
        """
        This is a continuation from the flop, dr3_scenario1;
        I want to make sure that on the turn, with SPR <= 1.5, in this case it is about 1.05.

        That I get it in in almost all cases even if cards fall that I don't like,
        Where I am the raisor on the flop!

        I changed getting it in with SPR of 1 to 1.5 in top set nothing completed
        """
        my_position = 6
        num_list = [13, 11, 10, 10, 9, 6]
        suit_list = ['H', 'C', 'H', 'C', 'D', 'D']
        big_blind = 0.4

        turn1, turn2 = [[14, 'H'], [11, 'D'], [7, 'D'], [3, 'H']], [[14, 'D'], [10, 'S'], [8, 'D'], [4, 'S']]
        biggest_bet = 18
        pot_size = 18
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.4
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 2: 1.01, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        bet_tracker = {1:False, 2:True, 3:False, 4:False, 5:False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [7, 'D'], [3, 'H']], [[14, 'D'], [10, 'S'], [8, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr3_turn scenario3 3:28
    def test_detection_rec_scenario3(self):
        """
        Follow on from scenario2 above.

        If SPR was 4 say, I believe it is currently folding when I would be getting it in in real life!

        So let's say SPR of opp and myself was 4 heads up.
        If they BET I am currently folding.

        What I have on the turn:
        - top set nothing completed with nut straight draw and some flush draw
        - Other turn I have nut flush draw and some flush draw and inside straight draw; more than half the deck!

        Code up:
        - if I have top set one board nothing completed, and ANY two way draws on other, GET IT IN.
        Two way draws as in straight + flush draw or double flush draw or wrap on rainbow turn or anything rated on other turn (though I think I have coded this)
        """
        my_position = 6
        num_list = [13, 11, 10, 10, 9, 6]
        suit_list = ['H', 'C', 'H', 'C', 'D', 'D']
        big_blind = 0.4

        turn1, turn2 = [[14, 'H'], [11, 'D'], [7, 'D'], [3, 'H']], [[14, 'D'], [10, 'S'], [8, 'D'], [4, 'S']]
        biggest_bet = 18
        pot_size = 18
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 4.4
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 2: 4.01, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        bet_tracker = {1: False, 2: True, 3: False, 4: False, 5: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [7, 'D'], [3, 'H']], [[14, 'D'], [10, 'S'], [8, 'D']],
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
                                                                       my_SPR,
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

# dr3_turn scenario4
    def test_detection_rec_scenario4(self):
        """
        Follow on from dr3 scenario3 on flop.

        On flop, I had top two pair with ace one flop, other flop top two pair on draw heavy flop.
        Other flop I have backdoor nut flush draw or backdoor wrap.

        SPR >= 13 for myself and opp and it has been bet but not 3-bet.
        Should call once.

        Yes it is indeed betting, and calling a BET, which is what is expected.
        """
        my_position = 1
        num_list = [14, 13, 13, 10, 9, 8]
        suit_list = ['S', 'C', 'D', 'S', 'D', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'C'], [14, 'H'], [8, 'S'], [3, 'D']], [[12, 'C'], [10, 'H'], [9, 'H'], [3, 'S']]
        biggest_bet = 0
        pot_size = 7.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 12
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 10, 4: 0, 5: 10}
        am_i_in_position_to_bettor = False
        bet_tracker = {6: False, 2: True, 3: False, 4: False, 5: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [8, 'S'], [3, 'D']], [[10, 'H'], [9, 'H'], [3, 'S']],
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
                                                                       my_SPR,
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

# dr3_turn scenario5 8:57
    def test_detection_rec_scenario5(self):
        """
        I am last to act on turn, one board I have nut wrap nut flush draw.
        Other board a straight completed on the turn which wasn't there on the flop.

        Checked to me in position, and I am LAST to act.
        SPR of everyone is quite high, say >= 5. But let's make it 4.

        BET as semi-bluff.

        ONE ISSUE I AM RESOLVING HERE - there is actually one person ahead of my but they are all-in.
        But SPR_of_other_players_in_pot counts their stack; so when calculating SPR_other_players_in_pot, remove 0 stacks.
        """
        my_position = 5
        num_list = [13, 11, 11, 10, 5, 3]
        suit_list = ['H', 'S', 'H', 'S', 'C', 'S']
        big_blind = 0.4

        turn1, turn2 = [[14, 'H'], [12, 'D'], [6, 'D'], [4, 'H']], [[12, 'H'], [8, 'D'], [7, 'C'], [4, 'D']]
        biggest_bet = 0
        pot_size = 7.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 15
        my_SPR_before_any_betting = 15
        SPR_of_table_not_including_me = {1: 10, 2: 10, 3: 10, 4: 5.5, 6: 0}
        am_i_in_position_to_bettor = False
        bet_tracker = {6: False, 2: True, 3: False, 4: False, 5: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [12, 'D'], [4, 'H']], [[12, 'H'], [8, 'D'], [7, 'C']],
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
                                                                       my_SPR,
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


# dr3_turn scenario6 13:42
    def test_detection_rec_scenario6(self):
        """
        I called a bet on flop, and had top set that became a boat on turn, checking that I get it in,
        regardless of what I have on other turn or if it is completed.

        Nice, yes it is bet and getting it in.
        """
        my_position = 3
        num_list = [13, 12, 9, 9, 8, 7]
        suit_list = ['H', 'H', 'H', 'C', 'H', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'S'], [10, 'S'], [3, 'C'], [3, 'H']], [[9, 'S'], [7, 'S'], [7, 'D'], [4, 'D']]
        biggest_bet = 24.0
        pot_size = 0.24
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {4: True, 5: True, 6: True, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 2
        my_SPR = 3
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {3: 0, 4: 0.0, 5: 0.0, 6: 0.0, 1: 4, 2: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
        bet_tracker = {6: False, 2: False, 4: False, 1: True, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[14, 'S'], [10, 'S'], [3, 'C']], [[9, 'S'], [7, 'S'], [4, 'D']],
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
                                                                       my_SPR,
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

# dr3_turn scenario7 16:56
    def test_detection_rec_scenario7(self):
        """
        This scenario and the next one are similar, where board paired and one of the paired cards is on the other board.

        In this case, it is been checked on the flop, and checked to me on the turn and I am last to act.

        I hit AKQJ10 nut straight with top set; in code should do this if I have nut flush draw + nut closed straight or top set + nut closed straight.
        Keep it tight since I am doing this even in full ring play as I am doing it here.

        SPR MUST be >= 3 for everyone in the pot to do this.
        """
        my_position = 6
        num_list = [14, 13, 13, 12, 7, 3]
        suit_list = ['S', 'S', 'C', 'D', 'C', 'H']
        big_blind = 0.4

        turn1, turn2 = [[10, 'H'], [10, 'S'], [9, 'H'], [8, 'D']], [[13, 'H'], [11, 'D'], [10, 'C'], [5, 'H']]
        biggest_bet = 0.0
        pot_size = 7.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 20.87142857142857
        my_SPR_before_any_betting = 20.87142857142857
        stack_tracker_start_of_street = {6: 146.1, 1: 21.9, 2: 64.3, 3: 113.0, 4: 76.1, 5: 0}
        stack_tracker_my_turn_on_turn = {6: 146.1, 1: 21.9, 2: 64.3, 3: 113.0, 4: 76.1, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 3.1285714285714286, 2: 9.185714285714285, 3: 16.142857142857142,
                                         4: 10.87142857142857, 5: 0.0}
        am_i_in_position_to_bettor = False
        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[10, 'H'], [10, 'S'], [9, 'H']], [[11, 'D'], [10, 'C'], [5, 'H']],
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
                                                                       my_SPR,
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


# dr3_turn scenario8 17:23
    def test_detection_rec_scenario8(self):
        """
        This scenario follows on from directly above scenario7

        Where I BET and all but one person folded, and that person raised all in; their SPR is 3 before any betting.

        I want to check that I am getting it in.

        And more generally, if someone goes all in on the turn and their SPR is 3 before any betting do I consider this a 3-bet?
        ESPECIALLY IF NO ONE ELSE IS IN THE POT? I.E. EVERYONE HAS FOLDED.
        I'M REALLY NOT SURE ON THIS ONE.

        For semi-bluffs I would want to fold for sure in these situations, but in this particular situation I would want to call if off.
        I think??? But when I look at the hands on the river, I am getting free rolled! Kinda.

        NOTE I HAVE NOT DONE ANYTHING FOR THIS SCENARIO - LEAVING IT HERE JUST FOR FOD FOR THOUGHT.

        I actually DO NOT HATE A FOLD IN THIS SITUATION.

        One thing important for semi-bluff, we must have other paired card on other turn. So that there is only one left out there.
        """
        my_position = 6
        num_list = [14, 13, 13, 12, 7, 3]
        suit_list = ['S', 'S', 'C', 'D', 'C', 'H']
        big_blind = 0.4

        turn1, turn2 = [[10, 'H'], [10, 'S'], [9, 'H'], [8, 'D']], [[13, 'H'], [11, 'D'], [10, 'C'], [5, 'H']]
        biggest_bet = 0.0
        pot_size = 7.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 20.87142857142857
        my_SPR_before_any_betting = 20.87142857142857
        stack_tracker_start_of_street = {6: 146.1, 1: 21.9, 2: 64.3, 3: 113.0, 4: 76.1, 5: 0}
        stack_tracker_my_turn_on_turn = {6: 146.1, 1: 21.9, 2: 64.3, 3: 113.0, 4: 76.1, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 3.1285714285714286, 2: 9.185714285714285, 3: 16.142857142857142,
                                         4: 10.87142857142857, 5: 0.0}
        am_i_in_position_to_bettor = False
        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[10, 'H'], [10, 'S'], [9, 'H']], [[11, 'D'], [10, 'C'], [5, 'H']],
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
                                                                       my_SPR,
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

# dr3_turn scenario9 18:26
    def test_detection_rec_scenario9(self):
        """
        This is a SEMI-BLUFF scenario, where board paired low card one turn, and one of the paired card is also on other turn.

        Other board is paired, low card paired too where I have trips but not the house.

        On the first turn where I have nothing, i actually have two flush draws (but the board is paired of course!)

        I want to SEMI-bluff this, as I am doing in the scenario; it is full-ring and I am IP, and checked on flop and on turn to me.

        In code I'll add either I have nut flush draw + top pair on the board I have 'nothing' on, OR two flush draws.
        Other one, I have trips but no house, or even if any house, even better.

        SPR crucially should be >= 3 for everyone.

        One thing important for semi-bluff, we must have other paired card on other board from the flop!. So that there is only one left out there;
        and that it is less likely that they have it, or they would have bet!
        """
        my_position = 5
        num_list = [14, 12, 7, 6, 3, 2]
        suit_list = ['D', 'S', 'C', 'D', 'S', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'S'], [8, 'D'], [4, 'S'], [4, 'D']], [[10, 'H'], [4, 'C'], [2, 'S'], [2, 'H']]
        pot_size = 8
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 13
        my_SPR_before_any_betting = 13
        SPR_of_table_not_including_me = {6: 4.2, 1: 10, 2: 9.185714285714285, 3: 16.142857142857142,
                                         4: 10.87142857142857}
        am_i_in_position_to_bettor = False
        bet_tracker = {6: False, 2: False, 4: False, 1: False, 3: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[14, 'S'], [4, 'S'], [4, 'D']], [[10, 'H'], [2, 'S'], [2, 'H']],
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
                                                                       my_SPR,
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

# dr3_turn scenario10 21:44
    def test_detection_rec_scenario10(self):
        """
        I am in position to bettor, my SPR and bettors are huge, like 35+, in code can make it 13+

        I hit nut straight closed on one flop with baby flush redraw.

        Other flop board low paired and other paired card on other turn, and flush completed and I have baby flush.

        It is a perfect bluff catching OPPortunity.
        I'm calling down if on the river opp bets again and I still have nut straight.
        """
        my_position = 5
        num_list = [13, 11, 8, 7, 5, 3]
        suit_list = ['D', 'S', 'C', 'C', 'H', 'H']
        big_blind = 0.4

        turn1, turn2 = [[9, 'C'], [6, 'D'], [6, 'C'], [2, 'C']], [[8, 'H'], [6, 'S'], [4, 'H'], [2, 'D']]
        biggest_bet = 2.0
        pot_size = 2.0
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 67.0
        my_SPR_before_any_betting = 67.0
        SPR_of_table_not_including_me = {5: 0, 6: 0.0, 1: 43.25, 2: 63.15, 3: 40.75, 4: 36.5}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[9, 'C'], [6, 'D'], [2, 'C']], [[8, 'H'], [4, 'H'], [2, 'D']],
                               my_position, extra_information)
        bet_tracker = {6: False, 2: False, 4: True, 1: False, 3: False}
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
                                                                       my_SPR,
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

# dr3_turn scenario11 20:41
    def test_detection_rec_scenario11(self):
        """
        Simply checking if second house with overhouse available is rated, because opp min bet on
        flop and min bet on the turn and if my hand is not rated anything it will fold, which is defo should not!

        Nice, yes it is rated.

        Below will say FOLD because it thinks guy_to_right_bet_size = True; but in real play
        guy_to_right_bet_size = False, because the bet amount is like 10% of pot, and I have something rated.
        """
        my_position = 6
        num_list = [11, 10, 8, 7, 6, 5]
        suit_list = ['S', 'C', 'H', 'S', 'S', 'S']
        big_blind = 0.4

        turn1, turn2 = [[12, 'H'], [10, 'S'], [7, 'D'], [2, 'D']], [[12, 'C'], [11, 'H'], [6, 'H'], [6, 'D']]
        biggest_bet = 1.0
        pot_size = 6.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 2
        my_SPR = 134.4
        my_SPR_before_any_betting = 22.400000000000002
        bet_tracker = {6: False, 2: False, 4: True, 1: False, 3: False}
        stack_tracker_start_of_street = {6: 134.4, 1: 0, 2: 0, 3: 0, 4: 76.2, 5: 0}
        stack_tracker_my_turn_on_turn = {6: 134.4, 1: 0, 2: 0, 3: 0, 4: 75.2, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 76.2, 5: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [7, 'D'], [2, 'D']], [[12, 'C'], [6, 'H'], [6, 'D']],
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
                                                                       my_SPR,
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