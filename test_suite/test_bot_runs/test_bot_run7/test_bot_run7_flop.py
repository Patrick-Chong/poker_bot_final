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
                     no_players_in_pot, total_pot_including_bets):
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

    # bot_run7 - scenario1_nut_flush_both_boards_nut_wrap_one_and_top_pair_ob
    # 00:00 -> 1:04
    def test_bot_run_scenario1(self):
        """
        I have a monster draw + weak draw on flop, but my hand is actually very strong;
        I have same nut flush draw on both boards, and nut wrap on one, and on
        the other top pair.

        Definitely a check raise/get it in situation on flop.
        """
        guy_to_right_bet_size = 0
        pot_size = 18
        total_pot_including_bets = 18
        my_position = 5
        num_list = [14, 13, 12, 11, 9, 6]
        suit_list = ['H', 'H', 'S', 'D', 'S', 'C']
        big_blind = 2

        flop1, flop2 = [[10,'H'], [9,'H'], [5,'D']], [[11,'H'], [5,'H'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 10
        my_SPR_before_any_betting = 10
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5:None, 6: None}
        SPR_of_table = {1:4.5, 2: 9, 3: 9, 4: 1.3, 5:10, 6: 9.3}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert check_raise_hand_condition

    # bot_run7 - scenario2_nut_flush_draw_with_good_pot_odds
    # 1:10 -> 2:20
    def test_bot_run_scenario2(self):
        """
        In the real scenario, someone bet very tiny, but let's assume they bet
        normal amount, and there were a few callers behind.
        I would want to call in this particular situation, as I am
        drawing to the sole nuts on one board. And SPR is quite high, even
        after calling the bet.

        Let's assume there were 3 callers.

        Important that I am last or second last to act!!! Otherwise could get
        check raised - make this strict.**
        """
        guy_to_right_bet_size = 10
        pot_size = 16.2
        total_pot_including_bets = 56.2
        my_position = 1
        num_list = [13, 8, 8, 7, 4, 2]
        suit_list = ['S', 'H', 'C', 'D', 'S', 'H']
        big_blind = 2

        flop1, flop2 = [[14,'S'], [11,'H'], [9,'S']], [[10,'H'], [10,'S'], [6,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 2
        my_SPR_before_any_betting = 11
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'orange', 3: 'green', 4: 'green', 5:'grey', 6: 'green'}
        SPR_of_table = {1:10.5, 2: 11, 3: 6, 4: 1.5, 5:9.6, 6: 1.1}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run7 - scenario3_nut_flush_draw_some_wrap_noth_completed_ob
    # 6:36 -> 6:57
    def test_bot_run_scenario3(self):
        """
        The idea here is that I have monster draw on one board; nut flush draw with some wrap
        for example, I have position, and SPR's are high.
        It was bet, so it is worth calling just purely on SPR.

        Something worth adding/amending later maybe is what I have on other board.
        For now I just check that it is not complete.
        """
        guy_to_right_bet_size = 2.
        pot_size = 6.3
        total_pot_including_bets = 8.4
        my_position = 6
        num_list = [14, 13, 9, 5, 4, 2]
        suit_list = ['S', 'S', 'C', 'S', 'C', 'H']
        big_blind = 2

        flop1, flop2 = [[9,'S'], [6,'H'], [4,'H']], [[12,'D'], [4,'S'], [3,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 29
        my_SPR_before_any_betting = 32
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: 'grey', 3: 'grey', 4: 'grey', 5:'grey', 6: 'orange'}
        SPR_of_table = {1:32, 2: 0, 3: 0, 4: 0, 5: 0, 6: 27}
        no_players_in_pot = 2

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run7 - scenario4_middle_set_straight_made_have_something_ob
    # 10:18 -> 11:44
    def test_bot_run_scenario4(self):
        """
        SPR's are very high, I have middle set on one board where straight is completed
        (it has a flush draw on it too, I think this is relevant).
        And other board is not completed, but I have some flush draw and top pair.

        Also importantly, I have relative position, as guy to my left bet,
        and there were some callers inbetween.

        Idea here is that if flush completes or board pairs on board where straight
        is completed, odds are that everyone will slow down, unless they have the
        nut flush if it comes in.
        And I get to see an extra card with my set if flush completes.

        I want to have something on other board, like any flush, any two pair,
        any straight or wrap draw, any set. Otherwise not worth running this play.

        N.B. to run this play I want enough SPR to have a full pot size bet
        on the river, assuming bet calls on each street - roughly because may be
        more players in pot.
        So I want my_SPR >= 9.
        """
        guy_to_right_bet_size = 6.3
        pot_size = 6.3
        total_pot_including_bets = 18.9
        my_position = 3
        num_list = [13, 10, 10, 7, 2, 2]
        suit_list = ['S', 'H', 'D', 'C', 'S', 'H']
        big_blind = 2

        flop1, flop2 = [[13,'H'], [8,'H'], [5,'D']], [[11,'C'], [10,'C'], [8,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 11
        my_SPR_before_any_betting = 32
        has_it_been_three_bet = False
        player_plaques = {1:'green', 2: 'grey', 3: None, 4: 'orange', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:5, 2: 0, 3: 11, 4: 12, 5: 0, 6: 0}
        no_players_in_pot = 3

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # bot_run7 - scenario5_trips_both_boards_one_top_paired_one_bottom_paired
    # 12:03 -> end_of_vid
    def test_bot_run_scenario5(self):
        """
        I have trips on both flops, and is top paired and one is bottom paired.

        # bot_run7 scenario5 trips on both boards, one top card paired and other non-top card paired
        # To generalise this scenario, let's say if trips both boards, then bet if not bet.
        # If bet, call. If three bet, only call if you have top card paired trips with 3 or more overs.
        """
        guy_to_right_bet_size = 0
        pot_size = 5.4
        total_pot_including_bets = 5.4
        my_position = 6
        num_list = [14, 13, 11, 11, 5, 4]
        suit_list = ['D', 'H', 'S', 'C', 'S', 'D']
        big_blind = 2

        flop1, flop2 = [[14, 'H'], [14, 'H'], [6, 'D']], [[6, 'C'], [4, 'C'], [4, 'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 40
        my_SPR_before_any_betting = 40
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: 'blue', 5: 'blue', 6: None}
        SPR_of_table = {1: 20, 2: 20, 3: 20, 4: 20, 5: 5, 6: 40}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        flop1,
                                                                                                        flop2,
                                                                                                        my_position,
                                                                                                        extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOF,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition