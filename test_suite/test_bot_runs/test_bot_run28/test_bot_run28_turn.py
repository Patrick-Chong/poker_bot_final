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

    # 09:33
    # bot_run28_scenario1 nut straight one turn other turn second set
    def test_bot_run_scenario1(self):
        """
        I turned nut straight one board and had second set on other turn and other turn not completed.

        It was checking, because it didn't detect the nut straight that i had because some stuff was
        pointed to the wrong thing in fill_my_hand_turn... but corrected now.
        """
        guy_to_right_bet_size = 9
        pot_size = 9
        total_pot_including_bets = 18
        my_position = 3
        num_list = [11, 9, 9, 7, 6, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14,'C'], [12,'H'], [9,'D'], [3, 'C']], [[14,'D'], [8, 'S'], [7,'S'], [5,'D']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 3
        my_SPR_before_any_betting = 4
        has_it_been_three_bet = True
        player_plaques = {1:'grey', 2: 'orange', 3: None, 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:0, 2: 4, 3: 4, 4: 0, 5:0, 6: 0}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'H'], [9,'D'], [3, 'C']], [[14,'D'], [8, 'S'], [7,'S']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # 10:35
    # bot_run28_scenario2 - same issue as scenario1 above but fixed now
    def test_bot_run_scenario2(self):
        """
        Same as above, wasn't detecting straight on second turn because something was pointing at something
        wrong, but corrected now!
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [14, 11, 9, 4, 3, 2]
        suit_list = ['S', 'H', 'H', 'C', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[13,'H'], [12,'C'], [8,'C'], [4, 'S']], [[14,'D'], [6, 'S'], [5,'H'], [2,'C']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:20, 2: 14, 3: 14, 4: 20, 5:0, 6: 20}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12,'H'], [9,'D'], [3, 'C']], [[14,'D'], [8, 'S'], [7,'S']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


    # 20:00
    # bot_run28_scenario3 inside straight draw nut flush draw turn1, wrap on rainbow turn2 ob
    def test_bot_run_scenario3(self):
        """
        This scenario didn't exactly happen in the vid, but if opp bet OOP to me and i have a decent draw,
        I should definitely  call, with SPRs of both me and opp around 5-6.
        And we are heads up**

        But bot folds at the moment.

        I think I need to give more weight to wrap draws for sure - it is so disguised and if SPR is perfect,
        I should call, implied odds on river are HUGE.
        But only do this for wrap on rainbow board, no straight draws or wrap on non-rainbow board.
        As only one card to come you need decent equity.
        """
        guy_to_right_bet_size = 10.8
        pot_size = 10.8
        total_pot_including_bets = 10.8
        my_position = 6
        num_list = [14, 9, 8, 7, 6, 2]
        suit_list = ['H', 'H', 'D', 'C', 'S', 'C']
        big_blind = 0.6

        turn1, turn2 = [[11,'S'], [9,'C'], [4,'H'], [3, 'H']], [[13,'H'], [10, 'D'], [8,'S'], [5,'C']]
        extra_information = {'i_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 6
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4: None, 5:None, 6: None}
        SPR_of_table = {1:10, 2: 0, 3: 0, 4: 0, 5:0, 6: 6}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9,'C'], [4,'H'], [3, 'H']], [[10, 'D'], [8,'S'], [5,'C']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # 26:33
    # bot_run28_scenario4  turned nut straight one turn and weak nut straight small pair other board nothing complete IP
    def test_bot_run_scenario4(self):
        """
        Added scenario where nnothing completed one turn and other turn I made nut straight, and nothing completed ob.
        If I am IP checked to me -> BET
        """
        guy_to_right_bet_size = 0
        pot_size = 4
        total_pot_including_bets = 3
        my_position = 4
        num_list = [13, 12, 11, 7, 6, 6]
        suit_list = ['H', 'H', 'D', 'C', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'H'], [9, 'D'], [7, 'S'], [2, 'D']], [[10, 'H'], [9, 'C'], [8, 'H'], [7, 'D']]
        extra_information = {'checked_on_flop': True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 25
        my_SPR_before_any_betting = 25
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'blue', 3: 'blue', 4: None, 5: None, 6: None}
        SPR_of_table = {1: 20, 2: 20, 3: 20, 4:25, 5: 0, 6: 12}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [9, 'D'], [2, 'D']], [[9, 'C'], [8, 'H'], [7, 'D']],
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
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # 48:38
    # bot_run28_scenario5
    def test_bot_run_scenario5(self):
        """
        Small typo in calculating self.two_card_combi_completing_straight_on_turn2.
        So my nut straight wasn't being detected; corrected now.

        Changed it so that if I have nut straight and STRONGER_DRAW, then check raise all in.

        Looking at what I rate as stronger_draw, they are very strong.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 3.6
        total_pot_including_bets = 10.8
        my_position = 2
        num_list = [14, 13, 12, 6, 4, 3]
        suit_list = ['S', 'C', 'S', 'D', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[11, 'S'], [10, 'S'], [8, 'D'], [4, 'C']], [[11, 'D'], [7, 'S'], [5, 'H'], [3, 'S']]
        extra_information = {'checked_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 10
        my_SPR_before_any_betting = 28
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2:None, 3: 'orange', 4: 'grey', 5: 'green', 6: 'grey'}
        SPR_of_table = {1: 0, 2: 28, 3: 4, 4: 0, 5: 10, 6: 0}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [9, 'D'], [2, 'D']], [[9, 'C'], [8, 'H'], [7, 'D']],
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
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # 51:16
    # bot_run28_scenario6
    def test_bot_run_scenario6(self):
        """
        Weird one but I turned trips on both turned, being the aggressor on flop
        where I had the nut straight one board and nut flush draw on other.
        """
        guy_to_right_bet_size = 12
        pot_size = 12
        total_pot_including_bets = 12
        my_position = 4
        num_list = [14, 13, 8, 7, 3, 2]
        suit_list = ['D', 'H', 'C', 'C', 'C', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'H'], [14, 'C'], [5, 'H'], [4, 'S']], [[12, 'C'], [11, 'D'], [8, 'D'], [8, 'S']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 1
        my_SPR = 30
        my_SPR_before_any_betting = 30
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'blue', 4: None, 5: None, 6: None, }
        SPR_of_table = {1: 0, 2: 0, 3: 7, 4: 7, 5: 0, 6: 4}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [5, 'H'], [4, 'S']], [[12, 'C'], [11, 'D'], [8, 'D']],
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
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # 52:48
    # bot_run28_scenario7
    def test_bot_run_scenario7(self):
        """
        Hmmm not sure - I bet on the turn in play and my bot bets, but I prefer a check with the SPR being what they are.
        """
        guy_to_right_bet_size = 0
        pot_size = 10.8
        total_pot_including_bets = 10.8
        my_position = 6
        num_list = [13, 10, 9, 8, 7, 7]
        suit_list = ['S', 'H', 'H', 'C', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [12, 'D'], [11, 'S'], [2, 'D']], [[14, 'H'], [10, 'D'], [10, 'S'], [7, 'S']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 0
        my_SPR = 9
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'grey', 6: None, }
        SPR_of_table = {1: 0, 2: 0, 3: 4.5, 4: 0, 5: 0, 6: 9}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [12, 'D'], [11, 'S']], [[10, 'D'], [10, 'S'], [7, 'S']],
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
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition


    # 59:27
    # bot_run28_scenario8
    def test_bot_run_scenario8(self):
        """
        Checked on flop I hit nut straight one board and second nut straight on other.
        It was just BET before me, and I folded, should at least call if not raise.

        Issue: my second nut straight on turn2 isn't being detected.
        """
        guy_to_right_bet_size = 3.6
        pot_size = 7.2
        total_pot_including_bets = 3.6
        my_position = 4
        num_list = [13, 10, 9, 6, 4, 3]
        suit_list = ['D', 'C', 'S', 'S', 'D', 'H']
        big_blind = 0.6

        turn1, turn2 = [[10, 'S'], [7, 'C'], [5, 'H'], [3, 'S']], [[12, 'D'], [9, 'C'], [8, 'C'], [7, 'S']]
        extra_information = dict()
        no_players_to_act_ahead_of_me = 2
        my_SPR = 29
        my_SPR_before_any_betting = 29
        has_it_been_three_bet = True
        player_plaques = {1: 'blue', 2: 'blue', 3: 'orange', 4: None, 5: None, 6: None, }
        SPR_of_table = {1: 10, 2: 10, 3: 20, 4: 10, 5: 10, 6: 9}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[9, 'C'], [8, 'C'], [7, 'S']],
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
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # 01:01:01
    # bot_run28_scenario9
    def test_bot_run_scenario9(self):
        """
        Hit trips on both turns, I was aggressor on flop.
        """
        guy_to_right_bet_size = 0
        pot_size = 9
        total_pot_including_bets = 9
        my_position = 1
        num_list = [13, 8, 7, 5, 3, 2]
        suit_list = ['H', 'D', 'S', 'H', 'D', 'S']
        big_blind = 0.6

        turn1, turn2 = [[7, 'H'], [6, 'C'], [5, 'C'], [3, 'D']], [[14, 'H'], [13, 'D'], [13, 'S '], [9, 'S']]
        extra_information = {'i_bet_on_flop' : True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 8
        my_SPR_before_any_betting = 8
        has_it_been_three_bet = False
        player_plaques = {1: None, 2: None, 3: None, 4: None, 5: None, 6: None, }
        SPR_of_table = {1: 8, 2: 0, 3: 0, 4: 0, 5: 0, 6: 7}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[6, 'C'], [5, 'C'], [3, 'D']], [[14, 'H'], [13, 'S '], [9, 'S']],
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
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition