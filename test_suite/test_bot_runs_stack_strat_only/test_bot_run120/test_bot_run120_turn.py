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

    # bot_run110 scenario1 3:18
    def test_bot_run_scenario1(self):
        """
        Yepp, I was SEMI-bluffing, but I tightened this up now, as I lost quite a bit doing this to shallower stacks.
        Since there were other higher stacks in pot at the time who then folded when I BET.
        """
        my_position = 6
        num_list = [13, 11, 11, 8, 6, 2]
        suit_list = ['H', 'S', 'D', 'H', 'S', 'H']
        big_blind = 0.1

        turn1, turn2 = [[13, 'S'], [8, 'D'], [4, 'H'], [2, 'D']], [[14, 'D'], [14, 'C'], [10, 'S'], [3, 'H']]
        pot_size = 2.1
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'orange', 2: 'green', 3: 'grey', 4: 'green', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: True, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 5.458333333333333
        my_SPR_before_any_betting = 5.458333333333333
        stack_tracker = {6: 19.65, 1: 8.38, 2: 52.68, 3: 0, 4: 875.0, 5: 0}
        SPR_of_table_not_including_me = {6: 0, 1: 2.327777777777778, 2: 14.633333333333333, 3: 0.0,
                                         4: 243.05555555555554, 5: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [8, 'D'], [2, 'D']], [[14, 'D'], [14, 'C'], [3, 'H']], my_position, extra_information)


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

# bot_run120 scenario1 7:01
    def test_bot_run_scenario2(self):
        """
        Checked on the flop, on turn I have nut straight and flush draw on other board, but
        straight completed on other board as well.
        I am OOP, but should defo bet. Other board I have two pairs as well, but I don't think this matters as much?-
        I think.
        Actually, yes it does, but for now just add that if I hit nut straight closed on one board,
        and have any draw on other board if checked on flop and checked to me in any position -> BET

        ADDING:
        - if I have closed nut straight that was hit on the turn and other turn board not paired
        and no flush completed -> BET. Even if OOP.
        """
        my_position = 4
        num_list = [13, 12, 11, 7, 6, 2]
        suit_list = ['S', 'C', 'H', 'H', 'S', 'D']
        big_blind = 0.1

        turn1, turn2 = [[10, 'C'], [6, 'H'], [5, 'S'], [2, 'S']], [[14, 'H'], [12, 'S'], [10, 'H'], [7, 'D']]
        pot_size = 2.0
        total_pot_including_bets = 2.0
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey'}
        fold_tracker = {5: False, 6: False, 1: True, 2: False, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 21.89
        my_SPR_before_any_betting = 21.89
        stack_tracker = {4: 43.78, 5: 6.44, 6: 48.13, 1: 0, 2: 9.85, 3: 9.97}
        SPR_of_table_not_including_me = {4: 0, 5: 3.22, 6: 24.065, 1: 0.0, 2: 4.925, 3: 4.985}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [6, 'H'], [2, 'S']], [[14, 'H'], [12, 'S'], [10, 'H']],  my_position, extra_information)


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

# bot_run120 scenario1 9:31
    def test_bot_run_scenario3(self):
        """
        Hit an error while running in real time, this is to help it.

        Resolved the bug, it was breaking because I iterated over hit_anything_hand_ratings_turn2
        instead of hand_ratings_board2_summary.

        It bets now as expected.
        """
        my_position = 6
        num_list = [13, 12, 10, 10, 5, 4]
        suit_list = ['C', 'C', 'H', 'D', 'D', 'H']
        big_blind = 0.1

        turn1, turn2 = [[12, 'D'], [11, 'S'], [9, 'H'], [8, 'H']], [[12, 'S'], [10, 'C'], [7, 'D'], [5, 'S']]
        pot_size = 7.2
        total_pot_including_bets = 7.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 18.095833333333335
        my_SPR_before_any_betting = 18.095833333333335
        stack_tracker = {6: 43.43, 1: 9.96, 2: 46.31, 3: 2.04, 4: 9.18, 5: 9.62}
        SPR_of_table_not_including_me = {6: 0, 1: 4.15, 2: 19.295833333333334, 3: 0.8500000000000001, 4: 3.825,
                                         5: 4.008333333333333}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [11, 'S'], [9, 'H']], [[12, 'S'], [10, 'C'], [5, 'S']],  my_position, extra_information)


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

# bot_run120 scenario1 20:25
    def test_bot_run_scenario4(self):
        """
        Initially didn't agree with the play, but looking at the code I do.
        It was running through code that already existed in same position as this,
        and it worked in that spot too - it only does this heads up, which I like!
        """
        my_position = 3
        num_list = [14, 12, 11, 7, 6, 3]
        suit_list = ['S', 'S', 'C', 'D', 'D', 'D']
        big_blind = 0.4

        turn1, turn2 = [[10, 'D'], [10, 'H'], [9, 'S'], [6, 'S']], [[14, 'H'], [9, 'D'], [8, 'H'], [2, 'H']]
        pot_size = 11.4
        total_pot_including_bets = 11.4
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey'}
        fold_tracker = {4: True, 5: False, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 4.491228070175438
        my_SPR_before_any_betting = 4.491228070175438
        stack_tracker = {3: 51.2, 4: 0, 5: 102.14, 6: 0, 1: 0, 2: 0}
        SPR_of_table_not_including_me = {3: 0, 4: 0.0, 5: 8.959649122807017, 6: 0.0, 1: 0.0, 2: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'D'], [9, 'S'], [6, 'S']], [[14, 'H'], [8, 'H'], [2, 'H']],  my_position, extra_information)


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