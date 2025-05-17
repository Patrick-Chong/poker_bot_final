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

    # bot_run97 scenario1 1:12
    def test_bot_run_scenario1(self):
        """
        The major thing to add for this one is if opp BET's all-in and it is < 50% of the pot.
        CRUCIALLY THEY NEED TO BE ALL IN!!! DON'T FORGET TO ADD THIS TO THE LOGIC.

        In this scenario it is like 1/4 of the pot.

        Should only consider it a BET if it is more than say 50% of pot.
        Otherwise, treat it as a check? I think so

        ADDING:
        - Check that if someone bet, and it is < 50% of pot then treat it like a check

        It is currently betting because opp's SPR is very low, but say it was high and opp bet into us.
        And SPR was high. Adding this scenario here

        It is folding, it should not.
        It should call for sure if it wasn't three-bet.

        I have nut wrap on both flops and turns, one turn now there is a flush draw but I have some set.
        I am IN POSITION, but even if OOP I should call at least once.
        """
        my_position = 6
        num_list = [13, 11, 10, 8, 2, 2]
        suit_list = ['S', 'H', 'C', 'D', 'S', 'C']
        big_blind = 0.1

        turn1, turn2 = [[14, 'H'], [12, 'D'], [8, 'S'], [3, 'C']], [[14, 'S'], [12, 'C'], [3, 'D'], [2, 'D']]
        pot_size = 12.0
        total_pot_including_bets = 15.69
        guy_to_right_bet_size = 12.0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'pink'}
        fold_tracker = {1: True, 2: True, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.2333333333333334
        my_SPR_before_any_betting = 1.2333333333333334
        stack_tracker = {6: 14.8, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0.0}
        SPR_of_table_not_including_me = {1: 0, 2: 0, 3: 0, 4: 0, 5: 10, 6: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [12, 'D'], [8, 'S']], [[14, 'S'], [12, 'C'], [3, 'D']], my_position, extra_information)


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

    # bot_run97 scenario2 2:19
    def test_bot_run_scenario2(self):
        """
        I fold to a fake bet - I am folding because nothing rated on turn.
        But I have trips. Should rate this as weaker_draw, no harm

        That is, if I have trips tcp with any overcards.

        ADDING:
        -turned_trips_tcp_with_overcards_turn1 to weaker_draw
        """
        my_position = 4
        num_list = [13, 12, 11, 6, 4, 4]
        suit_list = ['D', 'S', 'H', 'S', 'H', 'D']
        big_blind = 0.1

        turn1, turn2 = [[14, 'H'], [12, 'D'], [8, 'S'], [3, 'C']], [[14, 'S'], [12, 'C'], [3, 'D'], [2, 'D']]
        pot_size = 1.0
        total_pot_including_bets = 1.25
        guy_to_right_bet_size = 1.0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'orange'}
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR = 20.03
        my_SPR_before_any_betting = 20.03
        stack_tracker = {4: 20.03, 5: 3.9, 6: 13.15, 1: 13.26, 2: 0, 3: 9.46}
        SPR_of_table_not_including_me = {5: 3.9, 6: 13.15, 1: 13.26, 2: 0, 3: 9.71, 4: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [7, 'C'], [3, 'C'], [2, 'C']], [[13, 'C'], [13, 'S'], [10, 'H'], [10, 'S']], my_position, extra_information)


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

    # bot_run97 scenario3 9:01
    def test_bot_run_scenario3(self):
        """
        I hit nut straight on one turn that wasn't there on flop.

        Other turn flush complete that wasn't there on flop.

        Opp bet on flop then checked on turn.

        It's heads up and I am IP to him.

        Bot checked, but should defo bet, added scenario to turn flush completed function so it bets.
        And even gets it in -> I have nuts plus re-draw.

        N.B. For the scenario should make sure striaght is CLOSED>

        But can add a semi-bluff where I have any nut straight and IP -> BET.
        If flush is completed and checked to me and I am IP
        """
        my_position = 5
        num_list = [13, 12, 10, 10, 4, 4]
        suit_list = ['C', 'C', 'H', 'C', 'H', 'C']
        big_blind = 0.1

        turn1, turn2 = [[14, 'H'], [11, 'S'], [10, 'D'], [7, 'D']], [[10, 'S'], [7, 'S'], [5, 'D'], [4, 'S']]
        pot_size = 4.5
        total_pot_including_bets = 4.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {5: 'grey', 6: 'grey', 1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey'}
        fold_tracker = {6: True, 1: True, 2: True, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 5.18
        my_SPR_before_any_betting = 5.18
        stack_tracker = {5: 23.31, 6: 0, 1: 0, 2: 0, 3: 0, 4: 26.67}
        SPR_of_table_not_including_me = {5: 0, 6: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 5.926666666666667}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [11, 'S'], [7, 'D']], [[7, 'S'], [5, 'D'], [4, 'S']], my_position, extra_information)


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

    # bot_run97 scenario4 14:09
    def test_bot_run_scenario4(self):
        """
        I have nut straight closed on draw heavy board
        """
        my_position = 5
        num_list = [13, 9, 9, 8, 6, 5]
        suit_list = ['S', 'S', 'H', 'H', 'S', 'S']
        big_blind = 0.1

        turn1, turn2 = [[10, 'H'], [9, 'C'], [6, 'H'], [4, 'S']], [[13, 'H'], [7, 'D'], [5, 'H'], [4, 'D']]
        pot_size = 6
        total_pot_including_bets = 7.5
        guy_to_right_bet_size = 6
        has_it_been_three_bet = False
        player_plaques = {5: None, 6: 'grey', 1: 'grey', 2: 'blue', 3: 'grey', 4: 'orange'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 3.8
        my_SPR_before_any_betting = 3.8
        stack_tracker = {5: 23.05, 6: 0, 1: 0, 2: 6.52, 3: 0, 4: 11.37}
        SPR_of_table_not_including_me = {5: 3.8, 6: 0.0, 1: 0.0, 2: 1, 3: 0.0, 4:1.9}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [9, 'C'], [4, 'S']], [[13, 'H'], [7, 'D'], [5, 'H']],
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
                                                                       player_plaques, SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition