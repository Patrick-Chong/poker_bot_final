from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision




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
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot,total_pot_including_bets, am_i_in_position_to_bettor):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2 = {}, {}
        my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2 = {}, {}
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)
        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # Late December 2024 - 'scenario1_flop_and_turn'
    def test_scenario1(self):
        """
        Top two pair on both boards with ace on both boards.
        Both boards one-toned.
        I was going to say if two toned I have one of the tones then okay but leave this for now.

        3-handed, I will bet from any position as long as it has not been bet before me, if bet before me but
        not 3-bet then call.
        """
        guy_to_right_bet_size = 0
        pot_size = 30
        total_pot_including_bets = 30
        my_position = 2
        num_list = [14, 10, 9, 8, 7, 4]
        suit_list = ['C', 'H', 'S', 'C', 'C', 'C']
        big_blind = 2

        flop1, flop2 = [[14,'D'], [7,'S'], [3,'D']], [[14,'S'], [10,'D'], [7,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 13.2
        my_SPR_before_any_betting = 13.2
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1:0, 2: 13.2, 3: 5, 4: 0, 5:0, 6: 9.8}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # latest dec X10 2024 - scenario1_strong_hand_on_flop
    def test_scenario1_strong_hand_on_flop(self):
        """
        I am not in this pot but want to capture a nutted hand of one of the other players.
        """
        guy_to_right_bet_size = 0
        pot_size = 7
        total_pot_including_bets = 7
        my_position = 1
        num_list = [13, 12, 11, 10, 9, 8]
        suit_list = ['S', 'H', 'H', 'D', 'S', 'S']
        big_blind = 2

        flop1, flop2 = [[8,'H'], [7,'C'], [4,'D']], [[12,'C'], [11,'C'], [3,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        am_i_in_position_to_bettor = False
        my_SPR = 40
        my_SPR_before_any_betting = 40
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 0, 2: 3.5, 3: 6, 4: 0, 5: 0, 6: 5}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
