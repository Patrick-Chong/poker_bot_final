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

    # 4:35 -> 5:10
    # bot_run12_scenario1_turned_nut_house_on_turn
    def test_bot_run_scenario1(self):
        """
        This is where I turned a nut house.
        Top card paired and I had two pair on flop, but in any situation if I hit
        nut house on turn and it wasn't there on flop, then this is very strong,
        especially with one card to come.
        In ALL cases I am calling at least.
        """
        guy_to_right_bet_size = 4.5
        pot_size = 18
        total_pot_including_bets = 36
        my_position = 6
        num_list = [14, 11, 9, 5, 5, 3]
        suit_list = ['D', 'D', 'C', 'S', 'C', 'C']
        big_blind = 0.6

        turn1, turn2 = [[7,'H'], [7,'C'], [4,'H'], [4, 'C']], [[9,'S'], [9,'D'], [5, 'D'], [3,'D']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 2.2
        my_SPR_before_any_betting = 4
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'grey', 4: None, 5:None, 6: 'grey'}
        SPR_of_table = {1:2.2, 2: 0, 3: 0, 4: 2.2, 5:1.8, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7,'H'], [7,'C'], [4,'H']], [[9,'D'], [5, 'D'], [3,'D']], my_position, extra_information)
        AMHOF.nut_house_on_flop1 = False
        AMHOF.nut_house_on_flop2 = False
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)

        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # 12:46 -> 13:21
    # bot_run12_scenario2_turned_second_nut_house_SPR_high_checked_on_flop_facing_bet
    def test_bot_run_scenario2(self):
        """
        This is where it was checked on the flop, and on turn I hit the second nut house.
        Straight completed on other turn but I have two pair, but this is irrelevant.

        More to the point of hitting second nut house when it wasn't there on the flop.
        I should call at the very least; in this case I am IP too, but even if not I should call.

        N.B. this should extend to ANY nut house... where top card paired.
        If it was not there on flop and I hit it on turn. I should at least call.
        Especially if it was just bet.
        """
        guy_to_right_bet_size = 5.25
        pot_size = 5.25
        total_pot_including_bets = 10.5
        my_position = 5
        num_list = [14, 11, 8, 7, 6, 2]
        suit_list = ['D', 'C', 'S', 'S', 'H', 'D']
        big_blind = 0.6

        turn1, turn2 = [[9, 'D'], [8, 'D'], [7, 'H'], [3, 'S']], [[14, 'S'], [14, 'C'], [9, 'H'], [7, 'C']]
        extra_information = {'checked_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 13.2
        my_SPR_before_any_betting = 26
        has_it_been_three_bet = False
        player_plaques = {1: 'orange', 2: 'grey', 3: 'grey', 4: 'grey', 5: None, 6: 'grey'}
        SPR_of_table = {1: 11, 2: 0, 3: 0, 4: 0, 5: 13.2, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [8, 'D'], [7, 'H']], [[14, 'S'], [9, 'H'], [7, 'C']],
                               my_position, extra_information)
        AMHOF.is_board_paired_on_flop1 = False
        AMHOF.is_board_paired_on_flop2 = False
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF)

        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # 21:56
    # bot_run12_scenario3_nut_house_over_house_avail_checked_on_flop_noth_complete_ob
    def test_bot_run_scenario3(self):
        """
        Checked on flop, made nut_house_with_over_house_avail on flop1, and other flop nothing completed, one_toned_straight.
        """
        guy_to_right_bet_size = 0
        pot_size = 12.8
        total_pot_including_bets = 2.8
        my_position = 1
        num_list = [14, 13, 13, 11, 5, 4]
        suit_list = ['C', 'S', 'C', 'D', 'H', 'S']
        big_blind = 0.6

        turn1, turn2 = [[14, 'H'], [10, 'S'], [5, 'S'], [5, 'D']], [[14, 'D'], [8, 'C'], [6, 'S'], [2, 'S']]
        extra_information = {'checked_on_flop': True}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 9.8
        my_SPR_before_any_betting = 9.8
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None}
        SPR_of_table = {1: 6, 2: 10, 3: 2, 4: 10, 5: 1.5, 6: 9.7}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'S'], [5, 'D']], [[14, 'D'], [8, 'C'], [6, 'S']],
                               my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF)

        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition