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

    # 17:16
    # bot_run32_scenario1 middle set on both turns; one straight complete but i have second nut flush draw
    # other turn I have some flush draw and inside straight draw too
    def test_bot_run_scenario1(self):
        """
        I think I should call the bet 100%.
        SPR is about 3-4.
        I have more than enough equity on both boards; I think I need both to be strong draw - then it will call.

        First flop is weaker draw as expected but second is stronger_draw.

        I think first flop should be stronger, and something more general needs to be added.
        *********
        Let's say flush draw + set + inside_straight or any higher straight draw on a straight complete board -> strong draw.
        *********

        N.B. V IMP point on SPR:
        In this case my SPR is 2, so I think it's worth a call because on river even though my SPR will be like 0.3.
        If you think about it, it is worth it, because my SPR on the turn with the river pot is 1
        So I am actually getting a 'cheaper' price? to see river.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 7.2
        my_position = 1
        num_list = [13, 8, 7, 7, 4, 4]
        suit_list = ['C', 'S', 'H', 'C', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14,'C'], [7,'S'], [6,'S'], [3, 'H']], [[9,'S'], [8, 'C'], [7,'D'], [6,'C']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1
        my_SPR_before_any_betting = 2
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'grey', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:2, 2: 3.5, 3: 0, 4: 0, 5:0, 6: 0}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'C'], [7,'S'], [6,'S']], [[9,'S'], [7,'D'], [6,'C']], my_position, extra_information)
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
