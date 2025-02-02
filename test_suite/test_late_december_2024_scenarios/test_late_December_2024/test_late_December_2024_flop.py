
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
                     no_players_in_pot,total_pot_including_bets):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2 = {}, {}
        my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2 = {}, {}
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                                                my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                                                hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets)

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

    # Late December 2024 - 'scenario2_flop_trips_with_nut_flush_ob'
    def test_scenario2(self):
        """
        I have trips one board (one overcard or however many) and nut flush on other board.
        If I have massive aggression I will fold. But I will be the first bettor if no one bet.
        I may call a raise if SPR >= 4 I think.
        """
        guy_to_right_bet_size = 0
        pot_size = 30
        total_pot_including_bets = 30
        my_position = 5
        num_list = [14, 14, 11, 6, 6, 5]
        suit_list = ['D', 'H', 'D', 'H', 'D', 'D']
        big_blind = 2

        flop1, flop2 = [[13,'H'], [12,'C'], [3,'H']], [[11,'C'], [11,'H'], [8,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 0, 2: 20, 3: 9.8, 4: 0, 5: 0, 6: 6.5}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # Late December 2024 - 'scenario3_flop_turn_top_two_with_ace_and_nut_flush_draw_nut_wrap_ob'
    def test_scenario3(self):
        """
        I have top two pair with ace one board, and nut flush draw nut wrap AKQJ10 other board.
        No matter 3 way or full ring, call a BET or BET myself.
        """
        guy_to_right_bet_size = 0
        pot_size = 30
        total_pot_including_bets = 30
        my_position = 5
        num_list = [14, 11, 10, 8, 7, 3]
        suit_list = ['C', 'C', 'D', 'S', 'C', 'C']
        big_blind = 2

        flop1, flop2 = [[14,'D'], [10,'S'], [5,'S']], [[13,'C'], [12,'D'], [4,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 0, 2: 20, 3: 9.8, 4: 0, 5: 0, 6: 6.5}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # Late December 2024 - 'scenario4_monster_draw_plus_weak_draw_someone_bet_flop_SPR_4_above_call'
    def test_scenario4(self):
        """
        I have nut wrap and nut flush draw on one board, and a weak draw on another.
        I think it is worth a call on the flop if SPR >= 4, and it has just been bet only.

        Can extend this to monster draw (nut flush + nut wrap) + anything rated on other board.
        """
        guy_to_right_bet_size = 10
        pot_size = 30
        total_pot_including_bets = 30
        my_position = 6
        num_list = [14, 13, 11, 10, 9, 3]
        suit_list = ['C', 'H', 'C', 'D', 'C', 'D']
        big_blind = 2

        flop1, flop2 = [[11,'H'], [8,'H'], [2,'D']], [[12,'C'], [8,'C'], [3,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 0, 2: 20, 3: 9.8, 4: 0, 5: 0, 6: 6.5}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # Late December 2024 - 'scenario5_for_reference_only'
    def test_scenario5(self):
        """
        I have top set and nut flush draw on one board (where straight not completed).
        And something weak or anything rated on other flop.

        In the vid it is not exactly top set, but it is middle set with top pair.
        LATER: consider rating this as top set - I think NOT for now, because if someone is willing
        to get it in with you, chances are good that they do have top set.
        """
        guy_to_right_bet_size = 0
        pot_size = 30
        total_pot_including_bets = 30
        my_position = 6
        num_list = [14, 14, 12, 7, 6, 4]
        suit_list = ['H', 'S', 'H', 'D', 'C', 'S']
        big_blind = 2

        flop1, flop2 = [[14,'H'], [7,'S'], [5,'S']], [[10,'H'], [8,'S'], [6,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 0, 2: 20, 3: 9.8, 4: 0, 5: 0, 6: 6.5}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # Late December 2024 - 'scenario6_nut_straight_closed_and_nut_wrap_plus_flush_draw_ob.mov'
    def test_scenario6(self):
        """
        Nut straight closed on one flop (with flush draw but not necessary).
        Other flop I have nut wrap with flush draw - non-nut flush draw.

        ****My bot already bets, but does not check raise - but in real list I check raised and
        wont everything heads up.******
        """
        guy_to_right_bet_size = 0
        pot_size = 30
        total_pot_including_bets = 30
        my_position = 1
        num_list = [13, 11, 10, 8, 7, 6]
        suit_list = ['H', 'H', 'S', 'H', 'H', 'S']
        big_blind = 2

        flop1, flop2 = [[9,'S'], [6,'H'], [3,'S']], [[5,'H'], [4,'H'], [3,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = {1: 24, 2: 20, 3: 5, 4: 0, 5: 0, 6: 11}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert check_raise_hand_condition
