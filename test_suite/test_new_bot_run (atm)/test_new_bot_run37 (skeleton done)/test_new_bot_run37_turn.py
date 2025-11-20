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
                     pos_of_bettor_on_flop, chips_detection, short_stack_all_in_bet):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection,
                                                                                short_stack_all_in_bet)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 10:34
    def test_new_bot_run_scenario1(self):
        """
        TODO: change below

        Follow on from flop scenario2, since other board did not completed, AND
        I have something on other board, should 100% bet, simply other board not completed
        is enough to BET. I am OOP here heads up;
        should code it as a follow on from the flop where I already had trips non-shared.
        ANd I was aggressor.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # scenario2 22:25
    def test_new_bot_run_scenario2(self):
        """
        TODO: change below

        I bet manually here, check that bot is also betting here, I love a semi-bluff
        given SPR and I was aggressor on flop.

        The scary thing is that one board is completed, and other board is extremely draw heavy
        (double flush draw). ANd I am IP to other guy.
        And I am blocking the board that is ALREADY completed.
        Can you imagine how hard it would be for him to continue? Knowing he could likely be drawing dead?
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # scenario3 38:10
    def test_new_bot_run_scenario3(self):
        """
        TODO: change below

        After it is checked on the flop, I like a bet here, think about if I was first to act,
        I still think betting is good as a semi-bluff.
        Good players will call is all.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario3 39:53
    def test_new_bot_run_scenario4(self):
        """
        TODO: change below

        On the turn, continuation from flop scenario 8;
        check that I am BETTING this and getting it in if possible.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario5 41:13
    def test_new_bot_run_scenario5(self):
        """
        TODO: change below

        I like a hold here, think about what hands you would have raised if you were in his position.
        And what hands I will get it in with.

        A 5 6 I think I get it in? (I think).

        Of course if I had A A or Q Q WITH THE FLUSH DRAW i WOULD GET IT IN.
        That hand dominates a lo.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario6 1:17:24
    def test_new_bot_run_scenario6(self):
        """
        TODO: change below

        I like a raise here, look at what he has on the river.
        He would have folded. Especially if I don't have much on the other turn.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario7 1:28:16
    def test_new_bot_run_scenario7(self):
        """
        TODO: change below

        Love this bluff, but I bluffed manually.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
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
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition