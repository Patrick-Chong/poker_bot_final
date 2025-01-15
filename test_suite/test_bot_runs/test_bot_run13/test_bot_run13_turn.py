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
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # 12:09
    # bot_run13_scenario1 - top_set_two_toned_board_nothing_complete_ob_overpair_inside_straight
    def test_bot_run_scenario1(self):
        """
        I had top set nothing complete on flop, on turn nothing completed but it became
        a two-toned turn where I have the top set.
        Nothing completed on other turn, and nothing was completed on flop;
        on flop I had inside straight draw with overpair, and I still have the same on turn.

        Someone bet tiny as an all in, and I folded - this is corrected now so 'fake bet'
        is detected.
        But even if it was a real bet I would at the very least want to call it, if not
        get it in!

        ADDING condition about my_SPR <= 1.5 and top set nothing complete + nothing complete ob -> get it in.
        OR if max of opp SPR is <= 1.5 then same.

        BUT even if above condition is not met and we had decent SPR, I don't want to fold to a bet, so need
        to change something.

        ADDING: same as on flop, if overpair + inside straight draw -> rate it as WEAK DRAW
        (ACTUALLY, NOT ADDING THE ABOVE).

        On second thought, if SPR >= 1.5 and I am facing a pot sized bet, not sure if I should continue.
        I think so actually, the top set is too strong.
        """
        guy_to_right_bet_size = 2.63
        pot_size = 32.4
        total_pot_including_bets = 35.03
        my_position = 1
        num_list = [13, 13, 12, 9, 8, 7]
        suit_list = ['C', 'H', 'H', 'H', 'H', 'S']
        big_blind = 0.6

        turn1, turn2 = [[11,'S'], [8,'D'], [3,'H'], [2, 'D']], [[13,'D'], [12, 'D'], [5,'S'], [4,'H']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 1.3
        my_SPR_before_any_betting = 1.3
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'grey', 3: 'orange', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:1.3, 2: 0, 3: 0.03, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11,'S'], [8,'D'], [3,'H']], [[13,'D'], [5,'S'], [4,'H']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition
