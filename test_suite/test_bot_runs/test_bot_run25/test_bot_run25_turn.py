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

    # 00:00
    # bot_run25_scenario1 top set nothing complete one turn other turn straight completed
    def test_bot_run_scenario1(self):
        """
        I am not in the pot for this one, but watching.
        I am pretending to be guy on the button.

        A straight is completed on flop, someone OOP bet.
        Higher straight is possible on turn.
        Guy OOP bets again.
        And river flush gets there on the board and guy OOP checks.

        The guy in position had top set nothing compelte on OB, and nothing
        completed on flop (it was dry_board on flop), on turn nothing completed
        on river board paired.

        Guy in position scooped, guy OOP was bluffing-ish.
        Guy in position had tiny straight on straight completing board.

        On the turn the SPR is exactly 3, or at least for the smaller SPR player.
        I definitely want to be calling a bet in this position,
        especially if there is a change the board with straight could change nuts.

        Guy on the straight board had bottom set as well.
        This goes to show, just play high EQUITY hands, and you will print, simple as.
        """
        guy_to_right_bet_size = 12
        pot_size = 12
        total_pot_including_bets = 24
        my_position = 6
        num_list = [14, 14, 10, 7, 2, 2]
        suit_list = ['S', 'D', 'S', 'H', 'S', 'C']
        big_blind = 0.6

        turn1, turn2 = [[5,'D'], [4,'H'], [3,'S'], [2, 'H']], [[14,'H'], [9, 'D'], [7,'S'], [3,'C']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 9
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'grey', 3: 'orange', 4: 'grey', 5:'grey', 6: None}
        SPR_of_table = {1:4, 2: 0, 3: 4, 4: 0, 5:10, 6: 0}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8,'D'], [5,'H'], [2, 'D']], [[7, 'C'], [5,'C'], [4,'D']], my_position, extra_information)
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
