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
                     pos_of_bettor_on_flop, bet_tracker):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # dr1_turn scenario1
    def test_detection_rec_scenario1(self):
        """
        It was checked around on flop, where I have 10 higher flush made.
        And trips on other board, on the flop, and on turn I turned second nut house
        with overhouse avail.

        I am first to act -> should BET out.

        If flush board wasn't completed I should bet out too.
        Or if I have anything rated on the non-paired board.
        And check call on the river, if I still have second nut house on the river.

        N.B. if odd straight completes on the river on the non-paired board, bet out?
        """
        my_position = 1
        num_list = [13, 12, 11, 7, 6, 2]
        suit_list = ['D', 'D', 'S', 'C', 'S', 'S']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'S']], [[8, 'C'], [6, 'D'], [2, 'H'], [2, 'D']]
        pot_size = 3
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 5.458333333333333
        my_SPR_before_any_betting = 5.458333333333333
        SPR_of_table_not_including_me = {6: 0, 1: 2.327777777777778, 2: 14.633333333333333, 3: 0.0,
                                         4: 243.05555555555554, 5: 0.0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1:False, 3:False, 5:False, 6:False, 2:False, 4:False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [9, 'S'], [5, 'S']], [[8, 'C'], [2, 'H'], [2, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario2 8:19
    def test_detection_rec_scenario2(self):
        """
        Continuation from the flop where I have house with overhouse avail one flop.

        Other flop I had higher than 10 flush draw that came in on the turn.
        And other turn I still have house with overhouse avail.

        Opp bets all in on turn I am last to act, only use two in pot.
        There was one guy inbetween us but he folded.

        Write out above, then consider if there is one more guy in the pot.

        In general if SPR is 1 on the turn it will go in with any house I believe.

        I call as expected. But also calling a 3-bet with our SPR's high? Not sure about this play.

        Right I've added that if my SPR and opp's SPR >= 10 and it has been 3-bet then fold.
        Anything less I think stacks too shallow.
        You have to consider river as well, odds are they are getting it in.
        """
        my_position = 5
        num_list = [14, 11, 11, 10, 9, 5]
        suit_list = ['S', 'H', 'D', 'S', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [10, 'C'], [9, 'D'], [9, 'C']], [[12, 'H'], [8, 'H'], [7, 'D'], [3, 'H']]
        pot_size = 25.2
        guy_to_right_bet_size = 25.2
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 3
        my_SPR_before_any_betting = 5.4
        SPR_of_table_not_including_me = {6: 0, 1: 1.1, 2: 0, 3: 0, 4: 0}
        am_i_in_position_to_bettor = True
        pos_of_bettor_on_flop = 1
        bet_tracker = {1:True, 3:False, 5:False, 6:False, 2:False, 4:False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'D'], [9, 'C']], [[12, 'H'], [7, 'D'], [3, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me, pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # dr1_turn scenario2 8:38
    def test_detection_rec_scenario3(self):
        """
        I am last to act, 4 players in pot (so full-ring play lets say).

        Was checked on flop, board paired lower card on turn, I have two overpairs to board paired card.

        Other turn I have nut straight CLOSED with flush redraw; two flushes on the board.

        Either:
        - I have nut straight with flush redraw OR it's a rainbow board OR on the other board I have two overpairs or a flush draw on board paired.
        Last to act -> BET

        #TODO: come back, not sure if I should add - 4 players in pot.
        """
        my_position = 4
        num_list = [13, 13, 11, 11, 11, 9]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[10, 'H'], [8, 'D'], [7, 'D'], [4, 'H']], [[12, 'C'], [10, 'D'], [10, 'S'], [6, 'D']]
        pot_size = 11.4
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 15
        my_SPR_before_any_betting = 15
        SPR_of_table_not_including_me = {6: 0, 1: 6.5, 2: 9, 3: 9, 5: 0}
        am_i_in_position_to_bettor = False
        pos_of_bettor_on_flop = None
        bet_tracker = {1: False, 3: False, 5: False, 6: False, 2: False, 4: False}
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'D'], [4, 'H']], [[12, 'C'], [10, 'D'], [6, 'D']],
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
                                                                       pos_of_bettor_on_flop, bet_tracker)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition