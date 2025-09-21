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

    # scenario1 19:43
    def test_new_bot_run_scenario1(self):
        """
        I hit straight flush draw on turn but still checking.

        Issues with straight flush draw detection on turn, where it was only considering 3 nums that are in a rows
        but if you look at this scenario we are interested in the first second and fourth num.
        """
        my_position = 4
        num_list = [11, 10, 8, 6, 5, 3]
        suit_list = ['D', 'D', 'D', 'C', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[12, 'C'], [12, 'S'], [8, 'H'], [5, 'D']], [[13, 'D'], [12, 'D'], [11, 'H'], [9, 'D']]
        pot_size = 5.0
        total_pot_incl_bets = 5.0
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 5.08
        SPR_of_table_not_including_me = {1: 7.8, 2: 4.47, 3: 6.83, 4: 0.0, 5: 7.3}
        stack_tracker_start_of_street = {6: 25.4, 1: 39.0, 2: 22.33, 3: 34.15, 4: 0, 5: 36.52}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [12, 'S'], [5, 'D']], [[12, 'D'], [11, 'H'], [9, 'D']], my_position, extra_information)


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

# scenario1 27:52
    def test_new_bot_run_scenario2(self):
        """
        Checked around on flop full-ring, where I have middle set on a draw heavy flop.
        Other flop paired (bcp) I have nothing.

        On the turn, I still have middle set nothing completed, and on other board
        I have trips tcp with 4 overcards.

        I should 100% BET. It is checked to me; I should even get it in!
        """
        my_position = 4
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['S', 'H', 'D', 'C', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[14, 'C'], [8, 'C'], [7, 'D'], [3, 'H']], [[4, 'D'], [4, 'C'], [3, 'C'], [3, 'D']]
        pot_size = 4.2
        total_pot_incl_bets = 4.2
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 6.6
        SPR_of_table_not_including_me = {5: 17.65, 6: 6.99, 1: 18.26, 2: 9.2, 3: 5.45}
        stack_tracker_start_of_street = {4: 27.7, 5: 74.11, 6: 29.34, 1: 76.68, 2: 38.63, 3: 22.87}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [8, 'C'], [7, 'D']], [[4, 'D'], [3, 'C'], [3, 'D']], my_position, extra_information)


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

    # scenario3 35:48
    def test_new_bot_run_scenario3(self):
        """
        I was aggressor on the flop with flop set Q's, top pair with top pair on other board.

        On turn I have second top set, as a King hit, nothing completed.
        On other turn bottom card paired and I have nut house with overhouse avail.

        SPR is < 1.5. I should 1000% bet but it is checking.

        I should be willing to get it in for sure no matter what.
        """
        my_position = 3
        num_list = [14, 12, 12, 10, 7, 5]
        suit_list = ['C', 'H', 'C', 'S', 'H', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [12, 'D'], [8, 'H'], [3, 'S']], [[10, 'H'], [6, 'C'], [5, 'D'], [5, 'C']]
        pot_size = 16.2
        total_pot_incl_bets = 16.2
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: True, 6: False, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.34
        SPR_of_table_not_including_me = {4: 0.0, 5: 0.0, 6: 4.65, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 21.7, 4: 0, 5: 0, 6: 75.35, 1: 0, 2: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [8, 'H'], [3, 'S']], [[10, 'H'], [6, 'C'], [5, 'D']], my_position, extra_information)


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

    # scenario4 41:56
    def test_new_bot_run_scenario4(self):
        """
        SEMI-BLUFFish.

        Checked on flop, full ring I am OOP.

        I have trips tcp with 4 overcards on flop and turn.

        Other turn I have nothing, but non-top card paired on the turn that wasn't paired on the flop.
        Checked to me, I should BET and fold to any raise.

        CODEWISE:
        - Checked on flop, I have trips tcp with 4 overcards on flop and turn.
        - other board paired on turn wasn't paired on flop; let's say non-tcp.
        - Checked to me on flop and turn and no one bet -> BET.

        - The important thing is that nothing changed on the board that was paired on flop
        where I have 4 or more overs.
        Because if a higher non-paired card hit, someone may have a house!
        So check that it is lower or the same as the non-paired card on flop.

        This play is more towards semi-bluffing
        """
        my_position = 3
        num_list = [14, 12, 12, 10, 7, 5]
        suit_list = ['C', 'H', 'C', 'S', 'H', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [12, 'D'], [8, 'H'], [3, 'S']], [[10, 'H'], [6, 'C'], [5, 'D'], [5, 'C']]
        pot_size = 16.2
        total_pot_incl_bets = 16.2
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: True, 5: True, 6: False, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.34
        SPR_of_table_not_including_me = {4: 0.0, 5: 0.0, 6: 4.65, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 21.7, 4: 0, 5: 0, 6: 75.35, 1: 0, 2: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [8, 'H'], [3, 'S']], [[10, 'H'], [6, 'C'], [5, 'D']], my_position, extra_information)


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

# scenario4 59:56
    def test_new_bot_run_scenario5(self):
        """
        I am not in pot, but it is heads up from flop to turn, and very instructive.
        Play and SPR wise, I want to make sure this is covered.

        You are playing as though you are n3nrkru

        IT IS HEADS UP and you are in position, someone OOP to you BET on the flop and you called.

        On the flop two closed straights completed, one with flush draw.
        The flush draw completed on the turn, and the aggressor on the flop checked.

        SPR is 2 for both players, thereabouts; checked to you, you should 100% BET.

        I don't know either of their hands, but you can make it up; say you has straight on
        the board where flush completed; it doesn't really matter, you will bet regardless of
        your hand! - this is purely based on how OPP played.

        N.B. It is important that straight is still complete on other turn, because it makes
        things more definite. e.g. if it paired and opp has trips, he may continue.
        My AIM of betting here is to get him to fold.
        """
        my_position = 3
        num_list = [14, 6, 6, 5, 5, 2]
        suit_list = ['C', 'C', 'C', 'C', 'C', 'C']
        big_blind = 0.2

        turn1, turn2 = [[8, 'S'], [4, 'H'], [3, 'S'], [2, 'S']], [[9, 'C'], [7, 'S'], [6, 'H'], [4, 'C']]
        pot_size = 15.6
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2
        SPR_of_table_not_including_me = {4: 0.0, 5: 0.0, 6: 4.65, 1: 0.0, 2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[4, 'H'], [3, 'S'], [2, 'S']], [[9, 'C'], [7, 'S'], [6, 'H']], my_position, extra_information)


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
