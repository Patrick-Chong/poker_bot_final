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

    # bot_run23_recent 7:10
    def test_detection_rec_scenario1(self):
        """
        Interesting situation.

        SPR's are quite high, say around 9.

        One turn straight is completed on rainbow board (open) and i have nut straight draw.
        i.e. Q J in my hand and 6 9 10 on the turn.

        Other turn I had top three pairs on the flop, but on turn I have three lower pairs with a baby flush draw,
        nothing is completed on this turn.

        We are three ways, and I am OOP.
        Someone bets.

        I think there is a good argument for calling in any position if it is short-handed.
        If you hit your nut straight, you are likely getting called if you bet on the river.

        And your other hand has potential, it is by no means strong.

        But if someone is betting you can be quite sure that they have the nut straight on the first turn.

        Code out if you have a nut wrap on the open straight completed board, then you 100% will want to call.
        Even if SPRs are shallower, say >= 3, and even if full-ring, so long as it has not been three-bet.

        Adding this in scenario2 below


        N.B. in the actual scenario the bot is misdetecting a 3-bet because it reads someone's stack as 0,
        but they have just called the bet in fact.
        """

        my_position = 1
        num_list = [12, 11, 7, 6, 4, 3]
        suit_list = ['S', 'S', 'H', 'H', 'D', 'C']
        big_blind = 0.1

        turn1, turn2 = [[13, 'S'], [11, 'H'], [7, 'C'], [4, 'H']], [[14, 'H'], [10, 'D'], [9, 'S'], [6, 'C']]
        biggest_bet = 9.7  # this is detected as wrong in the scenario because it detects pos 5 going all in but in fact they did not they just called the bet
        pot_size = 2.72
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 1.97
        my_SPR_before_any_betting = 7.02
        stack_tracker_start_of_street = {1: 19.1, 2: 17.4, 3: 0, 4: 0, 5: 9.7, 6: 0}
        stack_tracker_my_turn_on_turn = {1: 19.1, 2: 14.6, 3: 0, 4: 0, 5: 0, 6: 0}
        SPR_of_table_not_including_me = {2: 6.4, 3: 0.0, 4: 0.0, 5: 3.57, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        # action_on_turn = FOLD

        bet_tracker = {5: True, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [7, 'C'], [4, 'H']], [[14, 'H'], [9, 'S'], [6, 'C']],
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

    # bot_run23_recent 7:10
    def test_detection_rec_scenario2(self):
        """
        See above scenario; it is a version of it; where I have a wrap instead of a straight draw.

        So the difference here is that even with more players in pot, I will call.

        DONE.
        """

        my_position = 1
        num_list = [13, 12, 11, 6, 4, 3]
        suit_list = ['S', 'S', 'H', 'H', 'D', 'C']
        big_blind = 0.1

        turn1, turn2 = [[13, 'S'], [11, 'H'], [7, 'C'], [4, 'H']], [[14, 'H'], [10, 'D'], [9, 'S'], [6, 'C']]
        biggest_bet = 9.7  # this is detected as wrong in the scenario because it detects pos 5 going all in but in fact they did not they just called the bet
        pot_size = 2.72
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 1.97
        my_SPR_before_any_betting = 7.02
        stack_tracker_start_of_street = {1: 19.1, 2: 17.4, 3: 0, 4: 0, 5: 9.7, 6: 0}
        stack_tracker_my_turn_on_turn = {1: 19.1, 2: 14.6, 3: 0, 4: 0, 5: 0, 6: 0}
        SPR_of_table_not_including_me = {2: 6.4, 3: 0.0, 4: 0.0, 5: 3.57, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        # action_on_turn = FOLD

        bet_tracker = {5: True, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [7, 'C'], [4, 'H']], [[14, 'H'], [9, 'S'], [6, 'C']],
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

    # bot_run23_recent 10:42
    def test_detection_rec_scenario3(self):
        """
        I like the BET, but it's having the same issue where pot_size is being X 100, since it is < 1.

        But in 0.1 bb games, the pot size is often < 1. I've changed the code for it so it should be good now.

        But I do want to BET this scenario actually if I am last to act.

        It was checked on the flop, I have two pair above 10 one turn, and second nut flush draw.

        Other turn is rainbow, I have two inside straight draws.

        Should BET.

        TODO: need to add two inside striaght draws;
        I have commented out something on turn analysis - continue it there.
        """

        my_position = 4
        num_list = [14, 13, 12, 10, 8, 5]
        suit_list = ['S', 'H', 'C', 'H', 'S', 'C']
        big_blind = 0.1

        turn1, turn2 = [[11, 'H'], [8, 'D'], [4, 'C'], [2, 'S']], [[13, 'D'], [12, 'H'], [6, 'D'], [3, 'H']]
        biggest_bet = 0.0
        pot_size = 50.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 0.4
        my_SPR_before_any_betting = 0.4
        stack_tracker_start_of_street = {4: 19.9, 5: 23.3, 6: 4.3, 1: 32.2, 2: 6.4, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 19.9, 5: 23.3, 6: 4.3, 1: 32.2, 2: 6.4, 3: 0}
        SPR_of_table_not_including_me = {5: 0.47, 6: 0.09, 1: 0.64, 2: 0.13, 3: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [8, 'D'], [4, 'C']], [[13, 'D'], [12, 'H'], [6, 'D']],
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


# bot_run23_recent 15:22
    def test_detection_rec_scenario4(self):
        """
        It was checked on flop, I hit some trips on the turn (non-tcp), other flop nut straight draw rainbow flop (or non-rainbow)
        OR I have top two pair above ten or set -> BET.

        If I am IP and checked to me.

        If I am OOP, then only bet if I have nut straight draw on rainbow flop.
        """

        my_position = 6
        num_list = [12, 11, 6, 3, 2, 2]
        suit_list = ['D', 'H', 'D', 'S', 'C', 'D']
        big_blind = 0.1

        turn1, turn2 = [[9, 'D'], [6, 'C'], [6, 'H'], [4, 'H']], [[13, 'H'], [10, 'C'], [7, 'D'], [5, 'S']]
        biggest_bet = 0.0
        pot_size = 1.5
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 13.13
        my_SPR_before_any_betting = 13.13
        SPR_of_table_not_including_me = {1: 14.67, 2: 3.27, 3: 15.4, 4: 39.33, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [6, 'C'], [4, 'H']], [[13, 'H'], [7, 'D'], [5, 'S']],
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

# bot_run23_recent 17:36
    def test_detection_rec_scenario5(self):
        """
        I has nut straight closed with nut flush draw on one flop, other flop house tcp was on flop but I don't have it.
        On turn, nothing changes on the house board.

        I still have nut straight closed with with nut flush draw.

        I am OOP in full-ring 6 players.

        TODO: N.B. I wrote a note that if 6 players in the pot and I am third last to act then I should consider myself
        'in position' too, especially if I am BETTING.
        """

        my_position = 6
        num_list = [12, 11, 6, 3, 2, 2]
        suit_list = ['D', 'H', 'D', 'S', 'C', 'D']
        big_blind = 0.1

        turn1, turn2 = [[9, 'D'], [6, 'C'], [6, 'H'], [4, 'H']], [[13, 'H'], [10, 'C'], [7, 'D'], [5, 'S']]
        biggest_bet = 0.0
        pot_size = 1.5
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 13.13
        my_SPR_before_any_betting = 13.13
        SPR_of_table_not_including_me = {1: 14.67, 2: 3.27, 3: 15.4, 4: 39.33, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [6, 'C'], [4, 'H']], [[13, 'H'], [7, 'D'], [5, 'S']],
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


# bot_run23_recent 25:22
    def test_detection_rec_scenario6(self):
        """
        Continuation from scenario3 on flop.

        I was aggressor on turn I am in position heads up.

        on the turn, I still have top two pair above ten like I did on the flop with second nut flush draw.
        Other turn I have second nut flush draw too, with some non-obv straight completing.
        I have inside straight draw to the nut straight still on the turn.

        SPR are just above 3 for both myself and opp.

        I should definitely BET, after he checks to me. If raises all in, I am calling, I am likely good on top two pair.
        But even if not I have draw on both flops to the flush draw and to the inside straight draw.


        """

        my_position = 5
        num_list = [13, 12, 12, 10, 9, 8]
        suit_list = ['D', 'C', 'D', 'H', 'S', 'H']
        big_blind = 0.1

        turn1, turn2 = [[13, 'H'], [10, 'D'], [8, 'S'], [3, 'D']], [[9, 'D'], [6, 'H'], [5, 'C'], [4, 'D']]
        biggest_bet = 0.0
        pot_size = 5.4
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: True, 1: True, 2: True, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3.24
        my_SPR_before_any_betting = 3.24
        stack_tracker_start_of_street = {5: 17.5, 6: 0, 1: 0, 2: 0, 3: 0, 4: 17.9}
        stack_tracker_my_turn_on_turn = {5: 17.5, 6: 0, 1: 0, 2: 0, 3: 0, 4: 17.9}
        SPR_of_table_not_including_me = {6: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 3.31}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [10, 'D'], [8, 'S']], [[9, 'D'], [6, 'H'], [4, 'D']],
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

# bot_run23_recent 29:29
    def test_detection_rec_scenario7(self):
        """
        It was checked on flop, or I BET on flop.

        Turned trips tcp with 4 overs (I'd do this with 3 overs too).
        Other turn nothing completed, I have weak lower straight draw.

        The SPR of bettor is just under 1, but my_spr_before_betting is like 10.
        i.e. he is a short stack.
        It is just us two, and I fold to his bet. I should NEVER be folding.
        EVen if his stack is bigger I should be calling.

        CODE:
        - In the above situation where he has a small stack, call regardless, other turn doesn't even matter; just my trips with 3 or more overs.
        - If he has a bigger stack, then continue if he only bet, and I have some straight draw on other turn? Or if nothing completed on other turn.
        Say if 4 overs, then nothing completed can continue, but if only 3 overs, then let's have straight draw to continue.
        """

        my_position = 2
        num_list = [13, 9, 8, 7, 6, 3]
        suit_list = ['H', 'C', 'H', 'C', 'D', 'H']
        big_blind = 0.1

        turn1, turn2 = [[14, 'D'], [10, 'D'], [8, 'C'], [3, 'S']], [[13, 'C'], [13, 'D'], [4, 'C'], [4, 'S']]
        biggest_bet = 1.7999999999999998
        pot_size = 3.4
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 12.83
        my_SPR_before_any_betting = 6.79
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 0.82, 6: 1.18, 1: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_turn = FOLD

        bet_tracker = {5: True, 6: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'D'], [8, 'C'], [3, 'S']], [[13, 'C'], [4, 'C'], [4, 'S']],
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

# bot_run23_recent 37:05
    def test_detection_rec_scenario8(self):
        """
        It is checking, but I want to BET for sure.

        I hit nut AKQJ10 straight that wasn't there on the flop.
        And I have nut flush redraw.

        Other flop a straight completed that I don't have, but I have a flush draw above ten and a inside straight draw to the nuts.
        """

        my_position = 2
        num_list = [14, 12, 9, 8, 7, 6]
        suit_list = ['H', 'S', 'H', 'S', 'D', 'C']
        big_blind = 0.1

        turn1, turn2 = [[12, 'H'], [4, 'S'], [3, 'C'], [2, 'S']], [[13, 'S'], [11, 'H'], [10, 'D'], [2, 'H']]
        biggest_bet = 0
        pot_size = 5.3
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 4.1
        my_SPR_before_any_betting = 4.1
        SPR_of_table_not_including_me = {3: 3, 4: 10, 5: 82, 6: 0, 1: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}

        bet_tracker = {5: False, 6: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [3, 'C'], [2, 'S']], [[11, 'H'], [10, 'D'], [2, 'H']],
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