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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor):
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
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # bot_run13 - scenario1_strong_weak_draw_last_to_act_checked_to_me
    def test_bot_run_scenario1(self):
        """
        This is very similar to bot_run12_flop - scenario2_strong_draw_and_weak_draw_in_position_full_ring

        ADDING:
        Except here I am adding that 11, 10, 8    ; if I have 10 9 in my hand or 11 9.
        I will add that as a straight draw, even though the straight is completed!

        And if MY straight completes, e.g. 7 hits on the turn.
        Then I will correctly have a non-nutted straight. :)

        Note that I DON'T WANT TO BET in this case, after some thought.
        Better to take free card if I have straight draw on both flops.
        can reconsider later but I think take free card for now.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 6
        num_list = [14, 12, 11, 7, 6, 5]
        suit_list = ['C', 'D', 'S', 'C', 'D', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'S'], [10,'S'], [8,'H']], [[10,'D'], [9,'H'], [4,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4:'blue', 5:'blue', 6: 'blue'}
        SPR_of_table = {1:1, 2: 7, 3: 7, 4: 20, 5:4, 6: 20}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 3:21 -> 4:25
    # bot_run13 - scenario2_nut_straight_nut_wrap_on_non_rainbow_boards
    def test_bot_run_scenario2(self):
        """
        I have nut straight on one flop and nut wrap on the other,
        but actually the other straight is completed.
        flop is 5 8 9 and I have 12, 11, 10.

        ADDING;
        Changed three_card_wrap_combis so it doesn't nullify if a straight is already completed.
        Can nullify this elsewhere.
        """
        guy_to_right_bet_size = 10
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 5
        num_list = [14, 12, 11, 10, 8, 4]
        suit_list = ['S', 'S', 'D', 'C', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'H'], [9,'H'], [7,'S']], [[9,'S'], [8,'H'], [5,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4:'blue', 5:None, 6: None}
        SPR_of_table = {1:6, 2: 7, 3: 20, 4: 6, 5:17, 6: 0.3}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 4:48
    # bot_run13 - scenario3_trips_top_card_paired_second_last_to_act_checked_to_me_noth_complete_ob
    def test_bot_run_scenario3(self):
        """
        Few things:
        - I didn't have nut house inside the board_paired flop, which it's supposed to be
        so it didn't hit this as it should. So I've moved it inside now just like on turn.

        But it still checks even when running through, made some small tweaks to where I
        have nu house one board and nothing on other board, but other board not complete.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 4
        num_list = [10, 8, 7, 7, 6, 2]
        suit_list = ['H', 'C', 'S', 'D', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[8,'D'], [8,'H'], [2,'D']], [[11,'H'], [6,'D'], [3,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 117
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: 'blue', 4:None, 5:None, 6: None}
        SPR_of_table = {1:6, 2: 7, 3: 20, 4: 6, 5:17, 6: 0.3}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 10:28
    # bot_run13 -
    def test_bot_run_scenario4(self):
        """
        I actually mis-handles the logic for trips_not_shared in general, corrected now, I should not have bet in this
        position even though it worked.

        GENERAL note: if I am last or second last to act, and have something decent or even small
        on other board, then it is worth betting as a semi-bluff.
        But not with this many players in pot like in this scenario, especially not if I am
        not second or last to act.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 3
        num_list = [14, 10, 6, 5, 2, 2]
        suit_list = ['S', 'H', 'H', 'S', 'H', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13,'C'], [13,'D'], [10,'C']], [[13,'H'], [12,'S'], [11,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:22, 2: 9, 3: 17, 4: 6, 5:6, 6: 2}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 11:10
    # bot_run13 - top_set_noth_complete_and_weaker_draw_ob_both_flops_one_toned
    def test_bot_run_scenario5(self):
        """
        Two things to do:
        1) Should get it in top set nothing completed one toned + anything_rated_on_other even if weak (especially if one toned flops)
        2) Check on turn why I folded, on one turn I had top set nothing completed, even though
        it is two-toned, at my SPR, I should definitely have called.
        Bet was 2.63 into 32.40, but even real bet I think I should call.
        Especially given other turn was not completed; I have overpair and inside straight draw
        and one pair.

        N.B. Corrected fake bet detector, the guy went all in, which is a pink plaque, the
        fake bet detector was only looking for orange, but corrected now!

        ADDING: inside straight draw + overpair + one toned board => weak draw!
        ADDING: If top_set_noth_complete + weak draw and BOTH flops are one_toned -> GET IT IN.
        """
        guy_to_right_bet_size = 14.4
        pot_size = 14.4
        total_pot_including_bets = 3.6
        my_position = 1
        num_list = [13, 13, 12, 9, 8, 7]
        suit_list = ['C', 'H', 'H', 'H', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'S'], [8,'D'], [3,'H']], [[13,'D'], [5,'S'], [4,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 5
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = True
        player_plaques = {1:None, 2:None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 12:54
    # bot_run13 - scenario6_top_two_pair_dry_board_with_top_pair_ace_ob_one_toned_straight
    def test_bot_run_scenario6(self):
        """
        Both boards are dry (actually one is one_toned straight with two gaps),
        I have top two one board Q 6 ; and top pair of ace other board.

        I think a bet is in order if <= 1 person ahead of me.

        ADDING;
        - top two pair one board, and other board pair of ace.
        - Or top two pair with ace one board, and other board two pair
        Should BET.
        (N.B. this would be in the main flop analysis function where nothing is completed)

        Not sure I want to continue if someone bets though. Since my hand can be hugely dominated it is one
        where I want to be aggressor and in position. Unless I hit house on turn, the plan is NOT for
        this to be a big pot.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 6
        num_list = [14, 12, 10, 9, 6, 3]
        suit_list = ['S', 'C', 'C', 'H', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14,'D'], [7,'C'], [4,'H']], [[12,'S'], [6,'H'], [2,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: 'blue', 4:'blue', 5:'blue', 6: 'blue'}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


    # 15:14
    # bot_run13 - scenario7_monster_draw_both_flops_nut_flush_same_suit_both_flops
    def test_bot_run_scenario7(self):
        """
        It bets now after some shuffling of the code;
        issue was that it was hitting one of the vid scenarios; these should not be in their own
        function; they should be added to the completed functions or non-completed functions.

        DONE: moved the vid scenarios out of its own function and into the non-completed main analyse flop function
        or one of the completed functions like board pair or flush completed.
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 4
        num_list = [14, 13, 11, 8, 8, 2]
        suit_list = ['H', 'C', 'H', 'S', 'D', 'C']
        big_blind = 0.6

        flop1, flop2 = [[14,'C'], [13,'S'], [10,'C']], [[12,'C'], [11,'D'], [6,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 18
        my_SPR_before_any_betting = 18
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: 'blue', 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 6

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


    # 18:52
    # bot_run13 - scenario8_second_set_kings_noth_complete_one_flop_board_paired_low_ob
    def test_bot_run_scenario8(self):
        """
        I have second set (kings) nothing completed on one board, and other board is low card paired.
        Checked to me in position, SPR is very high -> BET! as semi-bluff

        ADDED: small exploit at the end of the board_paired function on flop.

        N.B. Could add more scenario like if I am OOP, but I don't want that.
        Let's keep it 'tight' where I am maximising my play to the best.
        It feels sloppy if I am not last or second last to act to bet with a semi-bluff.
        At least for now.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 6
        num_list = [13, 13, 7, 6, 4, 3]
        suit_list = ['S', 'H', 'C', 'S', 'D', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'C'], [13,'D'], [7,'S']], [[11,'S'], [4,'H'], [4,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: 'blue', 4:'blue', 5:'blue', 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 5

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets)

        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition


     # 19:43
    # bot_run13 - scenario9_AKQJ10_wrap_both_flops_both_rainbow_flops
    def test_bot_run_scenario9(self):
        """
        I have AKQJ10 wrap on both flops and no flush draws on both flop.
        I check when bot plays, but I think I should bet for sure, especially if board is non-flush draw.
        Can extend this to NUT WRAPS!!! Doesn't need to be just AKQJ10

        ADDING: if nut wraps both boards, and both are rainbow -> BET if no one bet and call any sort of bet.

        Creating another scenario below this function with:
        I think I should bet if I have the flush draw and there is flush on board, if I have nut wrap on both.
        Especially if I am last or second last to act!
        Otherwise, check is right.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 3
        num_list = [13, 12, 11, 10, 3, 2]
        suit_list = ['H', 'C', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'C'], [12,'S'], [6,'H']], [[14,'S'], [11,'C'], [3,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # Continuation from scenario9 above
    # bot_run13 - scenario9_5_nut_wrap_both_boards_and_flush_draw_if_one_avail
    def test_bot_run_scenario9_5(self):
        """
        I think I should bet if I have nut wrap on both flops and the flush draw and there is flush on board.
        Especially if I am last or second last to act!
        Otherwise, check is right.

        (R)!!!
        KEEP IN MIND THE RULE ABOUT BETTING DRAWS OOP:
        - if I am last to act I can be more aggro with draws.
        The less I am in position better to take a free card and get there THEN bet!!!
        Because with the former there is more fold equity.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 3
        num_list = [13, 12, 11, 10, 3, 2]
        suit_list = ['H', 'C', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'C'], [12,'C'], [6,'H']], [[14,'S'], [11,'C'], [3,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 25:04
    # bot_run13 - scenario10
    def test_bot_run_scenario10(self):
        """
        I am second last to act, board paired one flopped, checked to me.
        I have top set on other board nothing completed -> BET.
        """
        guy_to_right_bet_size = 0
        pot_size = 3
        total_pot_including_bets = 3
        my_position = 3
        num_list = [13, 12, 11, 10, 3, 2]
        suit_list = ['H', 'C', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'C'], [12,'C'], [6,'H']], [[14,'S'], [11,'C'], [3,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 20
        my_SPR_before_any_betting = 20
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
