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


    # scenario1 3:22
    def test_bot_run_scenario1(self):
        """
        TODO: haven't changed the below it is from another bot run.

        I have top set one flop other flop rainbow I have two overpairs that do not complete a straight, and I fold to a bet.
        I am oop full ring but SPR's are huge.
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

# scenario1 12:37
    def test_bot_run_scenario2(self):
        """
        TODO: haven't changed the below it is from another bot run.

        I would have bet IP full-ring or short-handed but IP I would bet in real life.

        I say that, look at the hands they have, I am NOT in great shape on the turn; I should slow down, but on flop I
        dont hate a BET. And I would bet in real life.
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

# scenario1 20:33
    def test_bot_run_scenario3(self):
        """
        TODO: haven't changed the below it is from another bot run.

        I would have called in real life; and look at turn, not to be too results orientated.

        Look at the hands in the end, my second nut flush draw was good.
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


# scenario1 29:18
    def test_bot_run_scenario4(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Not sure why it is betting here.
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

    # scenario1 51:41
    def test_bot_run_scenario5(self):
        """
        TODO: haven't changed the below it is from another bot run.

        Not sure why it is betting here. SEMI bluff, I can see it; it worked too.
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


# scenario1 1:09:41
    def test_bot_run_scenario6(self):
        """
        TODO: haven't changed the below it is from another bot run.

        When SPR's are so high, I would call with lots of players behind that could call too

        Look at the turn and river. I would scoop, but I am playing for the turn to pair,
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