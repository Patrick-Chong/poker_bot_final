import pytest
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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        hand_rating_on_turn1_made, hand_rating_on_turn1_draw = {}, {}
        hand_rating_on_turn2_made, hand_rating_on_turn2_draw = {}, {}

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                                                                                hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor)

        return action_on_turn, check_raise_hand_condition


class TestScenarios(TestTurnScenarios):

    @pytest.mark.parametrize('guy_to_right_bet_size,'
                             'pot_size,'
                             'total_pot_including_bets,my_position,'
                             'extra_information,no_players_to_act_ahead_of_me,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'has_it_been_three_bet, player_plaques, SPR_of_table,'
                             'no_players_in_pot, am_i_in_position_to_bettor, action_on_turn', [
        # I have top set nothing complete on flop1 and flop2
        (0, 3.5, 3.5, 5, {'i_bet_on_flop':True}, 2, 23, 23, False,
         {1:'blue', 2:'blue', 3: None, 4:None, 5:None, 6: None},
         {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 5, False, ),
    ])
    def test_bot_run_scenario1(self, guy_to_right_bet_size, pot_size, total_pot_including_bets, my_position,
                               extra_information, no_players_to_act_ahead_of_me, my_SPR, my_SPR_before_any_betting,
                               has_it_been_three_bet, player_plaques, SPR_of_table, no_players_in_pot, am_i_in_position_to_bettor,
                               action_on_turn):
        """
        top set nothing complete both turns.
        """
        num_list = [12, 8, 8, 5, 4, 3]
        suit_list = ['C', 'H', 'D', 'C', 'H', 'H']
        big_blind = 2

        turn1, turn2 = [[7,'C'], [6,'C'], [3,'D'], [2, 'H']], [[12,'S'], [12,'C'], [6, 'D'], [2,'D']]
        extra_information = {}  # in the vid I didn't bet on the flop but with most recent bot I will.
        no_players_to_act_ahead_of_me = 3
        my_SPR = 10
        my_SPR_before_any_betting = 14
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[6,'C'], [3,'C'], [2,'D']], [[12,'S'], [6,'C'], [3, 'D']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop1 = False
        AMHOF.is_straight_completed_on_flop2 = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)

        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition
