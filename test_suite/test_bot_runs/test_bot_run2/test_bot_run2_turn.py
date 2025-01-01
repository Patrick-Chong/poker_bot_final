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

    # bot_run2 0:00 -> 1:18
    def test_bot_run_scenario1(self):
        """
        Scenario is flush made on flop and I have second nut flush and nut straight on other board.
        I didn't bet on flop for some reason, but I will correct that and bet.

        This scenario is not so much what happened in the bot run, because it played it as expected;
        betting when it was checked to me in absolute last position.

        HOWEVER, if it was bet into me, and I am last to act, I would expect/want it to call a bet
        but it FOLDs. So adjusting to make it call at least.

        But let's say I don't bet, on the turn, given no one bet on flop, my second nut diamonds are
        probably good, not to mention I still have nut straight on the turn!
        ****
        ADJUSTMENT I ADDED: search for the hashtag:  I WAS AGGRESSOR ON FLOP OR NO AGGRESSOR in turn analysis.
        Part with shared_nuts + flopped_any_flush_flop1/2
        ****
        """
        guy_to_right_bet_size = 6
        pot_size = 6
        total_pot_including_bets = 6
        my_position = 6
        num_list = [13, 10, 8, 7, 6, 5]
        suit_list = ['D', 'H', 'C', 'C', 'H', 'D']
        big_blind = 2

        turn1, turn2 = [[10,'D'], [9,'S'], [3,'D'], [2, 'D']], [[5,'C'], [4,'C'], [3, 'H'], [2,'H']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 12
        my_SPR_before_any_betting = 12
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10,'C'], [3,'C'], [2,'D']], [[4, 'S'], [3,'C'], [2, 'D']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop1 = False
        AMHOF.is_straight_completed_on_flop2 = False
        AMHOF.flopped_any_flush_flop1 = True  # THIS IS CRUCIAL I AM SETTING THIS DIRECTLY HERE.

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition