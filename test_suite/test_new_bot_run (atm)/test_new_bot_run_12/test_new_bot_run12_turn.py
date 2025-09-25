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

    # scenario1 1:52
    def test_new_bot_run_scenario1(self):
        """
        Was checked on the flop, and checked on the turn; 6 players in pot and I am third last to act;
        I have nut straight that completed on the turn, and second nut flush draw.

        Other board nut much, inside straight draw to the nuts, but nothing completed on that boards.

        In my notes while bot was running I considered 6 ways third last to act that I am IP.
        But after some thought I think against this; instead can code out the specific scenario.

        I do bet this IP (i.e. if I was second last to act in full-ring game).

        ADDING:
        - On the turn if it was checked on the flop and I am third last to act in a full-ring 6 player
        game, then can consider this IP.
        """
        my_position = 4
        num_list = [13, 10, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'H', 'S', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[11, 'C'], [10, 'D'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C'], [5, 'D']]
        pot_size = 1.8
        total_pot_incl_bets = 1.8
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 16.5
        SPR_of_table_not_including_me = {5: 21.83, 6: 19.08, 1: 34.3, 2: 15.76, 3: 33.72}
        stack_tracker_start_of_street = {4: 29.7, 5: 39.3, 6: 34.35, 1: 61.74, 2: 28.37, 3: 60.7}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'C'], [7, 'H'], [2, 'C']], [[12, 'S'], [10, 'S'], [6, 'C']], my_position, extra_information)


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

# scenario2 4:56
    def test_new_bot_run_scenario2(self):
        """
        Checked on the flop (it was min bet actually).

        We are three ways on the turn and I am second last to act (IP).

        I have Top two pair with second nut flush draw, on a two-toned board.

        Other board is not complete and I have any two pair.
        It is a two-toned board too, and I have neither draws; but big draws are scary to those OOP!
        Which is the reasoning for me betting.
        Especially since it was checked on flop.

        I think I should BET IP.

        Worth adding that we are short-handed (3ways at most, if more players more likely someone
        is lying in the weeds with a monster).

        V IMPORTANTLY:
        - The two toned where I have top two pair, it is 'stronger' because the top card is above 10 (Q in this case)
        and the second card is more than 4 away (i.e. no wrap between first two cards);
        it is a 7 the second highest num.

        i.e. A K J 10 9 8 are mostly 'safe' cards that are unlikely to complete the straight
        10 might complete the 6 7 straight actually, but you get what I mean. It is stronger in a way
        since someone with the nut flush draw has ACE X X X X


        CODEWISE:
        - I am adding the above into fill_my_hand_on_turn
        """
        my_position = 2
        num_list = [13, 12, 10, 7, 6, 2]
        suit_list = ['D', 'H', 'H', 'S', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[12, 'S'], [7, 'D'], [6, 'H'], [2, 'D']], [[14, 'C'], [8, 'D'], [7, 'C'], [2, 'H']]
        pot_size = 2.1
        total_pot_incl_bets = 2.1
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 14.05
        SPR_of_table_not_including_me = {3: 0.0, 4: 23.45, 5: 0.0, 6: 0.0, 1: 35.64}
        stack_tracker_start_of_street = {2: 29.5, 3: 0, 4: 49.24, 5: 0, 6: 0, 1: 74.85}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [7, 'D'], [2, 'D']], [[14, 'C'], [8, 'D'], [7, 'C']], my_position, extra_information)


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


# scenario3 20:43
    def test_new_bot_run_scenario3(self):
        """
        Twice I've hit similar to this scenario in this session.

        Where we are short-handed (in this case 2 players but in other case 3 players) and I
        am last to act, checked on the flop and turn to me; I have two pair with top pair on
        one of the turns, and other turn is completed where i have nothing, flush draw completed
        on the turn in this case, and in other case board paired on the turn.

        It is important that it wasn't completed on flop but the turn.
        As you can more credibly rep it.

        The other scenario was at time 16:22; adding another scenario below this to make it clear.

        Interesting, it is betting it; in the bot it errored out because of a different reason; timing out don't worry about that.
        """
        my_position = 6
        num_list = [13, 10, 9, 5, 3, 2]
        suit_list = ['D', 'C', 'C', 'H', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 = [[13, 'H'], [11, 'D'], [7, 'C'], [3, 'C']], [[14, 'S'], [9, 'S'], [8, 'H'], [5, 'S']]
        pot_size = 1
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 34.37
        SPR_of_table_not_including_me = {3: 57, 4: 0, 5: 0.0, 6: 0.0, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list,  [[13, 'H'], [11, 'D'], [7, 'C']], [[9, 'S'], [8, 'H'], [5, 'S']], my_position, extra_information)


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


    # scenario4 16:22
    def test_new_bot_run_scenario4(self):
        """
        See comments of above scenario 3
        """
        my_position = 6
        num_list = [13, 12, 9, 6, 5, 2]
        suit_list = ['D', 'S', 'S', 'H', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'H'], [11, 'S'], [11, 'C'], [8, 'H']], [[12, 'D'], [8, 'S'], [3, 'H'], [2, 'H']]
        pot_size = 1.05
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 34.16
        SPR_of_table_not_including_me = {1: 0.0, 2: 48.53, 3: 52.89, 4: 0.0, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'BET'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list,  [[14, 'H'], [11, 'S'], [8, 'H']], [[12, 'D'], [8, 'S'], [3, 'H']], my_position, extra_information)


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


    # scenario4 49:36
    def test_new_bot_run_scenario5(self):
        """
        If I have trips low card paired and in position and it was checked on the flop and on the turn to me.
        And I have something rated on the other turn or two pair with top pair.

        AND on the board paired card the non-paired card is an ACE or KING.

        Then BET as SEMI-BLUFF, can even be full ring.

        N.B. in this scenario I don't have two pair with top pair so I'm adjusting it so that I do.
        """
        my_position = 5
        num_list = [13, 13, 12, 9, 5, 2]
        suit_list = ['S', 'H', 'S', 'D', 'D', 'H']
        big_blind = 1.0

        turn1, turn2 = [[14, 'D'], [10, 'C'], [5, 'C'], [5, 'H']], [[12, 'D'], [10, 'H'], [6, 'S'], [2, 'C']]

        pot_size = 15.0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.17
        SPR_of_table_not_including_me = {6: 22.22, 1: 14.77, 2: 24.0, 3: 11.81, 4: 5.57}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5}
        # action_on_flop = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list,  [[10, 'C'], [5, 'C'], [5, 'H']], [[12, 'D'], [10, 'H'], [6, 'S']], my_position, extra_information)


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