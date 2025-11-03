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

    # bot_run103 scenario1 1:10
    def test_bot_run_scenario1(self):
        """
        Top set both turns straight completed, SPR of myself and opp >= 3.
        Call a BET.
        """
        my_position = 5
        num_list = [14, 14, 9, 9, 5, 4]
        suit_list = ['S', 'C', 'H', 'C', 'C', 'C']
        big_blind = 0.4

        turn1, turn2 = [[9, 'D'], [8, 'H'], [7, 'H'], [6, 'D']], [[14, 'H'], [7, 'S'], [5, 'D'], [3, 'H']]
        pot_size = 9.0
        total_pot_including_bets = 13.5
        guy_to_right_bet_size = 9.0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'orange', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: False, 1: True, 2: True, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 4.055555555555555
        my_SPR_before_any_betting = 4.055555555555555
        stack_tracker = {5: 36.5, 6: 52.54, 1: 0, 2: 0, 3: 0, 4: 0}
        SPR_of_table_not_including_me = {6: 6.337777777777777, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [7, 'H'], [6, 'D']], [[14, 'H'], [7, 'S'], [3, 'H']], my_position, extra_information)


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

# bot_run103 scenario2 2:24
    def test_bot_run_scenario2(self):
        """
        I had top set on one flop nothing completed, and nothing completed on turn; except I now have second nut flush draw as well.

        On other turn non-obvious straight completed, and I have second nut flush draw as well.

        Should bet and be happy to get it in, not much beats me.

        Thing I need to correct/add is that if I am OOP it checks.
        But I want to add that if SPR <= 2.2 between myself and opp then BET OOP too.
        This should be contingent that I have flush draw above 10 on the other turn, and say overpair / any two pair / set
        (In scenario straight completed on other turn) ; above still stands.
        """
        my_position = 5
        num_list = [14, 13, 13, 10, 5, 3]
        suit_list = ['S', 'S', 'D', 'H', 'D', 'H']
        big_blind = 0.4

        turn1, turn2 = [[13, 'H'], [7, 'D'], [3, 'D'], [2, 'C']], [[12, 'D'], [6, 'D'], [5, 'H'], [2, 'S']]
        pot_size = 22.8
        total_pot_including_bets = 22.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: True, 1: True, 2: True, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 2.1228070175438596
        my_SPR_before_any_betting = 2.1228070175438596
        stack_tracker = {5: 48.4, 6: 0, 1: 0, 2: 0, 3: 0, 4: 9412.0}
        SPR_of_table_not_including_me = {5: 0, 6: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 412.8070175438596}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [3, 'D'], [2, 'C']], [[12, 'D'], [6, 'D'], [2, 'S']], my_position, extra_information)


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

# bot_run103 scenario3 3:44
    def test_bot_run_scenario3(self):
        """
        Checked on flop flush completed one board, I have made flush above 10.
        Top set on other flop with nut flush draw.

        On turn it is bet and still flush above 10, and other board I have top set nut flush draw (straight completed).
        I should call if SPR >= 3, because I have good chance to hit the nuts on non-flush completed board, and
        even on flush completed board I could be good.
        """
        my_position = 1
        num_list = [14, 11, 11, 9, 3, 2]
        suit_list = ['C', 'S', 'D', 'C', 'H', 'S']
        big_blind = 0.4

        turn1, turn2 = [[9, 'S'], [7, 'S'], [3, 'S'], [2, 'C']], [[11, 'C'], [9, 'D'], [8, 'C'], [2, 'D']]
        pot_size = 1.6
        total_pot_including_bets = 3.2
        guy_to_right_bet_size = 1.6
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5: 'grey', 6: 'orange'}
        fold_tracker = {2: True, 3: True, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR = 40.51875
        my_SPR_before_any_betting = 40.51875
        stack_tracker = {1: 64.83, 2: 0, 3: 0, 4: 53.93, 5: 61.66, 6: 114.8}
        SPR_of_table_not_including_me = {2: 0, 3: 0, 4: 33.70625, 5: 38.537499999999994, 6: 72.74999999999999, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [7, 'S'], [3, 'S']], [[11, 'C'], [8, 'C'], [2, 'D']], my_position, extra_information)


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

# bot_run103 scenario3 5:15
    def test_bot_run_scenario4(self):
        """
        Continuation from bot_run on flop.

        I have trips on flop last to act and checked to me and I semi-bluff.

        On turn, if I still only have trips, but hit some straight on other board, and it is checked
        to me, if we are heads up -> BET. If multi-way then check and see river card.

        ADDING:
        - I am checking at the moment, so adding that if I was aggressor on flop, and
        on turn I have trips and some straight, checked to me, SPR >= 3, then BET.
        I am in position is important.
        """
        my_position = 6
        num_list = [14, 13, 9, 5, 4, 4]
        suit_list = ['S', 'S', 'H', 'H', 'H', 'C']
        big_blind = 0.4

        turn1, turn2 = [[10, 'S'], [8, 'D'], [7, 'C'], [6, 'H']], [[12, 'S'], [9, 'D'], [9, 'C'], [8, 'S']]
        pot_size = 4.2
        total_pot_including_bets = 4.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 14.65
        my_SPR_before_any_betting = 14.65
        stack_tracker = {6: 61.53, 1: 60.17, 2: 18.7, 3: 52.29, 4: 78.58, 5: 120.77}
        SPR_of_table_not_including_me = {6: 0, 1: 14.326190476190476, 2: 4.452380952380952, 3: 12.45,
                                         4: 18.70952380952381, 5: 28.754761904761903}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [8, 'D'], [6, 'H']], [[12, 'S'], [9, 'D'], [9, 'C']], my_position, extra_information)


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

# bot_run103 scenario3 7:46
    def test_bot_run_scenario5(self):
        """
        Continuation from flop, I took over in real time but just checking that I call a BET on the turn.
        Or even BET and get it in!

        It FOLDS!

        Need to add DRY BOARD top pair is something. Or dry board overpair.
        Something as in, if I have monster made hand on other, should continue.
        Same with on the flop.
        (Actually no need to code this- focus on the other turn, on this one check that nothing is completed will do)

        Code that if I hit nut straight that I didn't have on flop- it is closed on turn; with either nut flush draw or top set.
        Then CALL a BET or BET if no one BET.

         V IMPORTANT:
         - Often I put too much emphasis on both boards; sometimes when one board is clearly to play for you
         should only code that board; the other one can just check that nothing is completed, because in
         real life, I would not care as much about that board mentally either. And it is correctly to do this.
         Because odds are if nothing is completed, opp also is not sure/can't consider this too much in decision making.
        """
        my_position = 5
        num_list = [14, 14, 13, 12, 11, 4]
        suit_list = ['H', 'D', 'H', 'S', 'C', 'D']
        big_blind = 0.4

        turn1, turn2 = [[12, 'D'], [9, 'C'], [5, 'S'], [2, 'H']], [[14, 'C'], [11, 'S'], [10, 'H'], [7, 'H']]
        pot_size = 12.6
        total_pot_including_bets = 12.6
        guy_to_right_bet_size = 12.6
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'orange', 4: 'grey', 5: None}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 5
        my_SPR_before_any_betting = 5
        stack_tracker = {6: 0, 1: 50, 2: 0, 3: 52.18, 4:0, 5:0}
        SPR_of_table_not_including_me = {6: 0, 1: 5, 2:0, 3: 10,
                                         4: 0, 5: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'FOLD'}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'C'], [5, 'S'], [2, 'H']], [[11, 'S'], [10, 'H'], [7, 'H']], my_position, extra_information)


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

# bot_run103 scenario3 11:14
    def test_bot_run_scenario6(self):
        """
        This isn't the exact scenario in the video but one I want to cover, to check that I am
        SEMI BLUFFING.

        Perfect, I am SEMI-BLUFFING.
        """
        my_position = 2
        num_list = [11, 11, 10, 9, 8, 3]
        suit_list = ['S', 'C', 'D', 'H', 'D', 'C']
        big_blind = 0.4

        turn1, turn2 = [[10, 'C'], [9, 'S'], [7, 'D'], [2, 'C']], [[13, 'D'], [7, 'C'], [6, 'H'], [6, 'C']]
        pot_size = 3.6
        total_pot_including_bets = 3.6
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {2: 'grey', 3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'orange'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR = 31.016666666666666
        my_SPR_before_any_betting = 31.016666666666666
        stack_tracker = {2: 111.66, 3: 59.4, 4: 19.49, 5: 55.75, 6: 79.4, 1: 114.27}
        SPR_of_table_not_including_me = {3: 16.5, 4: 5.413888888888889, 5: 15.48611111111111, 6: 22.055555555555557,
                                         1: 32.74166666666666, 2: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'S'], [2, 'C']], [[7, 'C'], [6, 'H'], [6, 'C']], my_position, extra_information)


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