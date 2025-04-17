from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision
from test_suite.test_analyse_my_hand_on_flop_turn_river.test_analyse_my_hand_on_flop import total_pot_including_bets


class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run60, 4:29
    def test_bot_run_scenario1(self):
        """

        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [12, 12, 9, 9, 6, 5]
        suit_list = ['H', 'C', 'C', 'D', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[13, 'D'], [11, 'H'], [9, 'H'], [3, 'H']], [[11, 'C'], [7, 'H'], [6, 'D'], [3, 'C']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:20, 2: 10, 3:17, 4: 17, 5:10, 6: 12}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [11, 'H'], [3, 'H']], [[11, 'C'], [7, 'H'], [6, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# bot_run60, 17:00
    def test_bot_run_scenario2(self):
        """
        I had folded on the flop, but current bot could have called the BET on the flop.

        And on the turn I have top set one board, and nut flush draw other board, but other board straight completed.

        N.B. Very important here that I don't BET OOP, I think this is a mistake, because my hand is vulnerable in
        terms of the nuts changing and me not knowing what to do on the river.
        Better to check raise all in
        THIS IS FOR MY SPECIFIC SPR... if it is between 3-7 I would say. Because it leaves an awkward 1SPR on the river.
        """
        guy_to_right_bet_size = 0
        total_pot_including_bets = 9.6
        pot_size = 3.6
        my_position = 1
        num_list = [14, 13, 13, 12, 9, 6]
        suit_list = ['C', 'S', 'D', 'H', 'C', 'D']
        big_blind = 0.6

        turn1, turn2 = [[13, 'H'], [9, 'D'], [4, 'H'], [3, 'S']], [[4, 'D'], [3, 'C'], [2, 'C'], [5, 'S']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 5.8
        my_SPR_before_any_betting = 5.8
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:5.8, 2: 2.5, 3:0, 4: 0, 5:3.5, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [4, 'H'], [3, 'S']], [[4, 'D'], [3, 'C'], [2, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # bot_run60, 19:15
    def test_bot_run_scenario3(self):
        """
        I had nut straight on closed straight on flop, but on turn I have some straight.
        (N.B. Worth noting that if ever I have nut CLOSED straight on one street, then
        some straight on the next - it is likely to be still good!!!
        Because this always means some weird straight will be the nuts)

        On other board I have two inside straight draws and some flush draw above 10.
        I should 100% CALL.

        Way to code it is if I have the straight scenario above.
        And on other board, anything rated OR flush draw above 10 with inside straight draw.
        OR anything rated on other turn.
        """
        pot_size = 2.4
        my_position = 3
        num_list = [14, 12, 11, 7, 6, 2]
        suit_list = ['C', 'C', 'D', 'C', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [13, 'C'], [9, 'H'], [5, 'D']], [[8, 'S'], [6, 'C'], [5, 'S'], [4, 'H']]
        guy_to_right_bet_size = 7.2
        total_pot_including_bets = 21.6
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 2.3
        my_SPR_before_any_betting = 7
        has_it_been_three_bet = False
        player_plaques = {1:'green', 2: 'grey', 3: 'blue', 4: 'grey', 5:'orange', 6: 'grey'}
        SPR_of_table = {1:5, 2: 0, 3:7, 4: 0, 5:2.2, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False
        SPR_of_table_not_including_me = {plyr: SPR_of_table[plyr] for plyr in SPR_of_table if plyr != my_position}

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [9, 'H'], [5, 'D']], [[8, 'S'], [5, 'S'], [4, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

