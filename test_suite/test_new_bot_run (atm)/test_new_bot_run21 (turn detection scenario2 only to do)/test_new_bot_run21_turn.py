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

    # scenario1 26:34
    def test_new_bot_run_scenario1(self):
        """
        Interesting turn play, BOT is betting but I stopped it manually.

        After a think, given SPR is around 3 (in code >= 3).
        ONLY BET if I am LAST to act.
        Because someone could have called flop with nut flush.

        And only call off/bet river if I hit the nuts on at least one river.

        I am commenting out a big chunk of the 'general' code.
        I don't remember my code running through that anytime recently.
        And I don't agree with quite a lot of the plays.

        N.B. Adding a scenario just below this to check that I do CALL a bet, if my SPR >= 3.
        I would defo call in real life.

        TODO: on second thought I actually don't hate the BET, sure someone could have called with a flush draw. but at
            the same time others could have called with trips? And given how it was played I don't believe anyone had nut flush

            ****THE THING I LIKE ABOUT THIS GENERAL CODE IS THAT IT IS TAKING INITIATIVE, SO IT WILL BET ONLY IF IT HAS BEEN
            CHECKED TO ME, IT WON'T CALL A BET I BELIEVE, LIKE IN THIS SCENARIO****
            EVEN THOUGH IN THIS PARTICULAR CASE I LIKE A CALL IF SPR >= 2.5
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)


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

    # scenario1_2 26:34
    def test_new_bot_run_scenario1_2(self):
        """
        See scenario1 above, it is another version of the same scenario if I was facing a BET.

        Say my SPR >= 3

        I DON'T HATE A fold to be honest.
        Someone with King of clubs flush has me in terrible shape.

        I reckon if my SPR >= 3 and it was checked on the flop and on turn someone bet, then I would call.
        But if bet on flop and then again on turn I would fold, since they likely have the house (which did
        not change on the turn).

        I bet on flop and on turn SPR is 3 roughly. And we are short-handed I am in middle position.

        If I am IP to bettor as well then call, otherwise FOLD.

        Let's say I am IP to bettor.
        """
        my_position = 2
        num_list = [13, 12, 11, 11, 9, 5]
        suit_list = ['S', 'D', 'H', 'D', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'C'], [11, 'C'], [7, 'H'], [4, 'C']], [[13, 'H'], [13, 'D'], [10, 'S'], [6, 'C']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: True, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [4, 'C']],
                               [[13, 'H'], [13, 'D'], [10, 'S']], my_position, extra_information)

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


    # scenario2 45:47
    def test_new_bot_run_scenario2(self):
        """

        TODO Haven't address the below
        Checking an overhouse on the turn??

        TODO: Ahh it misdetected 7 of Spades for 4 of Spades...
        On turn2,

        TODO: show() turn2 and see if it looks good.
        """
        my_position = 5
        num_list = [14, 9, 9, 6, 4, 3]
        suit_list = ['C', 'C', 'D', 'C', 'H', 'C']
        big_blind = 1.0

        turn1, turn2 = [[11, 'H'], [8, 'S'], [3, 'S'], [2, 'D']], [[9, 'H'], [7, 'H'], [6, 'H'], [4, 'S']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 7.38
        SPR_of_table_not_including_me = {6: 17.35, 1: 0.0, 2: 16.98, 3: 14.05, 4: 6.12}
        stack_tracker_start_of_street = {5: 184.48, 6: 433.82, 1: 0, 2: 424.5, 3: 351.13, 4: 153.09}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [8, 'S'], [2, 'D']], [[9, 'H'], [7, 'H'], [6, 'H']], my_position, extra_information)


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


    # scenario3 1:29:22
    def test_new_bot_run_scenario3(self):
        """
        Why am I betting this? SEMI-BLUFF?
        It was checked on the flop so I don't hate it. But don't love it at the same time.
        Check why.

        YEP SEMI-BLUFFING: where e.g. 4 4 turn paired and another 4 is on other turn, so only one 4 left out there.
        And I have something on other non-paired turn, and I am IP checked to me.

        And it was checked on the flop.
        """
        my_position = 3
        num_list = [13, 12, 10, 9, 8, 8]
        suit_list = ['D', 'S', 'S', 'S', 'S', 'D']
        big_blind = 1.0

        turn1, turn2 = [[14, 'D'], [5, 'D'], [4, 'H'], [4, 'C']], [[13, 'S'], [6, 'D'], [4, 'D'], [3, 'C']]
        pot_size = 8.0
        total_pot_incl_bets = 8.0
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: True, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 59.97
        SPR_of_table_not_including_me = {4: 0.0, 5: 0.0, 6: 33.27, 1: 83.65, 2: 9.11}
        stack_tracker_start_of_street = {3: 479.75, 4: 0, 5: 0, 6: 266.15, 1: 669.19, 2: 72.85}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[14, 'D'], [5, 'D'], [4, 'H']], [[13, 'S'], [6, 'D'], [3, 'C']], my_position, extra_information)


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



# scenario4 1:47:00
    def test_new_bot_run_scenario4(self):
        """
        Why is it checking the turn?? I have nut straight (with overhouse avail) HOWEVER
        it was tcp on the flop.
        And I have nut house on the other turn.

        Yepp nothing misdetected and it is not check raising.

        Defo should be getting it in.
        """
        my_position = 2
        num_list = [10, 6, 5, 4, 3, 2]
        suit_list = ['D', 'C', 'C', 'C', 'D', 'S']
        big_blind = 1.0

        turn1, turn2 = [[13, 'S'], [7, 'D'], [6, 'H'], [3, 'S']], [[10, 'S'], [5, 'H'], [5, 'D'], [2, 'H']]
        pot_size = 54.0
        total_pot_incl_bets = 54.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: True, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 9.1
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 0.0, 6: 10.71, 1: 0.0}
        stack_tracker_start_of_street = {2: 491.51, 3: 0, 4: 0, 5: 0, 6: 578.4, 1: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'D'], [6, 'H'], [3, 'S']], [[5, 'H'], [5, 'D'], [2, 'H']], my_position, extra_information)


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

# scenario5 1:31:00
    def test_new_bot_run_scenario5(self):
        """
        Continuation from scenario4 on flop.

        I hit nut straight AKQJ10 with nut flush redraw on one turn.

        Other turn I turned second set on nothing completed turn.

        It is heads up and I am OOP. I should check-raise in every situation; I mean regardless of position and no. of players in pot of course.

        I am indeed check-raising.
        """
        my_position = 1
        num_list = [13, 13, 10, 10, 7, 6]
        suit_list = ['S', 'C', 'C', 'D', 'H', 'C']
        big_blind = 1.0

        turn1, turn2 = [[14, 'C'], [12, 'C'], [11, 'H'], [5, 'S']], [[11, 'S'], [10, 'H'], [4, 'H'], [2, 'D']]
        pot_size = 15
        total_pot_incl_bets = 15
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: True, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 25
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 0.0, 6: 4.2, 1: 0.0}
        stack_tracker_start_of_street = {2: 491.51, 3: 0, 4: 0, 5: 0, 6: 578.4, 1: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [12, 'C'], [5, 'S']], [[11, 'S'], [4, 'H'], [2, 'D']], my_position, extra_information)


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