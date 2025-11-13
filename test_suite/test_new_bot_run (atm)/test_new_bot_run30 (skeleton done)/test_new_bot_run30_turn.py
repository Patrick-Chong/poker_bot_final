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

    # scenario1 00:56
    def test_new_bot_run_scenario1(self):
        """
        Consider checking? I would in real life, esp with guys ahead of me and others being aggressor on
        flop. I like a check raise.

        If hit top boat on turn and I wasn't flop bettor, and they are ahead of me,
        and other turn not completed; or not board pair or flush completed,
        Check to bettor, or go for check_raise**

        The SPR isn't enough to check raise in this case, but check that I am check raising
        in the analysis.

        YES check raise it being run through.
        In this case it is not doing it because SPR < 4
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

# scenario2 04:47
    def test_new_bot_run_scenario2(self):
        """
        TODO: change below.

        NOTHING TO DO - NOTE THE BLUFF/SEMI-BLUFF FROM THE GUY; WHETHER HE HAS IT OR NOT
        IT IS A GOOD BET. In that he is doing it in position.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario3 14:07
    def test_new_bot_run_scenario3(self):
        """
        TODO: add below scenario
        Should be betting this, I intervened manually to bet as it wa checking.

        Codewise;
        - second nut house tcp
        - checked around on the flop
        BET, if I have anything rated/weak on other turn.

        - if I am IP, then BET even if nothing rated on other turn.
        """
        my_position = 3
        num_list = [14, 12, 10, 7, 4, 2]
        suit_list = ['S', 'D', 'D', 'S', 'H', 'S']
        big_blind = 0.6

        turn1, turn2 = [[12, 'S'], [12, 'H'], [9, 'H'], [2, 'C']], [[10, 'S'], [9, 'S'], [8, 'C'], [5, 'C']]
        pot_size = 8.4
        total_pot_incl_bets = 8.4
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 0
        my_SPR_before_any_betting = 6.89
        SPR_of_table_not_including_me = {4: 4.03, 5: 0.0, 6: 7.98, 1: 0.0, 2: 7.37}
        stack_tracker_start_of_street = {3: 57.9, 4: 33.83, 5: 0, 6: 67.04, 1: 0, 2: 61.93}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 8.4,
                             'total_pot_incl_bets_on_flop': 8.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 8.4,
                             'total_pot_incl_bets_on_turn': 8.4}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario4 17:05
    def test_new_bot_run_scenario4(self):
        """
        TODO: change below.

        Note if flush didn't come in on second turn, should I call?
        I think so, what is the guy repping, quads??

        If say the jacks, top card paired.

        I would say if SPR >= 3 I would call, esp heads up.
        But even multi-way, more equity.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario5 22:04
    def test_new_bot_run_scenario5(self):
        """
        TODO: change below.

        It is raising, I much prefer a call unless I have TOP set.
        If I am dead on other turn since it is completed.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario6 23:19
    def test_new_bot_run_scenario6(self):
        """
        TODO: change below. CONSIDER ADDING, BUT LOOK ON RIVER.
            YOU ARE NOT IN GREAT SHAPE AT ALL!
            SO MAYBE DON'T ADD :)
            GOES TO SHOW ONLY PLAYING NUTTED MADE HANDS ON TURN!!!

        Not the easiest to code, but if A2345 straight
        completed not likely someone has it but could do.
        And I have top two pair with high flush draw.

        And nothing completed on other turn and I have two decent pairs

        And crucially, it was checked on flop;
        and I am IP to bettor on turn, I would call once.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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

# scenario7 24:27
    def test_new_bot_run_scenario7(self):
        """
        TODO: change below.

        After checked on flop I would for sure bet this on turn.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario8 46:54
    def test_new_bot_run_scenario8(self):
        """
        TODO: change below.

        Interesting spot here after min-bet on flop!
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario9 57:46
    def test_new_bot_run_scenario9(self):
        """
        TODO: change below.

        CRUCIAL SPOT HERE.

        ADD THIS SCENARIO AND REASONING.

        Note the power of two pair.
        WHen 4 of the straight nuts are blocked short-handed.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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



# scenario10 1:14:39
    def test_new_bot_run_scenario10(self):
        """
        TODO: change below.

        One to add to special turn plays?
        The bet is > 30% pot which is why it is a real bet.

        See how it plays out, I 100% should call this.
        After it was checked on flop.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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


# scenario111:16:25
    def test_new_bot_run_scenario11(self):
        """
        TODO: change below.

        Check that I am just calling on the turn if SPR is in range of 4;
        not worth getting it in when I could be dead on other turn
        or likely am.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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