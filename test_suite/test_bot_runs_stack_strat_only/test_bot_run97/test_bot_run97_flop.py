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
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run97 05:25
    def test_bot_run_scenario1(self):
        """
        TODO: maybe: come back later to add MAYBE, maybe not becasue I don't mind a fold on second thought.
        It was calling/betting in the scenario because it went down the wrong path.
        in particular on the flop where I didn't have top set, I forgot to add that nothign completed
        in the scenario coded, so it went through that scenario.

        After adding that nothing completed on other flop, this scenario turns into a FOLD.

        HOWEVER, I would call in reality, given the SPR's, or actually I thought of something more
        clever, if total_pot_incl_bets is >= my_stack.
        And if board where I have top set is rainbow -> GET IT IN. I have enough equity?

        Actually let's be more specific if my top set is above 10, and another card on the flop is above 10
        (so there is wrap available, but I have two of the wrap cards).
        in this case 14 13 on flop so 12 11 10 are wrap cards and I have 11 and 10 in my hand.

        ON SECOND THOUGHT, I don't mind a FOLD.
        I think this is best, even though I won in this scenario, the guy was kind of rolling me on the turn.
        """
        my_position = 6
        num_list = [14, 14, 11, 10, 9, 5]
        suit_list = ['C', 'D', 'S', 'D', 'D', 'H']
        big_blind = 0.1

        flop1, flop2 = [[14, 'H'], [13, 'S'], [4, 'D']], [[6, 'D'], [3, 'S'], [2, 'H']]
        pot_size = 0.75
        total_pot_including_bets = 25.63
        guy_to_right_bet_size = 0.75
        has_it_been_three_bet = True
        player_plaques = {6: 'green', 1: 'pink', 2: 'pink', 3: 'pink', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: True, 6: False}
        chips_detection = {6: True, 1: True, 2: True, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 24.48
        my_SPR_before_any_betting = 24.48
        stack_tracker = {6: 18.36, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0, 5: 0}
        SPR_of_table_not_including_me = {1: 30.173333333333332, 2: 30.173333333333332, 3: 30.173333333333332, 4: 0,
                                         5: 0, 6: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run97 07:48
    def test_bot_run_scenario2(self):
        """
        Initially I thought check raise get it in.

        But on second thought, maybe call isn't too bad? - the board is two toned.
        Look at turn and river.. I would have lost.
        Look at the board I Have top set, someone has nut flush draw and striaght draw, I am
        50% against him, and on other flop I have open ended straight, and there is a flush
        draw on board, which I DO NOT have.
        If I did have the flush draw, then a case for check raising, but otherwise my hand is too weak.

        The bot knows best/plays tight and right - calling is better option.

        But here total_pot_incl_bet misdetected, but it gave me a good idea.
        It also raised an exception, which is right to do.

        ADDING:
        If three digits detected, simply add a decimal point after the first one.
        If four digits detected, add a decimal after first two.
        If five digits, add decimal after third one!
        """
        my_position = 2
        num_list = [13, 10, 10, 9, 7, 3]
        suit_list = ['S', 'C', 'D', 'D', 'D', 'S']
        big_blind = 0.1

        flop1, flop2 = [[12, 'D'], [8, 'H'], [7, 'H']], [[10, 'H'], [4, 'C'], [3, 'C']]
        pot_size = 0.72
        total_pot_including_bets = 0.72
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey'}
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR = 35.63888888888889
        my_SPR_before_any_betting = 35.63888888888889
        stack_tracker = {2: 25.66, 3: 7.51, 4: 17.66, 5: 0.44, 6: 19.41, 1: 22.9}
        SPR_of_table_not_including_me = {2: 0, 3: 10.430555555555555, 4: 24.52777777777778, 5: 0.6111111111111112,
                                         6: 26.958333333333336, 1: 31.805555555555554}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run97 scenario3 28:23
    def test_bot_run_scenario3(self):
        """
        I have nut straight closed with bottom set on other flop.
        Someone bet, I should raise and get it in.

        I am dominating a lot of hands.
        """
        my_position = 6
        num_list = [11, 9, 5, 5, 4, 3]
        suit_list = ['C', 'H', 'H', 'D', 'C', 'H']
        big_blind = 0.1

        flop1, flop2 = [[14, 'H'], [8, 'D'], [5, 'S']], [[10, 'C'], [8, 'S'], [7, 'D']]
        pot_size = 0.72
        total_pot_including_bets = 1.44
        guy_to_right_bet_size = 0.72
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'orange'}
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: True}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 39.06944444444444
        my_SPR_before_any_betting = 39.06944444444444
        stack_tracker = {6: 28.13, 1: 10.9, 2: 4.83, 3: 6.74, 4: 13.05, 5: 2.46}
        SPR_of_table_not_including_me = {1: 15.13888888888889, 2: 6.708333333333334, 3: 9.361111111111112, 4: 18.125,
                                         5: 4.416666666666666, 6: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition