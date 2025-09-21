from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2, extra_information, AMHOF):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me,
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 14:23
    def test_detection_rec_scenario1(self):
        """
        Checking that I am betting; I am hu OOP.

        I was aggressor on flop with top set nothing completed on the flop.
        Still nothing completed on the turn but there is an overcard.

        Other turn straight completed on flop, nothing change don turn, and I have inside straight draw with flush draw. (ten high flush draw).
        SPR is <= 2.5; should defo be betting.

        It's checking...

        Codewise:
        - Code that I had top set noth completed on one flop, was aggressor.
        Inside straight draw with flush draw on other turn.
        SPR <= 2.5 -> BET. (Or bet regardless of SPR?)
        """
        my_position = 5
        num_list = [11, 10, 10, 4, 4, 2]
        suit_list = ['C', 'S', 'H', 'C', 'D', 'H']
        big_blind = 0.1

        turn1, turn2 = [[14, 'S'], [10, 'C'], [7, 'C'], [5, 'D']], [[11, 'D'], [9, 'D'], [7, 'H'], [3, 'H']]
        pot_size = 72
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 4
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 2.3, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [7, 'C'], [5, 'D']], [[11, 'D'], [9, 'D'], [7, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario1 15:01 & 15:19
    def test_detection_rec_scenario2(self):
        """
        We are hu and I am IP.

        I have top set on the flop nothing completed quite a dry board.
        Other flop straight is completed and it is draw heavy.

        I BET and opp called.

        Turn board pairs on the straight completing flop.
        Other turn nothing completed I still have top set; it is one toned now flush.

        SPR for me is 4, I BET and he check raises all in basically or close to it.
        (I didn't bet pot or the check raise would have been all in for me).

        Not sure to fold or call; I'm likely dead on the board pair, but on the top set I am VERY likely good and only a flush will beat me.
        Though it is K 8 4 2, where 8 came on the turn, and two diamonds; I think this would be considered two-toned even though it should not be.

        It is folding; nice if my SPR was 1.5 it would go all in which is what I'd do in real life :)))

        Plays it perfectly!
        """
        my_position = 6
        num_list = [13, 13, 13, 10, 9, 7]
        suit_list = ['H', 'C', 'D', 'S', 'C', 'H']
        big_blind = 4

        turn1, turn2 = [[10, 'H'], [9, 'S'], [6, 'H'], [6, 'S']], [[13, 'S'], [8, 'D'], [4, 'D'], [2, 'H']]
        pot_size = 72
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 1.5
        my_SPR_before_any_betting = 1.5
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 5, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: True, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [9, 'S'], [6, 'H']], [[13, 'S'], [4, 'D'], [2, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # scenario1 18:35
    def test_detection_rec_scenario3(self):
        """
        Super interesting spot.

        We are hu and I am IP.

        I was aggressor on the flop with two pair on dry flop.
        Other flop is draw heavy and I just have top pair (and backdoor flush draw).
        Note that the top two pair's top pair are on both flops! (So top set is not possible).

        On the turn I still have top two pair, board is slightly wetter.
        On other turn straight completes, and I have second nut flush draw with top pair; with inside straight draw to non-nut but obvious straight.

        Opp checks to me, I BET and he check raises.

        My SPR is about 7, and his is higher.

        So on the turn I am putting half my stack in.
        I'm pretty sure I need to call.

        It is because on the two pair board I am very likely good; it is K 8 4 3 with 2 diamonds and I don't have the flush draw.

        N.B. it needs more coding, but looking at the turns, the J 10 completes the strawight, so on the other turn where
        I have top two pair, because it doesn't interact with J 10 AT ALL, I should be more inclined to call.
        Whereas if it was something like K Q X X on the turn where I have top two pair, I am in trouble because
        he has J 10 and could have the flush draw.

        I was in big trouble in fact because he had a set on the board where I had top two pairs;

        I think this is a lesson about playing weaker hands; they should NOT be played with BIG POTS, they are small/medium pots only; even if HU.

        The thing to check is that on the turn I am NOT BETTING. Even though when I played I bet in game and that is a mistake for sure.

        Nice, it is checking, and folding to a bet, which is what I SHOULD do.
        If I was IP, I don't mind a call, but OOP for sure fold.
        """
        my_position = 5
        num_list = [13, 11, 8, 7, 4, 3]
        suit_list = ['S', 'S', 'H', 'S', 'S', 'C']
        big_blind = 4

        turn1, turn2 = [[13, 'D'], [8, 'C'], [4, 'H'], [3, 'D']], [[13, 'C'], [12, 'S'], [9, 'S'], [5, 'C']]
        pot_size = 48
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 10
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 12, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: True}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [8, 'C'], [4, 'H']], [[13, 'C'], [12, 'S'], [5, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario1 23:42
    def test_detection_rec_scenario4(self):
        """
        This is a pure exploit, I have nothing on either boards.

        It is heads up and I am OOP.

        On the flop board is paired tcp, and on the turn Ace hits (any high card will do).
        Other board flush completed on the turn.

        Checked through on the flop.

        I should BET if SPR >= 3;

        N.B. SPR doesn't matter at this point because it was checked on the flop, so it won't be super high.
        """
        my_position = 5
        num_list = [13, 10, 5, 4, 3, 2]
        suit_list = ['S', 'S', 'H', 'S', 'S', 'C']
        big_blind = 4

        turn1, turn2 = [[14, 'D'], [12, 'C'], [12, 'H'], [4, 'D']], [[8, 'S'], [7, 'H'], [3, 'H'], [2, 'H']]
        pot_size = 40
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 12
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [12, 'H'], [4, 'D']], [[8, 'S'], [7, 'H'], [2, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario5 25:14
    def test_detection_rec_scenario5(self):
        """
        Almost a pure bluff, board low card paired on the flop, it is pretty complete; A 6 6
        Other board is pretty dry on flop, and on turn it is rainbow and still pretty dry.

        I have top two pair on the paired board I should bet once as a one and done.

        We are heads up; I am OOP; only do it heads up.

        Or can say it something completed on flop and same completed on turn, e.g. flush.
        """
        my_position = 5
        num_list = [14, 12, 11, 10, 9, 3]
        suit_list = ['H', 'S', 'H', 'H', 'C', 'D']
        big_blind = 4

        turn1, turn2 = [[14, 'C'], [12, 'H'], [6, 'C'], [6, 'S']], [[11, 'D'], [7, 'H'], [5, 'S'], [2, 'C']]
        pot_size = 40
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [6, 'C'], [6, 'S']], [[11, 'D'], [7, 'H'], [5, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario5 26:11
    def test_detection_rec_scenario6(self):
        """
        Just checking that I am betting.

        I am not betting but I should.

        I turned top set, and the top set three cards is what makes up the nut closed straight on the other turn,
        where straight completed on the turn.

        see function turned_two_straight_blockers_in_my_hand()
        """
        my_position = 5
        num_list = [14, 14, 13, 13, 6, 3]
        suit_list = ['S', 'H', 'C', 'D', 'D', 'S']
        big_blind = 4

        turn1, turn2 = [[13, 'S'], [9, 'C'], [7, 'D'], [4, 'H']], [[11, 'D'], [10, 'S'], [9, 'H'], [3, 'D']]
        pot_size = 28
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'S'], [9, 'C'], [7, 'D'], [4, 'H']], [[11, 'D'], [10, 'S'], [3, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario6 27:49
    def test_detection_rec_scenario7(self):
        """
        This is almost a pure bluff, flush completed one turn that wasn't completed on flop.
        other turn I have open ended straight draw, it's a wrap actually, non-nutted.

        Checked on flop, I am OOP heads up.

        Should BET turn, and then give up on river if called and I miss.

        Note that there is a flush draw on turn where I have straight draw, but that's okay, my hand is leaning
        more towards bluffing and him folding than betting for value.

        The above is all heads up btw.
        """
        my_position = 5
        num_list = [13, 7, 5, 4, 3, 2]
        suit_list = ['H', 'S', 'C', 'D', 'C', 'S']
        big_blind = 4

        turn1, turn2 = [[11, 'H'], [8, 'H'], [7, 'H'], [3, 'S']], [[11, 'D'], [9, 'D'], [6, 'H'], [4, 'C']]
        pot_size = 16
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [8, 'H'], [3, 'S']], [[11, 'D'], [9, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario6 29:31
    def test_detection_rec_scenario8(self):
        """
        Checked on the flop, we are heads up and I am OOP.

        I hit flush above 10, and other board I have second set with flush draw above 10, but a striaght is completed on it.
        As long as I Have set any flush not completed on other board codewise.

        I should defo BET.
        """
        my_position = 5
        num_list = [11, 10, 10, 8, 5, 5]
        suit_list = ['S', 'H', 'D', 'D', 'S', 'H']
        big_blind = 4

        turn1, turn2 = [[12, 'C'], [10, 'S'], [8, 'S'], [2, 'C']], [[14, 'H'], [13, 'H'], [7, 'H'], [4, 'S']]
        pot_size = 16
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [8, 'S'], [2, 'C']], [[14, 'H'], [13, 'H'], [4, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario9 49:20
    def test_detection_rec_scenario9(self):
        """
        Continuation from the flop, I hit nut straight on the turn,
        and I have top two pair on the other turn and inside straight draw to the nuts; a straight did complete though.

        Short-handed 3 ways I was aggressor on the flop, and second last to act on the turn.
        It is checked to me.

        I should BET again on the turn for sure.

        It is indeed betting :)
        """
        my_position = 5
        num_list = [13, 10, 9, 8, 7, 3]
        suit_list = ['D', 'D', 'H', 'C', 'D', 'C']
        big_blind = 4

        turn1, turn2 = [[11, 'D'], [8, 'S'], [6, 'H'], [5, 'H']], [[13, 'H'], [7, 'H'], [5, 'C'], [3, 'S']]
        pot_size = 48
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [8, 'S'], [6, 'H']], [[13, 'H'], [7, 'H'], [5, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario9 55:40
    def test_detection_rec_scenario10(self):
        """
        TODO: replacebelow it is a copy and past from last scenario above
        """
        my_position = 6
        num_list = [13, 10, 9, 8, 7, 3]
        suit_list = ['D', 'D', 'H', 'C', 'D', 'C']
        big_blind = 4

        turn1, turn2 = [[11, 'D'], [8, 'S'], [6, 'H'], [5, 'H']], [[13, 'H'], [7, 'H'], [5, 'C'], [3, 'S']]
        pot_size = 48
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [8, 'S'], [6, 'H']], [[13, 'H'], [7, 'H'], [5, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario9 58:45
    def test_detection_rec_scenario11(self):
        """
        TODO: replace below next it is a copy and past from last scenario above
        Short handed (3 of us)
        """
        my_position = 6
        num_list = [13, 10, 9, 8, 7, 3]
        suit_list = ['D', 'D', 'H', 'C', 'D', 'C']
        big_blind = 4

        turn1, turn2 = [[11, 'D'], [8, 'S'], [6, 'H'], [5, 'H']], [[13, 'H'], [7, 'H'], [5, 'C'], [3, 'S']]
        pot_size = 48
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 14
        SPR_of_table_not_including_me = {3: 0, 5: 0, 6: 10, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        chips_detection = {5: False, 2: False, 1: False, 4: False, 6: False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [8, 'S'], [6, 'H']], [[13, 'H'], [7, 'H'], [5, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition