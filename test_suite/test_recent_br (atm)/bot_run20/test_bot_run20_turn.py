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

    # bot_run20_recent 7:43
    def test_detection_rec_scenario1(self):
        """
        Continuation from flop scenario1, where I had 'top' set one flop and other flop
        I had inside straight draw to to the nut straight and nut flush draw.

        On the turn, nothing changes on the flop where I had inside straight draw and nut flush draw.
        Other turn, a straight completed, though it is not obvious.
        (A Q 2 on flop, and J on turn).

        Heads up, SPR >= 3, I like a BET. And then fold to a shove/raise.
        My equity isn't that great anyway, and I prefer representing rather than being passive,
        Opponent DOES NOT have straight on the first flop, or very unlikely given how it played and
        I am blocking two of the straight cards and the third one is on other flop.

        CODING:
        - I was aggressor on flop.
        - Head up on turn and SPR >= 2?, for BOTH myself and opp.
        - I have nut flush draw + inside straight draw (and am blocking two of the straight cards).
        - Other turn, some straight completed, but I have top set.

        BET, to see where you are more than anything else.
        Unless opp hit the straight on the other turn, they are folding. Simple.
        """

        my_position = 1
        num_list = [14, 12, 12, 10, 9, 6]
        suit_list = ['C', 'S', 'C', 'S', 'S', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [10, 'H'], [9, 'C'], [7, 'H']], [[14, 'D'], [12, 'H'], [11, 'D'], [2, 'S']]
        biggest_bet = 0.0
        pot_size = 2.0
        is_pot_size_same_as_total_pot_size = True
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 20.45
        my_SPR_before_any_betting = 20.45
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 687.0, 5: 21.3, 6: 5.25}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL

        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [10, 'H'], [9, 'C']], [[14, 'D'], [12, 'H'], [2, 'S']],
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
