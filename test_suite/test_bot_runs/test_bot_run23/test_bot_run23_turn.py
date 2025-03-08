from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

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

    # 08:12
    # bot_run23_scenario1 nut house made on turn, straight draw on river with 3 pair ob but straight complete
    def test_bot_run_scenario1(self):
        """
        Continuation from flop scenario but it happened closely, just that it went all-in on flop.

        Let's say I called on flop and we are on turn.

        I fold to a three, which is not right, I should call it off/get it in myself.
        The important point here is that on the flop it was top card pairs, and I made nut house with overhouse
        on turn, which is super strong, BASICALLY THE NUTS.
        So if I have anything on other board, even weak -> GET IT IN.

        See board_paired, I have a good comment on top of where I added the code.
        """
        guy_to_right_bet_size = 10
        pot_size = 18
        total_pot_including_bets = 3.6
        my_position = 3
        num_list = [14, 13, 6, 5, 4, 3]
        suit_list = ['C', 'S', 'D', 'S', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [4, 'C'], [4, 'H'], [2, 'H']], [[11, 'D'], [6, 'H'], [5, 'C'], [3, 'C']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 10
        my_SPR_before_any_betting = 10
        has_it_been_three_bet = True
        player_plaques = {1:'grey', 2: 'grey', 3: None, 4: 'grey', 5:None, 6: 'grey'}
        SPR_of_table = {1:0, 2: 0, 3: 10, 4: 0, 5:0, 6: 10}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[4, 'C'], [4, 'H'], [2, 'H']], [[11, 'D'], [6, 'H'], [5, 'C']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition
