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

    # bot_run82 scenario1
    def test_bot_run_scenario1(self):
        """
        I was semi bluffing if in position and flush made one turn and
        other i have made hand but pot dominated.
        I've removed this now.

        Hmm it's still betting because top two is strong_backup_hand, and I have as a combi.
        It's not a bad play actually.
        """
        my_position = 5
        num_list = [14, 13, 10, 9, 9, 6]
        suit_list = ['S', 'D', 'S', 'S', 'H', 'H']
        big_blind = 0.2

        turn1, turn2 = [[11, 'D'], [8, 'C'], [5, 'C'], [2, 'C']], [[13, 'C'], [10, 'D'], [8, 'D'], [2, 'H']]
        pot_size = 1.0
        total_pot_including_bets = 1.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'grey', 2: 'blue', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: True, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 5
        my_SPR = 39.83
        my_SPR_before_any_betting = 39.83
        stack_tracker = {5: 39.83, 6: 0.37, 1: 0, 2: 3.95, 3: 10.27, 4: 70.24}
        SPR_of_table_not_including_me = {5: 0, 6: 0.37, 1: 0.0, 2: 3.95, 3: 10.27, 4: 70.24}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [8, 'C'], [5, 'C']], [[13, 'C'], [10, 'D'], [2, 'H']], my_position, extra_information)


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

# bot_run82 scenario2 9:51
    def test_bot_run_scenario2(self):
        """
        it thinks it is SEMI-bluffing. I do have equity, and I would play it exactly as is.
        But if SPR was higher I would not.

        But the bot still bets.

        I THINK WHAT IS MISSING FROM SEMI-BLUFFING IS THAT ON THE PREVIOUS STREET
        I NEED TO HAVE BEEN THE AGGRESSOR OR NO AGGRESSOR.
        OR
        I NEED TO BE LAST TO ACT, in this case I am second last.

        Actually leave it, I think this is okay.

        BUT IF I HAD A MONSTER DRAW ON THE TURN WOULD I DO THE SAME BEING DEAD POTENTIALLY
        ON OTHER TURN?
        If monster draw and SPR was more than 1, I would change it to check call - otherwise BET is fine.

        Actually, it is folding to a BET if SPR's are higher so nothing to do actually.

        So unless I want to add a CALL with monster draw if SPR was higher (which I don't realy)
        because I am dead on one board.
        """
        my_position = 1
        num_list = [14, 13, 9, 9, 8, 6]
        suit_list = ['H', 'C', 'S', 'H', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'D'], [7, 'S'], [5, 'D'], [4, 'H']], [[10, 'S'], [10, 'C'], [7, 'D'], [2, 'S']]
        pot_size = 29.31
        total_pot_including_bets = 29.31
        guy_to_right_bet_size = 10
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'blue', 6: 'grey'}
        fold_tracker = {2: False, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 3
        my_SPR = 1.0552712384851586
        my_SPR_before_any_betting = 10.0552712384851586
        stack_tracker = {1: 30.93, 2: 36.67, 3: 0, 4: 0, 5: 0.0, 6: 0}
        SPR_of_table_not_including_me = {1: 10, 2: 10.251108836574548, 3: 0.0, 4: 0.0, 5: 0.0, 6: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'S'], [5, 'D']], [[10, 'S'], [7, 'D'], [2, 'S']], my_position, extra_information)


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