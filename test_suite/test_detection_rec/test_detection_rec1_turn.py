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
                     pos_of_bettor_on_flop, bet_tracker):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # dr1_turn scenario1
    def test_detection_rec_scenario1(self):
        """
        It was checked around on flop, where I have 10 higher flush made.
        And trips on other board, on the flop, and on turn I turned second nut house
        with overhouse avail.

        I am first to act -> should BET out.

        If flush board wasn't completed I should bet out too.
        Or if I have anything rated on the non-paired board.
        And check call on the river, if I still have second nut house on the river.

        N.B. if odd straight completes on the river on the non-paired board, bet out?
        """
        my_position = 1
        num_list = [13, 12, 11, 7, 6, 2]
        suit_list = ['D', 'D', 'S', 'C', 'S', 'S']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'S']], [[8, 'C'], [6, 'D'], [2, 'H'], [2, 'D']]
        pot_size = 3
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 5.458333333333333
        my_SPR_before_any_betting = 5.458333333333333
        SPR_of_table_not_including_me = {6: 0, 1: 2.327777777777778, 2: 14.633333333333333, 3: 0.0,
                                         4: 243.05555555555554, 5: 0.0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1:False, 3:False, 5:False, 6:False, 2:False, 4:False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [9, 'S'], [5, 'S']], [[8, 'C'], [2, 'H'], [2, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario2 8:19
    def test_detection_rec_scenario2(self):
        """
        Continuation from the flop where I have house with overhouse avail one flop.

        Other flop I had higher than 10 flush draw that came in on the turn.
        And other turn I still have house with overhouse avail.

        Opp bets all in on turn I am last to act, only use two in pot.
        There was one guy inbetween us but he folded.

        Write out above, then consider if there is one more guy in the pot.

        In general if SPR is 1 on the turn it will go in with any house I believe.

        I call as expected. But also calling a 3-bet with our SPR's high? Not sure about this play.

        Right I've added that if my SPR and opp's SPR >= 10 and it has been 3-bet then fold.
        Anything less I think stacks too shallow.
        You have to consider river as well, odds are they are getting it in.
        """
        my_position = 5
        num_list = [14, 11, 11, 10, 9, 5]
        suit_list = ['S', 'H', 'D', 'S', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [10, 'C'], [9, 'D'], [9, 'C']], [[12, 'H'], [8, 'H'], [7, 'D'], [3, 'H']]
        pot_size = 25.2
        guy_to_right_bet_size = 25.2
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3
        my_SPR_before_any_betting = 5.4
        SPR_of_table_not_including_me = {6: 0, 1: 1.1, 2: 0, 3: 0, 4: 0}
        am_i_in_position_to_bettor = True
        pos_of_bettor_on_flop = 1
        bet_tracker = {1:True, 3:False, 5:False, 6:False, 2:False, 4:False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'D'], [9, 'C']], [[12, 'H'], [7, 'D'], [3, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario3 8:38
    def test_detection_rec_scenario3(self):
        """
        I am last to act, 4 players in pot (so full-ring play lets say).

        Was checked on flop, board paired lower card on turn, I have two overpairs to board paired card.

        Other turn I have nut straight CLOSED with flush redraw; two flushes on the board.

        Either:
        - I have nut straight with flush redraw OR it's a rainbow board OR on the other board I have two overpairs or a flush draw on board paired.
        Last to act -> BET

        #TODO: come back, not sure if I should add - 4 players in pot.
        """
        my_position = 4
        num_list = [13, 13, 11, 11, 11, 9]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[10, 'H'], [8, 'D'], [7, 'D'], [4, 'H']], [[12, 'C'], [10, 'D'], [10, 'S'], [6, 'D']]
        pot_size = 11.4
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 15
        my_SPR_before_any_betting = 15
        SPR_of_table_not_including_me = {6: 0, 1: 6.5, 2: 9, 3: 9, 5: 0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1: False, 3: False, 5: False, 6: False, 2: False, 4: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'D'], [4, 'H']], [[12, 'C'], [10, 'D'], [6, 'D']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario4 20:02
    def test_detection_rec_scenario4(self):
        """
        I bet on flop, on turn I have still nut straight, other board I only have trips still with 4 overcards;
        I should definitely BET. SPR is around 4 for me, which means if nothing changes on the straight board,
        which it is unlikely to, at worst I am splitting that pot.

        Check that the AKQJ10 straight is considered 'closed'.

        Crucially, I should be aggressor on flop or no aggressor on flop.
        If someone else aggressor I think CALL is fine with what I have. Even CALL a 3-bet.
        SPR too shallow.

        Then code that if I have trips (ahh top card is no longer paired - but can code if it was paired on flop!)
        with 3 or more overs, OR if I was aggressor on flop, AND have nut straight, AND SPR <= 4.5 -> BET out.
        """
        my_position = 1
        num_list = [14, 13, 12, 11, 9, 3]
        suit_list = ['H', 'D', 'C', 'H', 'H', 'S']
        big_blind = 0.6

        turn1, turn2 = [[10, 'D'], [9, 'S'], [9, 'D'], [6, 'D']], [[13, 'C'], [12, 'S'], [11, 'D'], [10, 'S']]
        pot_size = 36
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 4.3
        my_SPR_before_any_betting = 4.3
        SPR_of_table_not_including_me = {6: 8, 2: 0, 3: 0, 4: 1.04, 5: 0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1: False, 3: False, 5: False, 6: False, 2: False, 4: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [9, 'D'], [6, 'D']], [[12, 'S'], [11, 'D'], [10, 'S']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario5 22:40
    def test_detection_rec_scenario5(self):
        """
        I want to test that I have top set on flop, and on turn but on turn an obvious-ish straight got there.
        It is heads up, and opp has SPR of 1 and goes all in.
        I don't have much on other board and weird straight completed on it.

        I want to call, and am writing this to check that I do call.

        I was aggressor on flop in this case, but also check if I am not.

        It folds. idk about this one. I don't hate the fold, if I could see opp's cards I would actually prefer a fold.

        You know what I'll leave it as a fold.
        """
        my_position = 4
        num_list = [13, 13, 12, 11, 11, 5]
        suit_list = ['S', 'D', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        turn1, turn2 = [[9, 'S'], [8, 'H'], [6, 'H'], [4, 'D']], [[13, 'H'], [10, 'S'], [8, 'D'], [7, 'C']]
        pot_size = 48.6
        guy_to_right_bet_size = 42.37
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.2
        my_SPR_before_any_betting = 2.5
        SPR_of_table_not_including_me = {6: 0, 2: 0.95, 3: 0, 4: 2.5, 5: 0}
        am_i_in_position_to_bettor = True
        pos_of_bettor_on_flop = None
        bet_tracker = {1: False, 3: False, 5: False, 6: False, 2: True, 4: False}
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [6, 'H'], [4, 'D']], [[13, 'H'], [10, 'S'], [8, 'D']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

# dr1_turn scenario6 23:58
    def test_detection_rec_scenario6(self):
        """
        I has some wrap and three pair on flop, and I was aggressor (I took over playing).

        On turn I have some straight, and NUT straight (with nut flush redraw) - but any nut straight is fine.

        If I have some straight and nut straight, and no one bet or I bet on flop, then I should check-raise
        or BET and GET it in on turn.

        Nice, it is betting if checked to me; we are three way and I am IP.

        Let's see if we are more than 3 way, and if I am OOP what it does and if someone bets/three bets what it does.

        Yepp bets if checked to me regardless of full-ring and if I am IP. Which is what I'd do in real life.
        Right it gets it in no matter what, fine.

        """
        my_position = 3
        num_list = [14, 12, 7, 5, 4, 2]
        suit_list = ['S', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'H'], [5, 'C'], [3, 'S'], [2, 'H']], [[12, 'S'], [6, 'S'], [4, 'C'], [3, 'H']]
        pot_size = 18.9
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 8
        my_SPR_before_any_betting = 8
        SPR_of_table_not_including_me = {6: 0, 1:0, 4: 8, 2:13, 5: 0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1: False, 3: False, 5: False, 6: False, 2: True, 4: False}
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [5, 'C'], [2, 'H']], [[12, 'S'], [6, 'S'], [4, 'C']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario7 26:33
    def test_detection_rec_scenario7(self):
        """
        I have nut house non-shared tcp. Checking that I raise and GET IT IN.

        Let's check that I check raise? Yes it is bet and check raising.

        And it is getting it in :)
        """
        my_position = 1
        num_list = [14, 11, 9, 8, 4, 3]
        suit_list = ['S', 'C', 'S', 'H', 'D', 'D']
        big_blind = 2

        turn1, turn2 = [[14, 'C'], [8, 'C'], [6, 'H'], [5, 'S']], [[14, 'S'], [14, 'H'], [5, 'S'], [4, 'S']]
        pot_size = 4
        guy_to_right_bet_size = 4
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 30
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {3: 0, 1:0, 6: 25, 2:0, 5: 0, 4:0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1: False, 3: False, 5: False, 6: True, 2: True, 4: False}
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [5, 'C'], [2, 'H']], [[12, 'S'], [6, 'S'], [4, 'C']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario8 28:03
    def test_detection_rec_scenario8(self):
        """
        Checking here on the turn I hit second nut house tcp on turn, when board was not paired on flop
        opponent bet on flop; on flop straight was completed on other board, opponent has SPR = 1.

        If SPR <= 3 and I hit second house on turn that wasn't there on flop, I will call in position for sure.
        Or even OOP call at least once and worry about it on the river.

        NOTE they had the same straight on the flop!!!!

        Any deeper and they wouldn't bet the way they did, so just need to cover cases where SPR is low.
        """
        my_position = 6
        num_list = [14, 10, 8, 8, 5, 3]
        suit_list = ['C', 'D', 'H', 'C', 'C', 'C']
        big_blind = 2

        turn1, turn2 = [[14, 'D'], [14, 'H'], [12, 'S'], [5, 'H']], [[7, 'S'], [7, 'D'], [6, 'C'], [4, 'C']]
        pot_size = 48.6
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 2.3
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {3: 0, 1: 1.15, 2: 0, 5: 0, 4: 0}
        am_i_in_position_to_bettor = True
        pos_of_bettor_on_flop = None
        bet_tracker = {1: True, 3: False, 5: False, 6: False, 2: False, 4: False}
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [5, 'C'], [2, 'H']], [[12, 'S'], [6, 'S'], [4, 'C']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition