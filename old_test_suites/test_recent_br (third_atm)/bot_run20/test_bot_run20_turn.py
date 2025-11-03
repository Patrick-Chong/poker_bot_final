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

    # bot_run20_recent 7:43
    def test_detection_rec_scenario1(self):
        """
        Continuation from flop scenario1, where I had 'top' set one flop and other flop
        I had inside straight draw to to the nut straight and nut flush draw.

        On the turn, nothing changes on the flop where I had inside straight draw and nut flush draw.
        Other turn, a straight completed, though it is not obvious.
        (A Q 2 on flop, and J on turn).

        Heads up, SPR >= 3, I like a BET. And then fold to a shove/raise.
        My equity isn't that great anyway, and I prefer representing rather than being passive,
        Opponent DOES NOT have straight on the first flop, or very unlikely given how it played and
        I am blocking two of the straight cards and the third one is on other flop.

        CODING:
        - I was aggressor on flop.
        - Head up on turn and SPR >= 2?, for BOTH myself and opp.
        - I have nut flush draw + inside straight draw (and am blocking two of the straight cards).
        - Other turn, some straight completed, but I have top set.

        BET, to see where you are more than anything else.
        Unless opp hit the straight on the other turn, they are folding. Simple.

        TODO: what would you do on the river if it was heads up with the actual river int he scenario? - I haven't added anything.
        """

        my_position = 1
        num_list = [14, 12, 12, 10, 9, 6]
        suit_list = ['C', 'S', 'C', 'S', 'S', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [10, 'H'], [9, 'C'], [7, 'H']], [[14, 'D'], [12, 'H'], [11, 'D'], [2, 'S']]
        biggest_bet = 0
        pot_size = 4
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 9
        my_SPR_before_any_betting = 9
        SPR_of_table_not_including_me = {2: 0, 3: 0, 4:0, 5: 21, 6: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [10, 'H'], [9, 'C']], [[14, 'D'], [12, 'H'], [2, 'S']],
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
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run20_recent 15:51
    def test_detection_rec_scenario2(self):
        """
        Checked on flop.

        On turn I turned nut AKQJ10 straight with nut flush redraw, and other board I have trips tcp with 4 or more overs.
        And it is checking...

        I am OOP full-ring but should 100% be betting, and even getting it in.

        Okay it's betting now, but this is an older scenario so since before probably a change was introduced :)

        Right I am calling a bet and threr-bet, but should i be getting it in? I think do.
        """

        my_position = 3
        num_list = [14, 12, 12, 10, 7, 6]
        suit_list = ['S', 'C', 'D', 'S', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[10, 'D'], [10, 'C'], [4, 'C'], [3, 'D']], [[13, 'H'], [12, 'S'], [11, 'D'], [4, 'S']]
        pot_size = 1.5
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 30.67
        my_SPR_before_any_betting = 30.67
        SPR_of_table_not_including_me = {4: 17.93, 5: 5.6, 6: 9.6, 1: 20.33, 2: 29.6}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: True, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'D'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [4, 'S']],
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
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run20_recent 23:15
    def test_detection_rec_scenario3(self):
        """
        Love the bet here.
        """

        my_position = 3
        num_list = [14, 12, 9, 9, 5, 4]
        suit_list = ['C', 'S', 'S', 'H', 'H', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [9, 'D'], [8, 'H'], [2, 'S']], [[13, 'S'], [6, 'S'], [4, 'C'], [3, 'D']]
        biggest_bet = 0.24
        pot_size = 24.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 146.25
        my_SPR_before_any_betting = 1.46
        stack_tracker_start_of_street = {3: 35.1, 4: 9.3, 5: 0, 6: 0, 1: 0, 2: 46.6}
        stack_tracker_my_turn_on_turn = {3: 35.1, 4: 9.3, 5: 0, 6: 0, 1: 0, 2: 46.6}
        SPR_of_table_not_including_me = {4: 0.39, 5: 0.0, 6: 0.0, 1: 0.0, 2: 1.94}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: True, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[13, 'C'], [9, 'D'], [2, 'S']], [[13, 'S'], [6, 'S'], [3, 'D']],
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
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run20_recent 34:41
    def test_detection_rec_scenario4(self):
        """
        Checking that I am betting this as a semi-bluff.

        I have trips tcp non-shared.

        I am in position and it was checked on the flop.
        And checked to me on the turn -> BET regardless of other board.

        Nice, yes it is betting.
        """

        my_position = 5
        num_list = [13, 12, 6, 6, 5, 2]
        suit_list = ['H', 'H', 'C', 'D', 'S', 'D']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [13, 'D'], [11, 'D'], [3, 'D']], [[13, 'C'], [5, 'H'], [3, 'C'], [3, 'S']]
        biggest_bet = 0.7000000000000002
        pot_size = 4.2
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR = 90.43
        my_SPR_before_any_betting = 15.07
        SPR_of_table_not_including_me = {6: 7.21, 1: 5.93, 2: 1.79, 3: 13.81, 4: 12.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[13, 'S'], [11, 'D'], [3, 'D']], [[13, 'C'], [5, 'H'], [3, 'C']],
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
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition