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
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                my_SPR, my_SPR_before_any_betting, extra_information,
                                                                                has_it_been_three_bet, SPR_of_table, my_position, player_plaques,
                                                                                no_players_in_pot, pot_size, total_pot_including_bets, am_i_in_position_to_bettor)

        return action_on_flop, check_raise_hand_condition


class TestScenarios(TestFlopScenarios):

    # 00:29
    # bot_run22 - scenario1
    def test_bot_run_scenario1(self):
        """
        Added 14 to be both 1 and 14 for the made straight, now it is detecting it.
        """
        guy_to_right_bet_size = 0
        pot_size = 32.17
        total_pot_including_bets = 32.17
        my_position = 5
        num_list = [14, 13, 11, 10, 7, 5]
        suit_list = ['D', 'S', 'D', 'D', 'C', 'S']
        big_blind = 0.6

        flop1, flop2 = [[14,'S'], [11,'C'], [2,'D']], [[4,'S'], [3,'C'], [2,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 3.3
        my_SPR_before_any_betting = 3.3
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'blue', 3: 'blue', 4:'pink', 5:None, 6: None}
        SPR_of_table = {1:0, 2: 0.4, 3: 1.3, 4: 0, 5:3.3, 6: 0.8}
        no_players_in_pot = 5
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 2:10
    # bot_run22 - scenario2_strong_weak_draw
    def test_bot_run_scenario2(self):
        """
        Still not sure why but bot bets/raises a bet with strong/weak draw.
        I am in position to be fair, but it should not be raising.

        I think it may be the SPR! - it detects low SPR for opps and goes with it.
        So I am now logging SPR of opps.And also crucially,

        ADDING: I had AKQJ10 on any board as strong draw, but it is clearly not if not rainbow baord.
        So if rainbow then I rate it a storng draw.
        If non-rainbow, I rate it a strong draw if I have the flush draw as well.
        """
        guy_to_right_bet_size = 2.4
        pot_size = 2.4
        total_pot_including_bets = 9.07
        my_position = 4
        num_list = [12, 11, 10, 6, 5 , 3]
        suit_list = ['D', 'H', 'S', 'S', 'S', 'C']
        big_blind = 0.6

        flop1, flop2 = [[13,'S'], [5,'H'], [4,'H']], [[14,'C'], [13,'C'], [4,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 9
        my_SPR_before_any_betting = 45
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'pink', 4:None, 5:'grey', 6: 'grey'}
        SPR_of_table = {1:7, 2: 0, 3: 2, 4: 9, 5:0, 6: 0}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 9:08
    # bot_run22 - scenario3_trips_lower_card_paired_detected but not rated
    def test_bot_run_scenario3(self):
        """
        Trips (lower card paired) is detected before any code change, but it is just not rated!
        I'm not sure what to rate it tbh.
        But perhaps I don't have to. And just reply on the play in board_paired_on_flop().

        Nothign to do here, I like the bet when I have trips.
        In game the bot DID NOT detect the three bet the guy to my left raised.

        But that is a separate issue that I am looking into.
        I like the BET when it was checked to me and I am IP; with just one person ahead of me.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 4
        num_list = [14, 12, 9, 8, 4, 2]
        suit_list = ['C', 'H', 'D', 'H', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'S'], [4,'C'], [4,'D']], [[12,'S'], [10,'C'], [5,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 55
        my_SPR_before_any_betting = 55
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'blue', 3: None, 4:None, 5:None, 6: 'grey'}
        SPR_of_table = {1:17, 2: 35, 3: 0, 4: 55, 5:75, 6: 0}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'CALL'
        assert not check_raise_hand_condition

    # 15:36
    # bot_run22 - scenario5 trips lower card paired but last trip card on other flop
    def test_bot_run_scenario4(self):
        """
        I have trips with lower card paired and the last trip card is on the other flop.

        So I only lose to over-house which is unlikely.
        I should bet, and it does in game, just adding this scenario here to see what is
        being detected so it is not just by luck, and I should bet from ANY position.

        It is not detected as something different to just trips - it should be.
        And it should bet from any position. Not sure what to do if raised, I think FOLD. There are
        better spots, but if something decent on other board then continue.
        """
        guy_to_right_bet_size = 0
        pot_size = 13.5
        total_pot_including_bets = 13.5
        my_position = 5
        num_list = [13, 13, 11, 8, 7, 4]
        suit_list = ['C', 'D', 'S', 'H', 'S', 'S']
        big_blind = 0.6

        flop1, flop2 = [[10,'C'], [8,'S'], [7,'C']], [[12,'D'], [8,'D'], [8,'C']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 7
        my_SPR_before_any_betting = 7
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'blue', 3: 'blue', 4:'grey', 5:None, 6: None}
        SPR_of_table = {1:0, 2: 1.8, 3: 5, 4: 0, 5:7, 6: 12}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 17:27
    # bot_run22 - scenario6
    def test_bot_run_scenario6(self):
        """
        BET was not detected for some reason, so I am logging player_plaques now.

        I am also adding an extra check where if pot_size != total_pot_including bets,
        then set guy_to_right_bet_size to pot_size.
        Caveat is if someone is all in, i.e. one player plaque is pink, the pot_size
        is in a different position I believe so then don't use this detection.
        """
        guy_to_right_bet_size = 7.2
        pot_size = 7.2
        total_pot_including_bets = 14.4
        my_position = 4
        num_list = [12, 10, 9, 7, 6, 4]
        suit_list = ['C', 'H', 'C', 'D', 'H', 'S']
        big_blind = 0.6

        flop1, flop2 = [[11,'C'], [7,'S'], [3,'H']], [[14,'C'], [10,'C'], [3,'S']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 13
        my_SPR_before_any_betting = 13
        has_it_been_three_bet = False
        player_plaques = {1:'orange', 2: 'grey', 3: 'grey', 4:None, 5:None, 6: None}
        SPR_of_table = {1:2, 2: 0, 3: 0, 4: 13, 5:0, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 18:49
    # bot_run22 - scenario7
    def test_bot_run_scenario7(self):
        """
        V IMP:

        If I am last or second last to act.
        One board straight is completed, and I have strong draw on other board,
        if it is checked to me -> BET

        Later, add the same if board is paired or flush completed, if checked to me
        and I have strong draw on other flop -> BET

        I am not in the hand in this scenario, but I am looking at GOSOHARD's hand.
        So let's pretend I am him.

        ACTUALLY IN THIS HAND I HAVE MONSTER DRAW ON BOTH BOARDS - AND I TOTALLY AGREE.
        ADDING:
        In fact, on flop1 I also want to add that if I have top two pairs above 10, and nut flush draw,
        (I think with straight completed).
        Should rate this monster too.

        But I should code up made up scenarios for the above, and see if it plays as I say as a semi-bluff.
        """
        guy_to_right_bet_size = 0
        pot_size = 5.1
        total_pot_including_bets = 5.1
        my_position = 6
        num_list = [14, 13, 11, 9, 4, 2]
        suit_list = ['C', 'H', 'S', 'C', 'H', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'H'], [11,'H'], [10,'S']], [[12,'D'], [10,'C'], [7,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 6
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4:'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:5, 6: 6}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 18:49
    # bot_run22 - scenario7.5 continuation from above
    def test_bot_run_scenario7_5(self):
        """
        V IMP: SEMI-BLUFFING IN POSITION

        If I am last or second last to act.
        One board straight is completed, and I have strong draw on other board,
        if it is checked to me -> BET

        Later, add the same if board is paired or flush completed, if checked to me
        and I have strong draw on other flop -> BET

        I am not in the hand in this scenario, but I am looking at GOSOHARD's hand.
        So let's pretend I am him.

        BELOW SCENARIO IS MADE UP, BUT CLOSE TO WHAT IS ON VIDEO.
        I basically changed it so that he has nut wrap on second flop1 rainbow,
        And just top two on first flop where straight completed.

        ADDING: Can simplify this a lot - if I have monster draw on one flop, checked to me in position,
        if other flop completed -> BET.

        Added it to straight completed, flush completed or board paired;
        if checked to me in position and i have monster draw on OB, then I bet.
        """
        guy_to_right_bet_size = 0
        pot_size = 5.1
        total_pot_including_bets = 5.1
        my_position = 6
        num_list = [14, 13, 11, 9, 4, 2]
        suit_list = ['C', 'H', 'S', 'C', 'C', 'D']
        big_blind = 0.6

        flop1, flop2 = [[14,'H'], [11,'H'], [10,'S']], [[12,'D'], [10,'C'], [7,'H']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 6
        my_SPR_before_any_betting = 6
        has_it_been_three_bet = False
        player_plaques = {1:'grey', 2: 'grey', 3: 'grey', 4:'grey', 5:'blue', 6: None}
        SPR_of_table = {1:0, 2: 0, 3: 0, 4: 0, 5:5, 6: 6}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        # breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition

    # 20:19
    # bot_run22 - scenario8
    def test_bot_run_scenario8(self):
        """
        It was betting in the bot but now it checks here.

        I have changed quite a few things so leave it for now.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 2
        num_list = [14, 12, 11, 9, 9, 4]
        suit_list = ['H', 'D', 'D', 'H', 'C', 'C']
        big_blind = 0.6

        flop1, flop2 = [[10,'S'], [3,'S'], [2,'S']], [[14,'D'], [9,'S'], [4,'D']]
        extra_information = {}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 50
        my_SPR_before_any_betting = 50
        has_it_been_three_bet = False
        player_plaques = {1:None, 2: None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:35, 2: 50, 3: 0, 4: 12, 5:30, 6: 0}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = False

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = self.set_up_fill_flop_ratings(num_list, suit_list, flop1, flop2, my_position, extra_information)

        action_on_flop, check_raise_hand_condition = self.analyse_flop(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor)
        breakpoint()
        assert action_on_flop == 'BET'
        assert not check_raise_hand_condition
