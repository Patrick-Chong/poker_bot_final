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
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, bet_tracker={}):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run6 6:01
    def test_detection_rec_scenario1(self):
        """
        How odd, in game it shoves, which it absolutely should not do.

        But running it here it folds.
        I've changed a few things since then, so maybe it is now correct.
        """
        my_position = 6
        num_list = [13, 13, 11, 8, 7, 5]
        suit_list = ['S', 'D', 'C', 'H', 'C', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'D'], [8, 'D'], [6, 'D'], [3, 'C']], [[14, 'S'], [13, 'C'], [11, 'H'], [4, 'S']]
        biggest_bet = 3.8000000000000007
        pot_size = 3.8
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: True, 3: True, 4: True, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 2
        my_SPR = 0.0
        my_SPR_before_any_betting = 0.0
        SPR_of_table_not_including_me = {6: 0.0, 1: 5.16, 2: 0.0, 3: 0.0, 4: 25.82, 5: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: True, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [6, 'D'], [3, 'C']], [[13, 'C'], [11, 'H'], [4, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run6 26:13
    def test_detection_rec_scenario2(self):
        """
        Making sure I am getting this in on the turn when my SPR is 1.3/1.4ish

        I BET on flop with nut straight closed with nut flush draw, and other flop I have nut wrap on rainbow flop.

        Board pairs on the turn I have nut flush, but other turn is rainbow still and I have nut wrap.
        SPR is about 1.3/1.4ish on the turn, so I should be getting it in.

        We are heads up from flop and I am in position, and it is checked to me on the turn.

        It is checking test_new_bot_run (atm). Should defo bet and get it in.

        CORRECTION: MY SPR IS 1.54;

        After some thought, code it like BET anything if it is checked to me. Regardless of SPR, and if SPR is big and there is
        a genuine 3-bet, then fold.
        If I am in position, checked to me -> BET
        """
        my_position = 6
        num_list = [14, 12, 11, 9, 7, 2]
        suit_list = ['D', 'C', 'D', 'S', 'H', 'H']
        big_blind = 0.4

        turn1, turn2 = [[13, 'C'], [10, 'H'], [8, 'S'], [5, 'D']], [[11, 'H'], [10, 'D'], [8, 'D'], [8, 'H']]
        biggest_bet = 0.0
        pot_size = 28.800000000000004
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.53
        my_SPR_before_any_betting = 1.53
        stack_tracker_start_of_street = {6: 44.0, 1: 0, 2: 0, 3: 0, 4: 110.6, 5: 0}
        stack_tracker_my_turn_on_turn = {6: 44.0, 1: 0, 2: 0, 3: 0, 4: 110.6, 5: 0}
        SPR_of_table_not_including_me = {6: 1.53, 1: 0.0, 2: 0.0, 3: 0.0, 4: 3.84, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [10, 'H'], [5, 'D']], [[11, 'H'], [10, 'D'], [8, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run6 28:45
    def test_detection_rec_scenario3(self):
        """
        Making sure that I BET.

        I think it does, I have nut straight one board, other one I have trips tcp with 4 overs, well it's 3 because one of them is
        paired in my hand.

        Yes, it is betting.

        Will check that it bets river too, harder one to bet, but it should.
        """
        my_position = 4
        num_list = [11, 10, 8, 7, 7, 5]
        suit_list = ['H', 'D', 'S', 'C', 'D', 'H']
        big_blind = 0.4

        turn1, turn2 = [[10, 'S'], [10, 'C'], [3, 'H'], [2, 'D']], [[14, 'S'], [6, 'C'], [5, 'C'], [4, 'H']]
        biggest_bet = 0.0
        pot_size = 13
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 4
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 0, 3: 0, 5: 3.5}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [10, 'C'], [2, 'D']], [[6, 'C'], [5, 'C'], [4, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run6 29:57
    def test_detection_rec_scenario4(self):
        """
        I have overhouse (nut overhouse) one turn and underhouse on the other turn.
        I should defo BET, and get it all in.

        Check here tha I am betting and getting it in vs. any raises or 3-bets.

        Very nice, yes it is betting and getting it in.
        """
        my_position = 3
        num_list = [13, 13, 11, 6, 6, 5]
        suit_list = ['S', 'C', 'D', 'S', 'D', 'S']
        big_blind = 0.4

        turn1, turn2 = [[13, 'D'], [5, 'C'], [3, 'H'], [3, 'D']], [[14, 'S'], [14, 'C'], [13, 'C'], [10, 'H']]
        biggest_bet = 0.0
        pot_size = 8.4
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 6
        my_SPR = 7
        my_SPR_before_any_betting = 7
        SPR_of_table_not_including_me = {6: 20, 1: 10, 2: 10, 4: 10, 5: 3.5}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: True, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [5, 'C'], [3, 'D']], [[14, 'S'], [14, 'C'], [10, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition