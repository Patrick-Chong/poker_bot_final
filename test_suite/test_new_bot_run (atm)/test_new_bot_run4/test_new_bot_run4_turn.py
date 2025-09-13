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
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 00:50
    def test_detection_rec_scenario1(self):
        """
        In game I folded manually, but let's see what bot does.

        Checked on flop, turned nut straight (closed), it is full ring.
        Other turn I have two pair with top pair, and I am in position to bettor, and there
        are players who called inbetween.

        I can't see the river, but I should be CALLING at the ver least, if not raising.

        N.B.: The main reason I think I should raise with the two pair with top pair is that
        on the flop it was checked.

        It is folding....

        Get it to calling, but not raising. Initially I had it as raising, but don't think it's great unless I have a set or
        something stronger.
        """
        my_position = 4
        num_list = [14, 13, 12, 9, 6, 4]
        suit_list = ['C', 'H', 'C', 'S', 'H', 'D']
        big_blind = 0.1

        turn1, turn2 = [[8, 'H'], [7, 'S'], [5, 'C'], [3, 'S']], [[9, 'D'], [8, 'C'], [4, 'S'], [2, 'D']]
        biggest_bet = 0.9
        pot_size = 0.9
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR = 20
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {3: 23.17, 5: 4.88, 6: 26.88, 1: 52.33, 2: 24.83}
        chips_detection = {1: True, 2: True, 3: True, 4: False, 5: False, 6: False}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}
        chips_detection = {5: False, 2: True, 1: False, 4: False, 6: True}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [5, 'C'], [3, 'S']], [[9, 'D'], [8, 'C'], [4, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # scenario1 06:59
    def test_detection_rec_scenario2(self):
        """
        Nothing to do but worth considering, as I'd play different in real life.
        But I don't hate the bot play.

        Checked on the flop, full ring.

        On turn I turned baby flush (8 high A K Q 10 flush cards all on turns).
        I am second last to act (IP), and other turn not completed; I have nut straight draw/second nut wrap
        with two pair.

        I think I should defo BET, and fold to a raise. Because I am IP.
        That is how I would play it in real life.

        You may think someone with higher flush would easily call, but not necessarily,
        unless they have the nut flush, if they have a smaller flush and nothing on the other board
        it is not an easy call to make.

        Codewise:
        - code out certain number of flush cards on the board; say 4 in total.
        Last bit may not be necessary.
        Other turn say nothing completed, and I have two pair with open-ended straight or second nut wrap, and any two pair.
        """
        my_position = 5
        num_list = [12, 10, 9, 8, 6, 5]
        suit_list = ['D', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.1

        turn1, turn2 = [[14, 'H'], [12, 'S'], [8, 'H'], [7, 'D']], [[14, 'S'], [13, 'S'], [10, 'S'], [7, 'C']]
        pot_size = 2.7
        total_pot_incl_bets = 2.7
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 6
        my_SPR_before_any_betting = 9.93
        SPR_of_table_not_including_me = {6: 4.91, 1: 9.97, 2: 9.31, 3: 7.21, 4: 8.97}
        stack_tracker_start_of_street = {5: 26.8, 6: 13.27, 1: 26.93, 2: 25.15, 3: 19.46, 4: 24.21}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [8, 'H'], [7, 'D']], [[13, 'S'], [10, 'S'], [7, 'C']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario1 21:37
    def test_detection_rec_scenario3(self):
        """
        Checked on flop and turn to me, full ring, I am second last to act (IP).

        I have top pair of kings, where there is a king on both flops and turns.
        I had top two pair on the flop (argument for betting there, but I checked).
        On the turn I have two pair with top pair on that board.

        Other turn I have top pair with another pair, and a weird straight completed.

        I should 100% BET.
        My 2 pair is very likely good on the non-completed board, and even on the completed board, odds are no one has it.
        And if raised I can decide what to do then.

        Codewise:
        - Two pair with top pair on both boards, and both top pairs are the same;
        - One board not completed, other board straight completed.
        - Checked on the flop and turn and I am IP.
        - BET.
        (N.B. no need to check SPR, because if checked on flop and turn pot can only be so big).


        N.B. I am removing nullification of two pair with top pair and two pairs; so need to check that it makes sense
        in other places, i.e. that I am checking that nothing completed.
        """
        my_position = 4
        num_list = [13, 12, 9, 6, 5, 3]
        suit_list = ['H', 'C', 'H', 'D', 'C', 'H']
        big_blind = 0.1

        turn1, turn2 = [[13, 'S'], [8, 'D'], [6, 'H'], [4, 'S']], [[13, 'D'], [10, 'H'], [5, 'H'], [2, 'D']]
        pot_size = 2.0
        total_pot_incl_bets = 2.0
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: False, 1: False, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12.11
        SPR_of_table_not_including_me = {5: 0.0, 6: 16.84, 1: 12.2, 2: 6.83, 3: 17.65}
        stack_tracker_start_of_street = {4: 24.21, 5: 0, 6: 33.67, 1: 24.4, 2: 13.65, 3: 35.3}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [8, 'D'], [4, 'S']], [[13, 'D'], [5, 'H'], [2, 'D']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario1 25:36
    def test_detection_rec_scenario4(self):
        """
        Heads up. I am OOP.

        Checked on the flop where straight completed one flop and nothing completed other flop.

        I hit trips on flop where nothing had completed on the turn.
        And nothing changed on other board where straight compelted on the flop.

        I want to check that i am BETTING.

        It is betting atm, changing it.
        """
        my_position = 5
        num_list = [13, 11, 10, 9, 8, 2]
        suit_list = ['D', 'S', 'D', 'D', 'D', 'H']
        big_blind = 2

        turn1, turn2 = [[14, 'S'], [9, 'C'], [3, 'D'], [2, 'D']], [[12, 'H'], [8, 'C'], [8, 'H'], [3, 'C']]
        pot_size = 8
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 30
        SPR_of_table_not_including_me = {6: 15, 1: 0, 2: 0, 3: 0, 4: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [3, 'D'], [2, 'D']], [[12, 'H'], [8, 'H'], [3, 'C']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list, turn1,
                                                                                                      turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition