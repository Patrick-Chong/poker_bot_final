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

    # dec_X10_2024 - scenario2_low_spr_turned_nut_straight_one_board
    # (don't change scenario2- this is a carry scenario on from the flop!)
    def test_bot_run_scenario1(self):
        """
        I turned nut straight one turn, other turn I have two pair.
        SPR is exactly 1.5.

        I should be calling due to low SPR. 100% should be.
        """
        guy_to_right_bet_size = 200
        pot_size = 200
        total_pot_including_bets = 400
        my_position = 5
        num_list = [13, 9, 7, 6, 4, 2]
        suit_list = ['C', 'S', 'S', 'C', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [12,'S'], [5,'C'], [3,'H']], [[13,'H'], [11,'S'], [9, 'H'], [5,'D']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 0.4
        my_SPR_before_any_betting = 1.5
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'blue', 3: 'grey', 4: 'orange', 5:'grey', 6: None}
        SPR_of_table = {1:0, 2: 0.9, 3: 0, 4:1.9, 5:1.9, 6: 1.9}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = True
        SPR_of_table_not_including_me = {1:0, 2: 0.9, 3: 0, 4:1.9, 6: 1.9}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'S'], [5,'C'], [3,'H']], [[13,'H'], [11,'S'], [5,'D']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop1 = False
        AMHOF.is_straight_completed_on_flop2 = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_flop, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
