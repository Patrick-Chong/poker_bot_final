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
                     my_SPR_before_any_betting, has_it_been_three_bet,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, chips_detection):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 4:28
    def test_new_bot_run_scenario1(self):
        """
        It is full ring and I am last to act, checked to me and I am betting with the second nut flush on one turn.
        It was checked on the flop.

        Flush was complete on river, and one more of the cards was on the other flop.
        Then on turn another one popped up; I had the third nut flush before this one turned up.

        I like this BET, I want to see it i actually doing it for analysis rather than SPR.

        Ahh nope, I am betting because I hit the nut straight on the other turn too.

        So I am changing the other turn to see if I didn't have nut straight if it bets.
        Right it is checking, but I want it to BET.

        Codewise:
        - If I have second nut flush and checked to me last to act -> BET
        Let's say if checked on flop too.
        Or let's say in position.

        """
        my_position = 6
        num_list = [12, 10, 8, 7, 5, 2]
        suit_list = ['C', 'H', 'D', 'H', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'D'], [13, 'H'], [10, 'C'], [3, 'C']], [[14, 'H'], [11, 'H'], [5, 'H'], [2, 'H']]
        pot_size = 5.0
        total_pot_incl_bets = 5.0
        biggest_bet = 0
        chips_detection = {6: False, 1: False, 2: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: False, 2: False, 3: False, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 5
        my_SPR_before_any_betting = 5.08
        SPR_of_table_not_including_me = {1: 7.8, 2: 4.47, 3: 6.83, 4: 0.0, 5: 7.3}
        stack_tracker_start_of_street = {6: 25.4, 1: 39.0, 2: 22.33, 3: 34.15, 4: 0, 5: 36.52}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [13, 'H'], [3, 'C']], [[14, 'H'], [5, 'H'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario1 7:47
    def test_new_bot_run_scenario2(self):
        """
        Continuation from the flop where I was aggressor, and we are hu on the turn and I am OOP.

        On the flop I had middle set on both flops, and one flop flush was completed and I have
        small flush.

        On turn I check and opp bets, my SPR is less than opp and mine is around 6.
        """
        my_position = 3
        num_list = [12, 10, 10, 9, 6, 4]
        suit_list = ['C', 'C', 'D', 'S', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[13, 'C'], [12, 'S'], [10, 'H'], [4, 'D']], [[13, 'S'], [10, 'S'], [3, 'S'], [2, 'D']]
        pot_size = 4.5
        total_pot_incl_bets = 9.0
        biggest_bet = 4.5
        chips_detection = {3: False, 4: True, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 6.07
        SPR_of_table_not_including_me = {4: 9.44, 5: 0.0, 6: 0.0, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 27.3, 4: 42.46, 5: 0, 6: 0, 1: 0, 2: 0}
        stack_tracker_my_turn_on_turn = {3: 27.3, 4: 37.96, 5: 0, 6: 0, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 4}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [10, 'H'], [4, 'D']], [[13, 'S'], [10, 'S'], [3, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

# scenario1 18:35
    def test_new_bot_run_scenario3(self):
        """
        Pure exploit.

        I bet on flop IP with nut straight closed on one flop, not much on other flop.

        On turn flush completed on the flop I had nut straight, and other board paired top card.

        My SPR is 2.1 and opp SPR is 2.8.

        Opp checked to me and I call, but I should defo bet.
        I don't have anything, so might as well bet (this is a 1 when apestyle says bet 1's and 3's).

        We are heads up! And I am IP.

        LOOK AT HIS HAND - HE WOULD HAVE FOLDED 100% on the turn if I had bet.
        """
        my_position = 5
        num_list = [12, 10, 8, 8, 5, 3]
        suit_list = ['C', 'S', 'S', 'D', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 =  [[11, 'S'], [11, 'D'], [10, 'H'], [2, 'S']], [[9, 'H'], [6, 'C'], [4, 'H'], [2, 'H']]
        pot_size = 10.8
        total_pot_incl_bets = 10.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.0
        SPR_of_table_not_including_me = {6: 0.0, 1: 0.0, 2: 2.64, 3: 0.0, 4: 0.0}
        stack_tracker_start_of_street = {5: 21.63, 6: 0, 1: 0, 2: 28.55, 3: 0, 4: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False

        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'S'], [10, 'H'], [2, 'S']], [[6, 'C'], [4, 'H'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

# scenario1 23:27
    def test_new_bot_run_scenario4(self):
        """
        It folded on turn it should defo NOT fold on.

        On flop I have trips tcp with 4 overcards, and other flop nothing completed and I have top two pairs.
        We are three ways bet before me, me and one guy behind me calls.

        On the turn I still have trips tcp with 4 overcards, and other flop I have
        nut house with overhouse avail.

        Guy first to act bets, and I fold. I should defo be calling here.

        On river I was good with house with overhouse avail, and I hit nuts on other board where i had 4 overcards.

        One thing worth mentioning is that the guy who bet had 80% of the pot on the turn, so he went all in.

        Ohh it is betting now when I run it through the system??
        """
        my_position = 2
        num_list = [13, 12, 10, 8, 7, 3]
        suit_list = ['C', 'D', 'D', 'D', 'D', 'H']
        big_blind = 0.2

        turn1, turn2 =  [[7, 'H'], [7, 'C'], [6, 'D'], [4, 'C']], [[13, 'D'], [3, 'C'], [3, 'S'], [2, 'D']]
        pot_size = 8.4
        total_pot_incl_bets = 15.01
        biggest_bet = 8.4
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.25
        SPR_of_table_not_including_me = {3: 0.0, 4: 4.31, 5: 0.0, 6: 0.0, 1: 0.79}
        stack_tracker_start_of_street = {2: 18.88, 3: 0, 4: 36.24, 5: 0, 6: 0, 1: 6.61}
        stack_tracker_my_turn_on_turn = {2: 18.88, 3: 0, 4: 36.24, 5: 0, 6: 0, 1: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1,
                             'my_on_river_action': 'BET'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'H'], [7, 'C'], [6, 'D']], [[13, 'D'], [3, 'C'], [2, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # scenario5 25:48
    def test_new_bot_run_scenario5(self):
        """
        Checked on flop, checked to me on turn I am last to act and we are full-ring.

        One turn middle card paired, and another of those middle cards is on the other turn.
        So there is only one left out there.

        Other turn nothing completed; not sure how to describe it;
        Q 9 4 3 with one flush draw, pretty dryish.

        Codewise:
        - Code the first part of the above about board being paired on turn non-tcp and
        another one of those cards is on the other turn.
        - And other turn say nothing is completed.

        It's Checking, but I want to BET once, say if my SPR >= 4; let's say if on other turn
        I have flush draw above ten or any straight draw (just so I have something to fall back on!)
        But this is very close to a PURE EXPLOIT, can consider it that.
        """
        my_position = 6
        num_list = [13, 10, 8, 7, 6, 2]
        suit_list = ['S', 'S', 'D', 'D', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 =  [[12, 'H'], [9, 'S'], [4, 'C'], [3, 'S']], [[13, 'H'], [9, 'C'], [9, 'D'], [4, 'D']]
        pot_size = 3.3
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 5.2
        SPR_of_table_not_including_me = {3: 10, 4: 11, 5: 0, 2: 12, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'checked_on_turn': False}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [4, 'C'], [3, 'S']], [[13, 'H'], [9, 'C'], [4, 'D']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # scenario6 33:27
    def test_new_bot_run_scenario6(self):
        """
        Continuation from flop, where I had trips tcp with 4 overcards, and two pair with top pair on one-toned flop
        and I have aggressor.

        On turn I would have about 1 - 1.5 SPR; checking that I BET and get it in.
        Say one person that is IP to me called.

        On the turn, I still have trips tcp with 4 overcards.

        Other board actually pairs middle card.

        It is checking even with 1 SPR, not right I need to get it in.

        CODEWISE:
        - say I was aggressor on flop, and I have trips tcp with 4 overcards on one turn, and SPR <= 1 -> BET
        """
        my_position = 4
        num_list = [14, 13, 9, 7, 6, 4]
        suit_list = ['D', 'D', 'H', 'H', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 =  [[9, 'S'], [9, 'C'], [5, 'H'], [5, 'D']], [[13, 'C'], [12, 'S'], [12, 'D'], [4, 'H']]
        pot_size = 6.0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1
        SPR_of_table_not_including_me = {5: 0, 6: 5, 1: 0, 2: 0, 3: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'CALL'}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [9, 'C'], [5, 'H']], [[13, 'C'], [12, 'S'], [4, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition