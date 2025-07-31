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

    # bot_run7 4:12
    def test_detection_rec_scenario1(self):
        """
        Continuation from flop scenario3, making sure that I BET on the turn.

        I still ahve top set one turn and other I still have top two pair and nothing completed on either flops;
        I was aggressor on the flop, but doesn't matter if I was aggressor should bet in ALL scenarios.

        Yepp, it is getting it in in all scenarios even if SPR is high and it has been 3-bet.
        """
        my_position = 3
        num_list = [14, 13, 13, 10, 9, 9]
        suit_list = ['C', 'C', 'D', 'D', 'H', 'D']
        big_blind = 0.6

        turn1, turn2 = [[10, 'C'], [9, 'S'], [4, 'H'], [2, 'D']], [[13, 'S'], [10, 'H'], [7, 'D'], [3, 'H']]
        biggest_bet = 0
        pot_size = 34.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 1.6
        my_SPR_before_any_betting = 40
        SPR_of_table_not_including_me = {1: 5.16, 2: 5, 6: 1.4, 4: 0, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}

        bet_tracker = {5: False, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'S'], [4, 'H']], [[13, 'S'], [10, 'H'], [7, 'D']], my_position, extra_information)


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

# bot_run7 11:55
    def test_detection_rec_scenario2(self):
        """
        SEMI-BLUFF spot, I hit the nut (closed) straight on one turn where nothing completed on flop.
        CRUCIALLY I have two of the cards that make the straight, i.e. J J 9 in my hand, which makes the straight,
        so the JJ is what I am referring to.

        Other turn the flop completed (I do not hav flush).

        It was checked on the flop; I am NOT in position, in ANY position it is worth a BET.
        FOLD to a raise.

        N.B. pot cannot be huge, because it was checked on the flop and we are playing bomb pot.
        """
        my_position = 2
        num_list = [11, 11, 9, 4, 3, 3]
        suit_list = ['S', 'C', 'S', 'S', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[12, 'S'], [10, 'C'], [8, 'D'], [7, 'C']], [[14, 'D'], [9, 'D'], [5, 'H'], [4, 'D']]
        biggest_bet = 0.0
        pot_size = 4.8
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 18.08
        my_SPR_before_any_betting = 18.08
        stack_tracker_start_of_street = {2: 86.8, 3: 60.4, 4: 62.1, 5: 0, 6: 0, 1: 126.5}
        stack_tracker_my_turn_on_turn = {2: 86.8, 3: 60.4, 4: 62.1, 5: 0, 6: 0, 1: 126.5}
        SPR_of_table_not_including_me = {2: 18.08, 3: 12.58, 4: 12.94, 5: 0.0, 6: 0.0, 1: 26.35}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        bet_tracker = {5: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [10, 'C'], [7, 'C']], [[14, 'D'], [9, 'D'], [5, 'H']], my_position, extra_information)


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

# bot_run7 19:22
    def test_detection_rec_scenario3(self):
        """
        Important one where I folded when I shout NOT HAVE.

        I was aggressor on flop with top set one flop and nut wrap AKQJ10 other flop.
        I am OOP.

        On turn the flush completed where I have top set.
        And other turn I have nut wrap still with nut flush draw.

        highest_spr_of_opponents was <= 1.5.

        Someone bet and I fold. WRONG! - I should BET out or at the very least call, I have the equity for sure.
        """
        my_position = 1
        num_list = [14, 12, 10, 10, 8, 5]
        suit_list = ['C', 'D', 'S', 'C', 'S', 'C']
        big_blind = 0.6

        turn1, turn2 = [[13, 'H'], [11, 'C'], [6, 'S'], [4, 'C']], [[10, 'H'], [9, 'H'], [5, 'D'], [3, 'H']]
        biggest_bet = 36.0
        pot_size = 36.0
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 1.96
        my_SPR_before_any_betting = 1.96
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.78, 4: 0.0, 5: 1.39, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 5,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        bet_tracker = {5: True, 4: False, 2: False, 3: False, 6: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [11, 'C'], [6, 'S']], [[10, 'H'], [9, 'H'], [5, 'D']], my_position, extra_information)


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