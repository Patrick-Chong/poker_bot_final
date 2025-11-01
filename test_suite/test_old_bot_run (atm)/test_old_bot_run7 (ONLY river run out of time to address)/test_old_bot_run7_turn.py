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

    # scenario1 3:47
    def test_new_bot_run_scenario1(self):
        """
        With mine and opp's SPR >= 4 defo should call in position heeads up; and given the nut straight turn
        is double suited flush and I have one of the suits,

        Top set both turns!

        CODEWISE:
        - Importantly opp bet on flop and one flop straight is completed and other nothing is completed.
        - It is heads up and I am IP to opponent.
        - I have set on both turns; say middle or top set on straight completed board
        OR any set on other board.

        - Actually, I could code that I had top set on flop where straight completed and other flop nothing completed.
        - Then on turn, ONE flush draw on the flop where straight completed (makes it more likely nuts will change)
        - And on other turn I have something decent, like set, top two pair, or straight + flush draw.
        CALL a bet.
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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


# scenario1 4:51
    def test_new_bot_run_scenario2(self):
        """
        TODO: NOTHING TO DO,  JUST NOTE THE HAND AND MY NOTES BELOW.

        Nothing to do just look at the situation and imagine we were heads up;
        Look on the river what Velvet has. Unlikely someone can have something on BOTH turns;
        Even aces you're doing okay against, you're getting rolled, but you're doing okay.

        But best to fold ofc, unless SPR is <= 1 then go in.
        My ace on other board is a saver in some ways
        Think about what hands beat you on both, not many.

        Yes, unless SPR was < 1 or something like that you should fold, it is aweful to call here with spr of both of us around 2.5-3;
        you are torching money with your hand.
        In many ways you save money by folding!
        """
        my_position = 3
        num_list = [14, 13, 10, 9, 9, 3]
        suit_list = ['C', 'D', 'S', 'S', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [6, 'D'], [4, 'S'], [4, 'D']], [[7, 'C'], [3, 'H'], [3, 'D'], [2, 'C']]
        pot_size = 9.6
        total_pot_incl_bets = 19.2
        biggest_bet = 9.6
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: True, 6: False, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.42
        SPR_of_table_not_including_me = {4: 0.0, 5: 0.0, 6: 8.47, 1: 2.74, 2: 0.0}
        stack_tracker_start_of_street = {3: 23.2, 4: 0, 5: 0, 6: 81.35, 1: 26.32, 2: 0}
        stack_tracker_my_turn_on_turn = {3: 23.2, 4: 0, 5: 0, 6: 0.0, 1: 0.0, 2: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [6, 'D'], [4, 'S']], [[7, 'C'], [3, 'H'], [2, 'C']], my_position, extra_information)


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


# scenario2 15:39
    def test_new_bot_run_scenario3(self):
        """
        TODO: NOTHING TO CHANGE, JUST NOTE THE HAND AND MY NOTES BELOW.

        Notice the power of position multi-way.
        Maybe Velvet has something, but on flop he didn't bet it was guy to his left that bet then checked on turn.
        And notice the low paired board one turn, and other turn quite dry-ish.

        N.B. is it scary facing a BET OOP when bottom or a low card pairs, unless you have a monster on the other
        turn or you of course have overpair on the low card pairing turn.
        """
        my_position = 1
        num_list = [14, 14, 12, 7, 4, 2]
        suit_list = ['C', 'D', 'S', 'C', 'S', 'D']
        big_blind = 0.2

        turn1, turn2 = [[12, 'C'], [10, 'H'], [7, 'D'], [2, 'H']], [[10, 'D'], [6, 'C'], [3, 'C'], [3, 'D']]
        pot_size = 9.0
        total_pot_incl_bets = 18.0
        biggest_bet = 9.0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.66
        SPR_of_table_not_including_me = {2: 5.03, 3: 0.0, 4: 8.02, 5: 4.55, 6: 0.0}
        stack_tracker_start_of_street = {1: 23.9, 2: 45.23, 3: 0, 4: 72.18, 5: 40.91, 6: 0}
        stack_tracker_my_turn_on_turn = {1: 23.9, 2: 45.23, 3: 0, 4: 72.18, 5: 31.91, 6: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [7, 'D'], [2, 'H']], [[10, 'D'], [6, 'C'], [3, 'C']], my_position, extra_information)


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


# scenario4 24:12
    def test_new_bot_run_scenario4(self):
        """
        On turn hit second nut flush and top set on both turns; SPR <= 1.5 -> GET IT IN.
        """
        my_position = 1
        num_list = [13, 13, 9, 8, 7, 5]
        suit_list = ['H', 'D', 'H', 'C', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [11, 'H'], [6, 'H'], [3, 'H']], [[13, 'S'], [11, 'D'], [9, 'C'], [2, 'C']]
        pot_size = 19.2
        total_pot_incl_bets = 19.2
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.06
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 3.28, 5: 2.52, 6: 0.0}
        stack_tracker_start_of_street = {1: 20.4, 2: 0, 3: 0, 4: 62.93, 5: 48.46, 6: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [6, 'H'], [3, 'H']], [[13, 'S'], [11, 'D'], [2, 'C']], my_position, extra_information)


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



# scenario5 29:22
    def test_new_bot_run_scenario5(self):
        """
        TODO: MONITOR; fix put in place to correct the positions in my_stack for both old and new laptop

        Something went quite wrong with stack detection;
        1) My stack on my turn was detected as 0, hence <= 20% of pot so it went all in
        2) It says I bet on flop (which I didn't hence it is going all in with 20% of stack)
        3) Stack tracker on my turn looks wrong; the position of the stacks are wrong

        Found the issue..
        When I added this:

            if not chips_detection.get(pos):
                first_run_stacks.append(str(stack_tracker_start_of_street[pos]))
                continue

        'pos' references the images starting from my stack.
        But I use it to reference the pos in chips_detection, which is wrong.
        And they guy in position 1 (seat was empty so stack set to 0, hence it set my stack to 0)....
        """


# scenario6 42:03
    def test_new_bot_run_scenario6_1(self):
        """
        Bot is betting, which I love, but it's because low SPR.

        Check what happens if my SPR was >= 3 in this case; should still be calling for sure.

        See scenario below this one.
        """
        my_position = 5
        num_list = [14, 14, 11, 11, 7, 5]
        suit_list = ['S', 'H', 'S', 'H', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[12, 'H'], [10, 'C'], [6, 'C'], [4, 'H']], [[12, 'C'], [11, 'C'], [9, 'D'], [3, 'S']]
        pot_size = 15.6
        total_pot_incl_bets = 59.09
        biggest_bet = 43.49
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: True, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 1.42
        SPR_of_table_not_including_me = {6: 0.0, 1: 0.0, 2: 0.65, 3: 8.03, 4: 1.79}
        stack_tracker_start_of_street = {5: 22.2, 6: 0, 1: 0, 2: 10.2, 3: 125.19, 4: 27.89}
        stack_tracker_my_turn_on_turn = {5: 0.0, 6: 0, 1: 0, 2: 10.2, 3: 22.2, 4: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4,
                             'my_on_river_action': 'BET'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [6, 'C'], [4, 'H']], [[11, 'C'], [9, 'D'], [3, 'S']], my_position, extra_information)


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

    # scenario6 see scenario above this
    def test_new_bot_run_scenario6_2(self):
        """
        Continuation of above scenario; in above scenario it gets it in because low SPR.
        I want to check I am still calling a BET if SPR's are higher.

        CODEWISE:
        - Top set on flop with some flush draw on turn on straight completed turn.
        - Other board Nut flush draw over pair and inside straight draw (I also have a second flush draw in fact but maybe don't code this).
        On second non-completed turn I also have smaller nut straight draw with lower cards, but again not sure I should code this.

        I am artificially increasing my_SPR in this scenario.

        Niceee it is calling, now let me check why.
        It is in stack_strat_on_turn() I like it, it is geneal though.

        TODO: consider adding something more specific for this case? - it is running through some generic code (that isn't bad tbh).
            MY CONCERN and want for adding a more specific scenario is for bigger pots; I would want to be drawing to the nuts if calling multi-way
            if it is heads up, then happy to go with this generic code. Also, to consider SPR more, this generic case doesn't consider it much.
        """
        my_position = 5
        num_list = [14, 14, 11, 11, 7, 5]
        suit_list = ['S', 'H', 'S', 'H', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[12, 'H'], [10, 'C'], [6, 'C'], [4, 'H']], [[12, 'C'], [11, 'C'], [9, 'D'], [3, 'S']]
        pot_size = 15.6
        total_pot_incl_bets = 59.09
        biggest_bet = 43.49
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: True, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {6: 0.0, 1: 0.0, 2: 0.65, 3: 8.03, 4: 1.79}
        stack_tracker_start_of_street = {5: 22.2, 6: 0, 1: 0, 2: 10.2, 3: 125.19, 4: 27.89}
        stack_tracker_my_turn_on_turn = {5: 0.0, 6: 0, 1: 0, 2: 10.2, 3: 22.2, 4: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [6, 'C'], [4, 'H']],
                               [[11, 'C'], [9, 'D'], [3, 'S']], my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list,
                                                                                                      turn1, turn2,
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


# scenario7 46:44
    def test_new_bot_run_scenario7(self):
        """
        Notice the SEMI-BLUFF from babamama; maybe he has it, but note the 4 is in my hand ;)

        Notice his position, short-handed, check you are doing the same; he could have 3 5 to be fair or be
        repping it, since he bet flop, in which case check you are playing it the same way, I'm sure my bot is.

        CODEWISE:
        - He was aggressor in position, it is heads up on the next street.
        - And the flop that was 'open' is not COMPLETED*** ; the other flop A 2 4 is pretty closed.
        - IF SPR >= 3, should BET as BLUFF.
        I must've bet for a reason on the flop if I was in babamama's shoes.

        My hand doesn't really matter, but say I don't have the 3 56 straight, and perhaps have the 5 6 straight,
        so on the turn it did not get better for me, but unlikely for him either.

        In scenario below I'll code out as close to babamama's situation as I can.

        ooooo it is betting!
        TODO: NOTHING TO DO, JUST TO NOTE;
            it is bluffing already; but perhaps worth adding that other turn is closed to some degree OR that I have decent equity on other turn.
            YESS added anything rated on the other turn; because this covers a lot of stuff
        """
        my_position = 1
        num_list = [13, 11, 10, 10, 4, 2]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[8, 'D'], [7, 'D'], [4, 'S'], [4, 'H']], [[14, 'C'], [10, 'D'], [4, 'C'], [2, 'H']]
        pot_size = 4
        total_pot_incl_bets = 4
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 0, 3: 10}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [4, 'S']], [[14, 'C'], [4, 'C'], [2, 'H']], my_position, extra_information)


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



# scenario8 56:06
    def test_new_bot_run_scenario8(self):
        """
        Interesting bluff/semi-bluff spot if SPR >= 3 and heads up.
        I have 3 of the Aces***

        Yes, if I am IP to bettor and it is checked to me, check that I am SEMI-BLUFFING.

        I initially thought to add a condition if either myself or OPP bet, but I don't think it matters;

        CODEWISE:
        - I have trips tcp non-shared one turn
        - Other board is low card pairs with the trips num
        - SPR >= 2 (look at my SPR in this situation- I should bet if checked to me).
        Especially if it is checked me and I am IP.
        - I am IP checked to me, or even OOP can do this.
        Fold to raise.
        """
        my_position = 4
        num_list = [14, 13, 7, 7, 5, 2]
        suit_list = ['D', 'S', 'H', 'C', 'H', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [4, 'C'], [4, 'D'], [2, 'D']], [[14, 'C'], [14, 'S'], [11, 'H'], [10, 'D']]
        pot_size = 14.4
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [4, 'C'], [4, 'D']], [[14, 'C'], [11, 'H'], [10, 'D']], my_position, extra_information)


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



# scenario9 1:06:21
    def test_new_bot_run_scenario9(self):
        """
        Worth a call given odds? - special scenatio to capture if you have big wrap draw and like top two pair
        (i.e. drawing to the nuts) and price is very good, e.g. 3 people bet and called behind you.

        CODEWISE:
        - open-ended straight draw to nuts one turn (or second nut wrap in this case actually)
        - flop two pair on straight completed board other turn
        I.E. BOTH turns drawing to the nuts.
        If say 3 other people already in pot, and my_SPR is >= 10, then call a bet.
        """
        my_position = 2
        num_list = [14, 11, 10, 9, 7, 4]
        suit_list = ['H', 'D', 'C', 'C', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[10, 'D'], [8, 'H'], [5, 'S'], [2, 'D']], [[7, 'C'], [4, 'C'], [3, 'H'], [2, 'S']]
        pot_size = 2.0
        total_pot_incl_bets = 10.0
        biggest_bet = 2.0
        chips_detection = {2: False, 3: True, 4: True, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12.8
        SPR_of_table_not_including_me = {3: 19.8, 4: 22.0, 5: 12.78, 6: 73.03, 1: 0.0}
        stack_tracker_start_of_street = {2: 25.6, 3: 39.6, 4: 43.99, 5: 25.56, 6: 146.05, 1: 0}
        stack_tracker_my_turn_on_turn = {2: 0.0, 3: 25.6, 4: 41.99, 5: 23.56, 6: 144.05, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'D'], [8, 'H'], [5, 'S']], [[4, 'C'], [3, 'H'], [2, 'S']],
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


# scenario10 13:18 / 14:00
    def test_bot_run_scenario10(self):
        """
        Should either bet out, or call a bet, I prefer calling a bet to control size of pot.
        Especially when I have made flush on other turn.

        CODEWISE:
        - Say made flush above 10, and other turn, turned trips tcp (wasn't paired on flop).
        - What makes me want to call is that there are so many clubs across both turns.
        (N.B. I've seen this a few times now 7 total clubs accounted for!)
        - Was checked on flop.
        """
        my_position = 2
        num_list = [14, 12, 10, 8, 7, 3]
        suit_list = ['H', 'S', 'C', 'C', 'D', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [7, 'C'], [3, 'C'], [2, 'H']], [[14, 'D'], [14, 'S'], [13, 'C'], [4, 'C']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {1: False, 2: False, 3: False, 4: True, 5: True, 6: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 14.28
        SPR_of_table_not_including_me = {2: 26.13, 3: 62.0, 4: 41.1, 5: 23.73, 6: 8.11}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [3, 'C'], [2, 'H']], [[14, 'D'], [13, 'C'], [4, 'C']],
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