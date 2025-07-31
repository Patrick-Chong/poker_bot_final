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

    # bot_run7 1:11
    def test_bot_run_scenario1(self):
        """
        I have nut flush draw (different suit on both flops).

        One straight is completed and I have second nut straight, and other nothing is completed.
        I have overpair of aces on that board with the nut flush draw.

        If you calculate, even if someone has nut straight, we are basically flipping overall I believe.
        And if more than one person ends up in pot, I have very good equity with nut flush draws on both boards.
        Pot odds is great I mean.

        I am first to act, in terms of coding, if no one BET I will BET, otherwise I like a call.
        ANd likely calling on turn if board where nothing completes pairs, or if flush completes of course.
        """
        my_position = 1
        num_list = [14, 14, 11, 6, 5, 2]
        suit_list = ['C', 'D', 'H', 'D', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[5, 'S'], [4, 'C'], [3, 'C']], [[9, 'D'], [8, 'D'], [3, 'S']]
        biggest_bet = 0.0
        pot_size = 10.8
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 5.86
        my_SPR_before_any_betting = 5.86
        SPR_of_table_not_including_me = {1: 5.86, 2: 0.0, 3: 4.02, 4: 5.04, 5: 0.0, 6: 11.42}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = {5: False, 2: False, 1: False, 4: False, 6: False}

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

# bot_run7 continuation from above scenario1
    def test_bot_run_scenario2(self):
        """
        Continuation from above scenario1, say instead nothing completed on either flops.
        I have overpair on both flops and nut flush draw on both flops.

        Nice, it is betting.
        """
        my_position = 1
        num_list = [14, 14, 11, 6, 5, 2]
        suit_list = ['C', 'D', 'H', 'D', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[8, 'S'], [4, 'C'], [3, 'C']], [[9, 'D'], [8, 'D'], [3, 'S']]
        biggest_bet = 0.0
        pot_size = 10.8
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 5.86
        my_SPR_before_any_betting = 5.86
        SPR_of_table_not_including_me = {1: 5.86, 2: 0.0, 3: 4.02, 4: 5.04, 5: 0.0, 6: 11.42}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        # action_on_flop = CALL
        bet_tracker = {5: False, 2: False, 1: False, 4: False, 6: False}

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

# bot_run7 3:45
    def test_bot_run_scenario3(self):
        """
        Addressing a well known issue I haven't addressed, when I should BET according to my analysis,
        but because someone fake bet, I believe it calls rather than BETs, it should 100% BET over the fake BET.

        Oh no, actually it is not betting, it is just CALLING accoding to the analysis, but it should BET for sure.

        I have top set one board, one-toned straight draw. Other flop I have top two pair, also one toned straight draw.
        Code wise:
        - Bet if not one BET, and if someone BET's then call is okay.
        On second thought, BET and get it in if both flops are rainbow.
        - I reckon raise a BET, if both boards are one toned STRAIGHT.
        - Or they could be drawing on both boards, which is the case in this scenario, and they were in pretty bad shape on the turn.
        But on the flop they had equity, but pot odds I was better since 2 of them.

        (N.B no need to check one-toned straight; just code if both boards rainbow, it is much easier).

        TODO: consider on board where I have two pair, make sure one of the pairs is above 10? prefer to be somewhat secure.
        """
        my_position = 3
        num_list = [14, 13, 13, 10, 9, 9]
        suit_list = ['C', 'C', 'D', 'D', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[10, 'C'], [9, 'S'], [4, 'H']], [[13, 'S'], [10, 'H'], [7, 'D']]
        biggest_bet = 1.1999999999999886
        pot_size = 6.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 56.67
        my_SPR_before_any_betting = 11.33
        stack_tracker_start_of_street = {3: 68.0, 4: 56.1, 5: 38.0, 6: 54.7, 1: 0, 2: 134.7}
        stack_tracker_my_turn_on_flop = {3: 68.0, 4: 56.1, 5: 38.0, 6: 54.7, 1: 0, 2: 133.5}
        SPR_of_table_not_including_me = {3: 11.33, 4: 9.35, 5: 6.33, 6: 9.12, 1: 0.0, 2: 22.45}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        bet_tracker = {5: False, 2: False, 1: False, 4: False, 6: False}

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

# bot_run7 9:00
    def test_bot_run_scenario4(self):
        """
        I called in game but I don't like it so much.

        On second thought I don't hate it, but there is something I want to check on the turn.

        One flop I have nut flush draw and two inside straight draws, one to the nut AKQJ10, and the other
        one to the second nut straight, it is a non-obvious straight completing.

        After I call if the second nut straight comes in, and if other turn completes (it is not completed on the flop).
        And SPR is <= 1.5 for myself or opp, and IMPORTANTLY OPP BET ON THE FLOP.
        Then I should CALL IT OFF REGARDLESS.
        MUST BE HEADS UP AS WELL. So I'll check this scenario on the turn.

        I am writing the scenario below just for reference, I know it calls, becasue I didn't change anything.

        ... it's folding when I run it in the analysis now???

        TODO: come back, I am folding for now.
        N.B. in the real scenario there is someone inbetween us, so even if I hit the second nut straight I
        am not convinced it is good most of the time. Fold is not bad; if I was IP to everyone then it is a different story.
        """
        my_position = 1
        num_list = [14, 14, 11, 10, 8, 3]
        suit_list = ['H', 'C', 'S', 'S', 'C', 'H']
        big_blind = 0.6

        flop1, flop2 = [[12, 'H'], [10, 'C'], [7, 'H']], [[12, 'D'], [6, 'H'], [3, 'D']]
        biggest_bet = 6.0
        pot_size = 6.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: True, 5: True, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 14.5
        my_SPR_before_any_betting = 14.5
        stack_tracker_start_of_street = {1: 87.0, 2: 92.5, 3: 28.8, 4: 0, 5: 0, 6: 131.0}
        stack_tracker_my_turn_on_flop = {1: 87.0, 2: 92.5, 3: 22.8, 4: 0, 5: 0, 6: 0}
        SPR_of_table_not_including_me = {1: 14.5, 2: 15.42, 3: 4.8, 4: 0.0, 5: 0.0, 6: 21.83}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_flop = CALL

        bet_tracker = {5: False, 2: False, 3: True, 4: False, 6: False}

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

# bot_run7 25:08
    def test_bot_run_scenario5(self):
        """
        Rainbow flops nothing completed, I have top pair Ace on both flops, one flop I have two pair, which is >= 10.
        I am OOP full ring, I should bet out once at least, and fold to any raise.
        Unless someone has a set it is hard for them to continue, they may have a draw in which case I want to charge them.
        """
        my_position = 1
        num_list = [14, 11, 10, 8, 7, 6]
        suit_list = ['S', 'C', 'D', 'H', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14, 'D'], [11, 'H'], [5, 'S']], [[14, 'C'], [12, 'H'], [6, 'S']]
        biggest_bet = 0.0
        pot_size = 6.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 10.8
        my_SPR_before_any_betting = 10.8
        stack_tracker_start_of_street = {1: 64.8, 2: 51.3, 3: 27.9, 4: 0, 5: 201.0, 6: 124.8}
        stack_tracker_my_turn_on_flop = {1: 64.8, 2: 51.3, 3: 27.9, 4: 0, 5: 201.0, 6: 124.8}
        SPR_of_table_not_including_me = {1: 10.8, 2: 8.55, 3: 4.65, 4: 0.0, 5: 33.5, 6: 20.8}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

        bet_tracker = {5: False, 2: False, 3: False, 4: False, 6: False}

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

# bot_run7 42:31
    def test_bot_run_scenario6(self):
        """
        I have top set on rainbow flop nothing completed.
        Other flop I don't have much, straight is completed with a flush draw.

        SPR's are big on the table, someone bet, I am OOP with 3 players to act behind me.

        I should call at least once!
        It is currently folding.
        """
        my_position = 3
        num_list = [14, 14, 11, 9, 9, 3]
        suit_list = ['S', 'H', 'H', 'C', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[10, 'S'], [7, 'C'], [6, 'C']], [[14, 'C'], [6, 'D'], [4, 'H']]
        biggest_bet = 2.6999999999999886
        pot_size = 5.4
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 24.11
        my_SPR_before_any_betting = 12.06
        SPR_of_table_not_including_me = {3: 12.06, 4: 22.22, 5: 26.44, 6: 22.67, 1: 35.59, 2: 24.7}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = FOLD

        bet_tracker = {5: False, 2: False, 1: True, 4: False, 6: False}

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


# bot_run7 53:33
    def test_bot_run_scenario7(self):
        """
        Here I am not sure why I am calling, check why. I should fold.

        Ahh the biggest bet is detected as something tiny.

        stack_tracker_start_of_street of the guy who BET was not detected correctly, or detected as 0.

        IMPORTANT ISSUE DETECTED:
        - actually it correctly marked position 4 guy as FOLDED.
        But this translated to setting stack of position 3 to be 0 !
        And including position 4's stack, which should be 0 instead.

        ACTUALLY! THe above isn't quite right.
        It is during the detection that it was set to 0, not because of fold_tracker.

        FOUND IT! - I set the stack to 0, if '' is detected or if none of the characters are numeric/numbers.
        The odd thing is that the number is so long in this case, but anyway.
        Going forward this case would have been caught, because the person's stack would have gone from
        0 on first stack to some number on my_turn.

        TODO: - ADDED VALIDATION that no stack can go UP in value between start to my_turn
        """
        my_position = 5
        num_list = [14, 9, 8, 4, 3, 3]
        suit_list = ['S', 'D', 'D', 'H', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13, 'H'], [7, 'D'], [3, 'H']], [[10, 'D'], [9, 'H'], [4, 'S']]
        biggest_bet = 0.0
        pot_size = 6.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 10.8
        my_SPR_before_any_betting = 10.8
        stack_tracker_start_of_street = {1: 64.8, 2: 51.3, 3: 27.9, 4: 0, 5: 201.0, 6: 124.8}
        stack_tracker_my_turn_on_flop = {1: 64.8, 2: 51.3, 3: 27.9, 4: 0, 5: 201.0, 6: 124.8}
        SPR_of_table_not_including_me = {1: 10.8, 2: 8.55, 3: 4.65, 4: 0.0, 5: 33.5, 6: 20.8}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'CALL'}
        # action_on_flop = CALL

        bet_tracker = {5: False, 2: False, 3: False, 4: False, 6: False}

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