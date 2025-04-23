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
                     hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                     no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me, am_i_in_position_to_bettor):
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                                SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                                                                                pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run73 03:27
    def test_bot_run_scenario1(self):
        """
        This is a cautionary tale about 3-betting and getting it in without TOP set on at least one flop
        when neither flops are completed;
        I have bottom set one board with nut flush draw and bottom set other flop with some flush draw.

        ACTUALLY - IT IS BETTING BECAUSE SPR OF EVERYONE ON TABLE EXCEPT ME IS 0!!!! AS THEY WENT ALL IN.

        In this scenario it's fine, since I've already put 14.4 in the middle and someone shoved for 35.53.

        But if I only put in 3.5 for example I would want it to FOLD!!!!!
        i.e. I need to sort out the SPR_of_others_in_hand.

        ACTUALLY, EVEN IF I SET SPR TO HIGH, I AM STILL GOING ALL-IN, NEED TO CHANGE THIS.
        SHOULD NOT FOR SURE UNLESS I HAVE TOPS SET ON AT LEAST ONE BOARD.

        At MOST, I should be CALLING a 3-bet, not BETTING IT.

        NO, IT ACTUALLY FOLDS TO A 3-BET!!! NICEEE
        I missed a bracket someone with the 'and' and 'or' logic and it went all in because of that.
        """
        my_position = 2
        num_list = [14, 6, 6, 3, 3, 3]
        suit_list = ['S', 'S', 'D', 'H', 'C', 'D']
        big_blind = 0.2

        flop1, flop2 = [[14, 'D'], [10, 'D'], [6, 'H']], [[11, 'S'], [4, 'D'], [3, 'S']]
        pot_size = 3.6
        total_pot_including_bets = 71.05
        guy_to_right_bet_size = 3.6
        has_it_been_three_bet = True
        player_plaques = {2: 'orange', 3: 'pink', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'pink'}
        chips_detection = {2: True, 3: True, 4: False, 5: False, 6: False, 1: True}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 7.022222222222222
        my_SPR_before_any_betting = 7.022222222222222
        stack_tracker = {2: 25.28, 3: 0.0, 4: 0, 5: 0, 6: 0, 1: 0.0}
        SPR_of_table_not_including_me ={3: 30, 4: 30, 5: 0, 6: 0, 1: 0}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False, 'checked_on_flop': False, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True, 'my_on_river_action': 'CALL'}

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'FOLD'
        assert not check_raise_hand_condition

# bot_run73 13:10
    def test_bot_run_scenario2(self):
        """
        I have bottom set nut flush draw one flop and nothing on other, I am way OOP.
        I BET and don't hit anything on turn or river.
        I should not be betting unless I am IP OR if I have something on other flop.

        Ahh it is checking actually, I intervened and BET.

        Perfect example why I shouldn't bet mediocre hands OOP!!!!
        """
        my_position = 1
        num_list = [14, 14, 6, 5, 5, 2]
        suit_list = ['S', 'C', 'D', 'S', 'D', 'S']
        big_blind = 0.2

        flop1, flop2 = [[10, 'S'], [8, 'S'], [5, 'C']], [[13, 'H'], [11, 'D'], [6, 'S']]
        pot_size = 2.5
        total_pot_including_bets = 2.5
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'grey'}
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR = 16.416
        my_SPR_before_any_betting = 16.416
        stack_tracker = {6: 41.04, 1: 0, 2: 45.0, 3: 16.12, 4: 38.71, 5: 11.5}
        SPR_of_table_not_including_me ={6: 16.416, 1: 0.0, 2: 18.0, 3: 6.448, 4: 15.484, 5: 4.6}
        am_i_in_position_to_bettor =True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False, 'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False, 'checked_on_turn': True, 'my_on_river_action': 'BET'}
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,
                                                                       no_players_in_pot, total_pot_including_bets, SPR_of_table_not_including_me,
                                                                       am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition
