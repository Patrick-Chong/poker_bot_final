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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run63, 00:53
    def test_bot_run_scenario1(self):
        """
        I checked on the flop, which is okay because I am not in position, and
        although I have nut straight on one flop, I didn't have anything on the other.
        But on the turn I should not fold to a BET.

        Now that I have nut straight on one turn and other turn I have non-nut straight
        draw on straight completed flop and a flush draw.

        Way to code it is that if I am aggressor on flop or checked on flop.
        And i have nut straight on both flop and turn, and on turn other
        board I have ANYTHING, then I should call at the very least!

        I should have raised - I should raise actually.
        """
        my_position = 4
        num_list = [11, 10, 10, 7, 5, 4]
        suit_list = ['H', 'H', 'C', 'S', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'H'], [11, 'S'], [9, 'H'], [2, 'D']], [[14, 'D'], [13, 'D'], [12, 'S'], [7, 'H']]
        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey'}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR = 22.872222222222224
        my_SPR_before_any_betting = 22.872222222222224
        SPR_of_table_not_including_me = {4: 22.872222222222224, 5: 10.944444444444445, 6: 20.394444444444446, 1: 16.05,
                                         2: 8.216666666666667, 3: 24.63888888888889}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [11, 'S'], [2, 'D']], [[14, 'D'], [13, 'D'], [12, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # bot_run63, 06:51
    def test_bot_run_scenario2(self):
        """
        I should fold after opp raised but it called.

        It did detect a 3-bet, the issue is that it also detected;

        I called or bet, and a small raise was detected so I am treating it as a calland calling it myself,
        bet_amount calculated is 35.0

        Need TO CHECK HOW THIS IS CALCULATED, ORRR
        DEFAULT THAT IF I BET AND ANOTHER ORANGE ON THE BOARD IT HAS BEEN 3-BET.

        Because if I bet it will NEVER be a MIN-BET so I know any ornage
        ahead of me will 99% be a real raise. 

        """
        my_position = 4
        num_list = [13, 13, 12, 8, 7, 3]
        suit_list = ['S', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'S'], [11, 'S'], [7, 'H'], [3, 'D']], [[11, 'D'], [9, 'D'], [5, 'H'], [4, 'D']]
        pot_size = 8.75
        total_pot_including_bets = 8.75
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 0.0
        my_SPR_before_any_betting = 0.0
        SPR_of_table_not_including_me = {4: 0.0, 5: 6.498285714285714, 6: 0.0, 1: 7.448, 2: 0.0, 3: 0.9028571428571429}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}

        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [11, 'S'], [7, 'H']], [[9, 'D'], [5, 'H'], [4, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition