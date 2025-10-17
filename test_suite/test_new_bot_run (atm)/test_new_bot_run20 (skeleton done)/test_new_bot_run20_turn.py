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
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 17:39.
    def test_new_bot_run_scenario1(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Check that I am BETTING IP. When checked to me.

        Important thing is that I have nuts on one turn, and other turn nuts changed and I have something strong.
        And opp who bet on the flop are checking on the turn.

        SPR is around 3.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario2 22:26
    def test_new_bot_run_scenario2(self):
        """
        TODO: haven't changed the below it is from another bot run.

        BLocking the nut straight on both and having top set with nut flush, I should 100% be betting the POT.
        And if nothing changes on the river for the A K 10 board, I should POT it again if checked to m.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario3 28:12
    def test_new_bot_run_scenario3(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Checked on flop, on turn I turned second nut house tcp, other turn non-top card paired -> BET.
        If raised then can reconsider.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition



# scenario3 34:38
    def test_new_bot_run_scenario4(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Check that if I called on the flop I am calling again on the turn given my hand and SPR and op's SPR.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario5 36:05
    def test_new_bot_run_scenario5(self):
        """
        TODO: haven't changed the below it is from another bot run.

        What is this fold? SPR misdetected?
        Should have bet and got it in? Or at the ver least called.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition



# scenario5 42:42
    def test_new_bot_run_scenario6(self):
        """
        TODO: haven't changed the below it is from another bot run.

        After it is checked on the flop, I should BET this on the turn for sure.

        Check why it is betting on the river.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario7 47:39
    def test_new_bot_run_scenario7(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Short-handed I like to semi-bluff spots like this if first to act.
        Where turns are very tight and completed. ANd checked on flop crucially.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario8 14:36
    def test_new_bot_run_scenario8(self):
        """
        Follow on from flop scenario2.

        Checking that I do get it in on the turn.

        In real life it went all in so I'll simulate what the pot_size etc would have been had I called the
        bet on the flop.

        I am folding to a bet... so let's change it.

        SPR <= 2.5 should bet and get it in given the action and flop/turn.

        On the flop I was NOT aggressor, but there was a straight completed on flop, and other board nothing completed
        I hit nut house with overhouse avail on the flop that was not completed
        And the board paired on the flop where AKQJ10 completed, crucially the flush did not complete, where
        there was a flush draw on the flop.

        CODEWISE:
        - if straight completed one board, and other board non-completed, I was not aggressor on the flop;
        if I hit nut house with overhouse avail on one turn, and nut straight on board pair other turn
        - If SPR <= 2.5 -> GET IT IN.
        """
        my_position = 2
        num_list = [14, 12, 7, 7, 6, 3]
        suit_list = ['S', 'C', 'H', 'C', 'D', 'S']
        big_blind = 0.4

        turn1, turn2 = [[13, 'D'], [11, 'C'], [11, 'S'], [10, 'D']], [[12, 'H'], [6, 'H'], [6, 'C'], [5, 'S']]
        pot_size = 18
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.2
        SPR_of_table_not_including_me = {1: 0, 3: 1.6, 4: 0, 5:0, 6:15}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [11, 'C'], [10, 'D']], [[12, 'H'], [6, 'H'], [5, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario9
    def test_new_bot_run_scenario9(self):
        """
        Continuation from flop scenario3. The bot folded but I've added so it calls now, as I would in real life.

        On the flop I have nut straight closed, other board I have two pair with top pair and inside straight draw.

        Both flops had flush draws that did not complete on turn; and on turn I have nut straight closed still on the turn,
        other turn I hit my inside straight draw, but there is a higher straight draw avail.
        But I am 99% good, and 100% should get it in.
        Highest SPR on the turn would be around 4.

        It is betting if checked to me, but folding to a bet??

        # TODO: check that the straights are not completed by the same cards****
        """
        my_position = 6
        num_list = [14, 10, 8, 6, 3, 2]
        suit_list = ['H', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        turn1, turn2 = [[13, 'S'], [7, 'C'], [5, 'C'], [4, 'D']], [[8, 'C'], [5, 'H'], [4, 'H'], [3, 'C']],
        pot_size = 17.6
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: True, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 7
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0.0, 4: 4.5, 5: 2}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'C'], [5, 'C'], [4, 'D']], [[8, 'C'], [4, 'H'], [3, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition