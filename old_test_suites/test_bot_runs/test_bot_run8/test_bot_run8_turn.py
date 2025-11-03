from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information)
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

    # bot_run8 7:11 -> 8:02
    def test_bot_run_scenario1(self):
        """
        Did not detect absolute_nuts on the turn when I had nut flush.

        But it does when I recreate the scenario, only thing it can be is that it misdetected the
        turn(s), so I am not printing and logging what the flop/turn/river looks like.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.7
        total_pot_including_bets = 2.7
        my_position = 5
        num_list = [14, 13, 12, 11, 10, 8]
        suit_list = ['H', 'C', 'D', 'C', 'D', 'D']
        big_blind = 2

        turn1, turn2 = [[9,'S'], [5,'H'], [4,'S'], [3, 'H']], [[14,'C'], [7,'H'], [6, 'C'], [3,'C']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = True
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[5,'H'], [4,'S'], [3,'H']], [[14, 'C'], [7,'H'], [6, 'C']], my_position, extra_information)
        AMHOF.is_straight_completed_on_flop1 = False
        AMHOF.is_straight_completed_on_flop2 = False
        AMHOF.flopped_any_flush_flop1 = True  # THIS IS CRUCIAL I AM SETTING THIS DIRECTLY HERE.

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # bot_run8 scenario2_turn_continued_aggression_from_flop_with_second_nuts_and_nuts
    # 8:59 -> 10:16
    def test_bot_run_scenario2(self):
        """
        This scenario didn't happen in bot play on flop, but I've changed it so it does, where on flop I have top set nothing
        completed, and on other board i have second nut straight and it was checked to me -> BET.

        If I bet on flop and it was only called, if nothing changes on the turn, I will bet again. With second nuts and nuts.
        And probably get it in.

        ******
        So, to reiterate, below scenario isn't as bot played out, but it will be if I bet and someone called.
        And say it was checked to me on turn
        ******
        """
        guy_to_right_bet_size = 0
        pot_size = 9
        total_pot_including_bets = 9
        my_position = 5
        num_list = [14, 14, 9, 6, 5, 4]
        suit_list = ['H', 'D', 'D', 'C', 'C', 'C']
        big_blind = 2

        turn1, turn2 = [[13, 'H'], [10, 'H'], [8, 'S'], [7, 'S']], [[14, 'S'], [11, 'C'], [7, 'H'], [3, 'C']]
        extra_information = {'i_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: 'grey', 3: 'grey', 4: None, 5: 'grey', 6: 'grey'}
        SPR_of_table = {1: 7, 2: 12, 3: 14, 4: 2, 5: 20, 6: 11}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = True
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added to control certain flow, a lot of times we are what was on flop
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [8, 'S'], [7, 'S']], [[14, 'S'], [7, 'H'], [3, 'C']],
                               my_position, extra_information)
        AMHOF.flopped_second_nut_straight_flop1 = True

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2,
                                                                                                        extra_information)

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
                                                                       am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me)
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition