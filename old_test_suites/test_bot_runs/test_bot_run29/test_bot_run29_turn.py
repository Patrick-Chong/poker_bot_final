from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                     SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # 05:28
    # bot_run29_scenario1
    def test_bot_run_scenario1(self):
        """
        In the bot it called, or maybe I took over and played, but defo a fold.

        And when I run it now it is a fold.
        """
        guy_to_right_bet_size = 13.8
        pot_size = 14.4
        total_pot_including_bets = 42
        my_position = 6
        num_list = [8, 8, 6, 4, 4, 2]
        suit_list = ['H', 'D', 'C', 'C', 'D', 'S']
        big_blind = 0.6

        turn1, turn2 = [[14,'S'], [13,'C'], [9,'C'], [7, 'D']], [[12,'D'], [10, 'H'], [8,'S'], [2,'C']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.1
        my_SPR_before_any_betting = 3.5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: 'pink', 4: 'green', 5:'grey', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0.5, 5:0, 6: 0}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'H'], [9,'D'], [3, 'C']], [[14,'D'], [8, 'S'], [7,'S']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # 11:38
    # bot_run29_scenario2
    def test_bot_run_scenario2(self):
        """
        I have nut nut on turn and it says I turned nothing??

        I have nit straight on turn1, which I made on turn.
        And I Have top set of aces on turn2 nothing completed, which I made on the turn too.

        Ahh it's because I didn't rate top set nothing completed because it has its own function.
        """
        guy_to_right_bet_size = 10
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 1
        num_list = [14, 14, 11, 10, 7, 6]
        suit_list = ['H', 'C', 'S', 'D', 'D', 'S']
        big_blind = 0.6

        turn1, turn2 = [[12, 'H'], [9, 'D'], [8, 'S'], [5, 'H']], [[14, 'S'], [13, 'H'], [9, 'C'], [3, 'C']]
        extra_information = {'checked_on_flop': True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 25
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1: 0, 2: 20, 3: 20, 4: 20, 5: 0, 6: 20}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [8, 'S'], [5, 'H']], [[13, 'H'], [9, 'C'], [3, 'C']],
                               my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       player_plaques, SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition