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

    # scenario1 10:26
    def test_new_bot_run_scenario1(self):
        """
        Follow on from flop scenario2.

        I should be getting it in and the bot is getting it in, just check it's for the right reasons :)

        I thought I hate a fold but I don't, (I think).
        But if I look at the situation in connection with the flop, then I HATE the fold.

        Where I have nut straight one flop, and top two pair with ace on rainbow other flop.
        And on the turn a straight completed on the board where I have two pair.

        CODEWISE:
        - I'll write out the scenario from the flop, and make sure that I'm calling if SPR <= 2.5
        - Code out what it is on flop, and on the turn if SPR is <= 2 BET or CALL a bet?
        Make the SPR lower, because if it is higher, than I don't have a fold because what would he be betting with,
        if he has a higher SPR, we are not in good shape; as we don't have the nuts on either turns
        """
        my_position = 5
        num_list = [14, 10, 9, 6, 3, 2]
        suit_list = ['S', 'S', 'S', 'D', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [10, 'D'], [10, 'C'], [2, 'S']], [[14, 'H'], [13, 'D'], [11, 'S'], [6, 'S']]
        pot_size = 10.8
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.2
        SPR_of_table_not_including_me = {6: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 1.82}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'D'], [10, 'C'], [2, 'S']], [[14, 'H'], [13, 'D'], [6, 'S']], my_position, extra_information)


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


# scenario1 18:37
    def test_new_bot_run_scenario2(self):
        """
        Why is it betting?

        It was betting because turned_trips_tcp_with_four_or_more_overcards_turn1 was not bein calculated correctly.
        """
        my_position = 3
        num_list = [13, 12, 9, 8, 7, 4]
        suit_list = ['S', 'H', 'C', 'D', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'C'], [10, 'C'], [7, 'H'], [3, 'C']], [[13, 'D'], [13, 'C'], [11, 'D'], [2, 'C']]
        pot_size = 5.4
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 5.33
        SPR_of_table_not_including_me = {4: 6.02, 5: 2.93, 6: 6.49, 1: 0.0, 2: 3.2}

        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [7, 'H'], [3, 'C']], [[13, 'D'], [13, 'C'], [2, 'C']], my_position, extra_information)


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


# scenario1 41:30
    def test_new_bot_run_scenario3(self):
        """
        It i betting which is GREAT, but check WHY***

        So I have third set on one turn, and other turn wrap with second nut flush draw.

        My SPR on the turn is just above 2.5.

        It is short-handed; but this doesn't matter so much.

        CODEWISE:
        - look under stack_strat function dr18 is another scenario where the code was what this scenario ran through.
        """
        my_position = 5
        num_list = [13, 10, 8, 8, 7, 5]
        suit_list = ['H', 'S', 'H', 'C', 'H', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'C'], [11, 'C'], [9, 'H'], [6, 'H']], [[14, 'D'], [13, 'C'], [8, 'S'], [2, 'C']]
        pot_size = 1.8
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [11, 'C'], [6, 'H']], [[14, 'D'], [8, 'S'], [2, 'C']], my_position, extra_information)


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


# scenario7 58:42 / 59:08
    def test_bot_run_scenario7(self):
        """
        Should defo bet Given table's SPR.

        On the flop nothing completed; on the turn I hit AKQJ10 straight non-rainbow and I don't have flush redraw;
        Other turn some weird straight completed and I have some set now.

        SPR of table is <= 5.

        Believe I should just get it in for SURE.
        Given how ti was played.
        It was checked on the flop too.

        TODO: (DONEEEEEE)
            one thing worth checking is that the other straight that completed DOES NOT
            share any straight completing cards with the AKQJ10 straight that I hit, because
            that makes it likely for other person to have both straights;
            but then again the SPR is 'low' enough to just get it in.

            DONE: see nums_completing_nut_straight_on_turns_different
        """
        my_position = 4
        num_list = [14, 11, 11, 7, 7, 6]
        suit_list = ['C', 'C', 'D', 'H', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'S'], [12, 'H'], [10, 'D'], [7, 'S']], [[14, 'H'], [9, 'S'], [7, 'D'], [6, 'H']]
        pot_size = 4.8
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 10.19
        SPR_of_table_not_including_me = {5: 4.13, 6: 3.62, 1: 6.24, 2: 0, 3: 4.53}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [10, 'D'], [7, 'S']], [[14, 'H'], [9, 'S'], [6, 'H']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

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


# scenario7 1:05:33; I folded in game but pretend that I called and on the turn nothing changed and I didn't hit any
    # flush but board did not pair either.
    def test_bot_run_scenario8(self):
        """
        Continuation from flop scenario8; where I have nut flush draw on both flops and some straights completed.

        I folded in game but pretend that I called and on the turn nothing changed and I didn't hit any
        flush but board did not pair either.

        As long as SPR >= 3.5 I should be calling.

        Nicee it is calling; it is in ###stack_strat#### function where it is CALLING.

        """
        my_position = 3
        num_list = [14, 14, 13, 10, 4, 2]
        suit_list = ['S', 'C', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[8, 'S'], [6, 'C'], [5, 'H'], [3, 'C']], [[7, 'S'], [6, 'S'], [3, 'D'], [2, 'D']]
        pot_size = 3
        chips_detection = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', '+++++++++++++++++++++i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[6, 'C'], [5, 'H'], [3, 'C']], [[7, 'S'], [6, 'S'], [3, 'D']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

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


# scenario new bot run 22 - emergency; check the logs later
    def test_bot_run_scenario9(self):
        """
        Was checked on the flop, on the turn I don't have much but boards are completed and someone bets and I am raising??

        It's folding... not sure what it was doing betting in real game???

        TODO: it will be new bot run 22
        Check the logs later. V IMP, I would have lose a lot if it played through.

        Only thing I can think of is that the program ran slowly and it got the BET from the flop??
        """
        my_position = 4
        num_list = [14, 13, 13, 11, 9, 8]
        suit_list = ['H', 'C', 'D', 'H', 'H', 'C']
        big_blind = 1

        turn1, turn2 = [[11, 'D'], [10, 'D'], [8, 'D'], [6, 'C']], [[11, 'C'], [9, 'S'], [3, 'S'], [2, 'S']]
        pot_size = 30
        chips_detection = {4: False, 5: False, 6: True, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 6.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [10, 'D'], [6, 'C']], [[11, 'C'], [3, 'S'], [2, 'S']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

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