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


    # bot_run21_2_recent 8:18
    def test_detection_rec_scenario1(self):
        """
        I called a BET from short stack on the flop.
        Three of us in the pot; short stack in mid position.

        On the turn I have nut wrap nut flush draw one flop, other flop I have top two pair above ten K Q; and nut flush draw too.

        SPR between myself and other non-short stack is 3.5ish.

        I lead out and the guy jams.

        The contemplation here is if I should lead out.
        Initially I thought no, but after thinking about it, YES!

        I am never in horrible shape.
        And turns out I am right, I am drawing his ass out, he too has a draw, but I have a MUCH bigger one with the flush draw and wrap draw.

        I like the lead. ESPECIALLY SINCE THE GUY DIDN'T RAISE ON THE FLOP. ODDS OF HIM HAVING SET ARE LOWER.

        I interrupted it, see if it calls a three-bet, which is what happened in game.


        TODO: NOTE! what makes this scenario a bit different is that a short stack BET on the flop.
        I think it is worth checking this before betting.
        OR NAH JUST CODE OUT THE CURRENT SCENARIO AND BET, you are never in bad shape.

        You are DOMINATING someone who has a set on the board where you have nut wrap and nut flush draw.
        Coupled with the fact that having top two on the other board means you are blocking sets.
        SO if they have it, then it is just a cooler.

        CODING:
        - Nut flush draw nut wrap one board.
        - Other board nut flush draw, and top two above ten.

        Otherwise, CALL ANY BET? - I think so, I have too much equity, and again I won't be playing super deep stacked.
        """
        my_position = 2
        num_list = [13, 12, 10, 8, 3, 3]
        suit_list = ['S', 'S', 'C', 'C', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [12, 'H'], [7, 'S'], [2, 'S']], [[14, 'S'], [11, 'H'], [6, 'D'], [4, 'S']]
        biggest_bet = 0.168
        pot_size = 16.8
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: True, 5: False, 6: True, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 469.05
        my_SPR_before_any_betting = 4.69
        stack_tracker_start_of_street = {2: 78.8, 3: 15.4, 4: 0, 5: 54.2, 6: 0, 1: 0}
        stack_tracker_my_turn_on_turn = {2: 78.8, 3: 15.4, 4: 0, 5: 54.2, 6: 0, 1: 0}
        SPR_of_table_not_including_me = {3: 0.92, 4: 0.0, 5: 3.23, 6: 0.0, 1: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = BET

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [12, 'H'], [2, 'S']], [[14, 'S'], [11, 'H'], [4, 'S']], my_position, extra_information)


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

# bot_run21_2 26:44
    def test_bot_run_scenario2(self):
        """
        I am calling a turn bet I definitely should not be.

        Got it, I marked the wrong thing as closed on the flop, after changing it, it FOLDs now as expected.
        """
        my_position = 4
        num_list = [9, 8, 8, 6, 5, 2]
        suit_list = ['C', 'H', 'C', 'H', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 = [[12, 'D'], [11, 'H'], [7, 'C'], [5, 'D']], [[13, 'C'], [11, 'D'], [10, 'C'], [7, 'H']]
        biggest_bet = 2.4000000000000057
        pot_size = 2.4
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR = 33.5
        my_SPR_before_any_betting = 33.5
        SPR_of_table_not_including_me = {5: 14.54, 6: 1.83, 1: 8.75, 2: 44.25, 3: 4.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: True, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [11, 'H'], [5, 'D']], [[11, 'D'], [10, 'C'], [7, 'H']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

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

# bot_run21_2 29:13
    def test_bot_run_scenario3(self):
        """
        I intervened in the game, but want to check that I am calling it off or putting in the money myself
        given the stack sizes in this scenario.

        I have nut straight with above 10 flush draw one turn, other one I have open-ended straight draw on rainbow board,
        plus top pair, nothing completed.

        Yepp shared nuts on turn with 1.5 SPR btw myself and opp ==> BET
        """
        my_position = 2
        num_list = [13, 11, 11, 10, 5, 2]
        suit_list = ['S', 'S', 'D', 'C', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [12, 'H'], [9, 'D'], [4, 'C']], [[13, 'H'], [12, 'D'], [7, 'S'], [3, 'C']]
        biggest_bet = 0
        pot_size = 19.2
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 3.2
        my_SPR_before_any_betting = 3.2
        SPR_of_table_not_including_me = {5: 0.93, 6: 0, 1: 0, 3: 1.4, 4:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': 5, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [12, 'H'], [9, 'D']], [[13, 'H'], [12, 'D'], [7, 'S']],
                               my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2,
                                                                                                        extra_information,
                                                                                                        AMHOF)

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