from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


class TestFlopScenarios:

    def set_up_fill_flop_ratings(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF

    def analyse_flop(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_flop1_summary, hand_ratings_flop2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, SPR_of_table_not_including_me, am_i_in_position_to_bettor,
                     chips_detection):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                               my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                               SPR_of_table_not_including_me, my_position, chips_detection, no_players_in_pot,
                                                                               pot_size, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):


    # scenario1 3:14
    def test_bot_run_scenario1(self):
        """
        Full-ring I am OOP.

        I have top set on one-toned flush flop.
        Other flop nothing completed, and I have overpair; it is rainbow, and low cards.
        (I have two backdoor flush draw and backdoor wrap)

        I think given high SPR I should bet to see where I am, but bet for sure.

        Codewise:
        - top set on one-toned flush board and other board rainbow with any two backdoor flush/wrap draws/overpair;
        since a board pair would not be terrible.
        No one bet before you -> BET, or CALL a bet.
        """
        my_position = 2
        num_list = [12, 10, 10, 9, 5, 2]
        suit_list = ['C', 'H', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        flop1, flop2 = [[8, 'S'], [3, 'H'], [2, 'C']], [[10, 'S'], [7, 'D'], [3, 'S']]
        pot_size = 2.4
        chips_detection = {2: False, 3: True, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 11.67
        SPR_of_table_not_including_me = {3: 17.97, 4: 12.54, 5: 5.6, 6: 4.67, 1: 11.23}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

# scenario1 10:04
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        I am IP full ring, one person bets before me, SPR is quite high.

        Should I raise and get it in? I think so given my hand;
        nut house one board, other board two pair with top pair (CRUCIALLY top pair is A).
        Pretty tough to have me beat on both, and when board pair 99% people will play that board.

        SPR of opp is 7ish, so just get it in, any higher SPR I would call.

        But call isn't terrible, I just think it's a good spot to raise and get it in.

        Other flop I have nut house with 5 overs. it is 10 10 2 so he probably has lots of overs too
        but the fact that I have a nut house already is big.

        Look at what he has, I was in very good shape to 3/4 him.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario1 23:47 / 24:17
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        I am IP full ring, one person bets before me, SPR is quite high.

        Should I raise and get it in? I think so given my hand;
        nut house one board, other board two pair with top pair (CRUCIALLY top pair is A).
        Pretty tough to have me beat on both, and when board pair 99% people will play that board.

        SPR of opp is 7ish, so just get it in, any higher SPR I would call.

        But call isn't terrible, I just think it's a good spot to raise and get it in.

        Other flop I have nut house with 5 overs. it is 10 10 2 so he probably has lots of overs too
        but the fact that I have a nut house already is big.

        Look at what he has, I was in very good shape to 3/4 him.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario1 36:33
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        I should be calling given SPR and my hand.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario1 51:32
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        COnsider calling? I don't have much on other board.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario1 57:32
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        SHould defo bet IP.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario1 58:42 / 59:08
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        SHould defo bet IP.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


# scenario1 1:05:34
    def test_bot_run_scenario2(self):
        """
        TODO: add the timestamp, I have not added it.
            below is a copy and paste from previous scenario above

        Nut flush draw on both flops; both completed, and I have second nut straight on one flop.
        SHould CALL or BET for sure.
        """
        my_position = 4
        num_list = [14, 14, 6, 4, 3, 2]
        suit_list = ['S', 'D', 'D', 'S', 'S', 'S']
        big_blind = 0.4

        flop1, flop2 = [[9, 'C'], [6, 'H'], [4, 'C']], [[14, 'H'], [12, 'C'], [8, 'D']]
        pot_size = 7.2
        chips_detection = {3: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 5
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 8, 5: 16.15, 6: 21.37, 1: 0.0, 2: 20.81}
        am_i_in_position_to_bettor = False
        extra_information = {}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list,
                                                                                                        flop1, flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       no_players_in_pot, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor, chips_detection)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition