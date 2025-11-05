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

    # scenario1 00:52
    def test_old_bot_run_scenario1(self):
        """
        Perfect spot to bluff-short-handed in position.
        See what happens, guy last to act bets and we all fold; you have the advantage of acting first :)

        CODEWISE:
        - Short handed, checked to me
        - Nothing completed on either flops, on turn top card paired on one turn and one of the other
        top card is on other turn
        - Other board nothing completed.
        - THIS IS A ONE AND DONE TYPE DEAL,
        - Check SPR >= 3 for everyone; this is important
        - It was checked on flop.
        TODO: OR should I do this if last to act, I think so! NOTEEEE, can change later I am just doing IP for now.

        """
        my_position = 4
        num_list = [11, 8, 6, 5, 4, 3]
        suit_list = ['D', 'H', 'H', 'S', 'H', 'C']
        big_blind = 0.4

        turn1, turn2 = [[12, 'H'], [12, 'D'], [7, 'D'], [5, 'H']], [[13, 'H'], [12, 'S'], [8, 'C'], [2, 'D']]
        pot_size = 5.4
        total_pot_incl_bets = 5.4
        biggest_bet = 0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: False, 1: True, 2: True, 3: False, 4: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 7.81
        SPR_of_table_not_including_me = {5: 0.0, 6: 4.06, 1: 0.0, 2: 0.0, 3: 11.32}
        stack_tracker_start_of_street = {4: 42.2, 5: 0, 6: 21.94, 1: 0, 2: 0, 3: 61.14}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [7, 'D'], [5, 'H']], [[12, 'S'], [8, 'C'], [2, 'D']], my_position, extra_information)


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


# scenario2 5:00
    def test_old_bot_run_scenario2(self):
        """
        Why is it calling?
        It is calling because, just like old_bot_run5 flop scenario4; guy_to_right_bet_size is
        also not quite calculated correctly due to min-bets being called followed by a POT size bet at the end.
        I corrected it for three-bet detection in the scenario4, but will correct it for guy_to_right_bet_size
        in this scenario.

        Yepp by fixing the three-bet (which fixes biggest_bet, or rather calculates it by taking
        the difference in stack_tracker on start of street and my turn on turn), it will now correctly
        detects guy_to_right_bet_size as True in this case.
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[7, 'C'], [6, 'D'], [6, 'H'], [5, 'S']], [[14, 'C'], [8, 'H'], [4, 'H'], [2, 'D']]
        pot_size = 3.2
        total_pot_incl_bets = 8.8
        biggest_bet = 1.866666666666667
        chips_detection = {3: True, 4: True, 5: False, 6: False, 1: False, 2: True}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: True, 1: True, 2: True, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 0.0
        SPR_of_table_not_including_me = {4: 5.88, 5: 0.0, 6: 0.0, 1: 0.0, 2: 0.0}
        stack_tracker_start_of_street = {3: 0.0, 4: 18.8, 5: 0, 6: 0, 1: 0, 2: 0.0}
        stack_tracker_my_turn_on_turn = {3: 0.0, 4: 14.0, 5: 0, 6: 0, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[6, 'D'], [6, 'H'], [5, 'S']], [[8, 'H'], [4, 'H'], [2, 'D']], my_position, extra_information)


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


# scenario3 12:30
    def test_old_bot_run_scenario3(self):
        """
        I would for sure call in real life.
        If EVERYONE SPR is 2 on the turn, and more than one person in pot already, worth a CALL.

        CODEWISE:
        - top set, straight completed, multi-way everyone's SPR who is in pot is >= 2. Two players in pot now.
        - it has been bet but not 3-bet.
        - Add that other turn nothing completed, does it matter? I think so
        Other flop can say I have overpair/inside straight draw or ANYTHING rated.
        CALL.

        I was worried set in itself is not enough equity, but if SPR is 2 on the turn it actually is I think.
        Because you have 10 outs = 20%, but equity wise if SPR is 2 and you assume both call on the river, and you
        can get away on the river if you miss. So you risk 1 to win 4 of others' chips! IMPLIED ODDs at play.
        And SPR of 20% :)
        """
        my_position = 4
        num_list = [12, 7, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'H', 'C', 'S']
        big_blind = 0.2

        turn1, turn2 = [[10, 'S'], [7, 'D'], [5, 'H'], [3, 'S']], [[8, 'D'], [7, 'C'], [6, 'D'], [4, 'C']]
        pot_size = 4.5
        total_pot_incl_bets = 9
        biggest_bet = 4.5
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [3, 'S']], [[7, 'C'], [6, 'D'], [4, 'C']], my_position, extra_information)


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


# scenario4 22:39
    def test_old_bot_run_scenario4(self):
        """
        TODO: NOTHING TO DO, just an Interesting one just to see what people get it in with.

        Why having nuts on turn, even if vulnerable is best.
        """


# scenario5 25:28
    def test_old_bot_run_scenario5(self):
        """
        TODO: been changed, just need to add scenario to CALL the BET.
        I clicked all in manually in this case, note everyone's SPR (around 1 or very slightly over),
        check what bot would do, and have a think whether it should be getting it in.

        I reckon often SPR would be around this multi-way, which is why you want to be tight on the flop.

        Note that on the turn I hit second nut straight that is NOT obvious; 7 6 on flop and 4 hit on the turn.

        And other turn straight completed i think is not so obvious;
        K J 8 and then 7 on the turn, and I have top two pair on that board.

        I think worth a CALL? even if SPR is higher.

        CODEWISE:
        - Top two pair above ten on flop; non-obvious straight completed on turn
        - Nut flush draw on second flop, non obvious straight completed on turn and I have second nut straight (only two straights possible in this case)
        and still nut flush draw of course
        - SPR is 1 on the turn for everyone else; multi-way, it is about 2 for me.
        - Someone bets pot; I believe I should call for sure.

        ******
        N.B. The thing to add is about the non-obvious straights completing. Have a think about it.
        ******


        ADDING: not obvious straight if K J 8, and 7 hits on the turn, or anything that follows this pattern;
        where the first two cards there is a straight draw, and the turn card DOES NOT complete that straight draw.

        N.B. IMPORTANTLY here I think there are only two straights available on the other turn, i.e. 8 5 and 5 3 and I have 5 3.
        And an 8 is on the other turn, not that it matters too too much.
        TODO: TO CONSIDER: IS THIS ALWAYS THE CASE WITH CLOSED STRAIGHTS? - JUST REALISED; THAT THERE WILL ONLY BE TWO STRAIGHTS AVAILABLE.
            IT IS NOT CLOSED IN THIS CASE! IT IS AS OPEN AS POSSIBLE****.
            But the idea of only 2 straights being available is a good consideration to make and I've added it.

        But with low SPR of 1 I should for sure call.

        For now I can code it as it is.


        Nope it's folding... which I kinda expected. But it should NOT.
        TODO: After adding this scenario, add some more where SPR is low between myself and opponents
            and unexpected straights completed on the turn** I think this is a big point where I am folding
            when I should not be, even if I don't have the straight but a strong draw. Or something
            decent on the other turn.
        """
        my_position = 4
        num_list = [13, 11, 5, 4, 3, 2]
        suit_list = ['H', 'D', 'H', 'S', 'C', 'H']
        big_blind = 0.4

        turn1, turn2 = [[13, 'D'], [11, 'H'], [8, 'C'], [7, 'C']], [[14, 'H'], [7, 'S'], [6, 'H'], [4, 'D']]
        pot_size = 27
        total_pot_incl_bets = 61.62
        biggest_bet = 27
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 2.01
        SPR_of_table_not_including_me = {5: 0.0, 6: 1.1, 1: 1.01, 2: 0.4, 3: 0.0}
        stack_tracker_start_of_street = {4: 24.25, 5: 0, 6: 0, 1: 0, 2: 24.89, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [11, 'H'], [8, 'C']], [[14, 'H'], [7, 'S'], [6, 'H']], my_position, extra_information)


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


# scenario6 34:22
    def test_old_bot_run_scenario6(self):
        """
        For sure worth a bet here for SEMI-BLUFF

        CODEWISE:
        - second nut flush made on flop and same on turn
        - other board was paired on flop and closed on turn; 6 6 4 on flop and Ace hit on turn, I have Ace in my hand.
        - Can say A or K on the board paired turn

        Ahh I actually have underhouse!
        But even without underhouse worth a bet, with the above
        """
        my_position = 2
        num_list = [14, 13, 11, 9, 4, 4]
        suit_list = ['C', 'S', 'S', 'H', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[14, 'D'], [6, 'D'], [6, 'C'], [4, 'C']], [[11, 'H'], [9, 'S'], [8, 'S'], [5, 'S']]
        pot_size = 7.2
        total_pot_incl_bets = 7.2
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 12.1
        SPR_of_table_not_including_me = {3: 4.83, 4: 7.23, 5: 4.38, 6: 1.79, 1: 30.0}
        stack_tracker_start_of_street = {2: 87.14, 3: 34.75, 4: 52.06, 5: 31.5, 6: 12.9, 1: 215.99}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list,  [[6, 'D'], [6, 'C'], [4, 'C']], [[9, 'S'], [8, 'S'], [5, 'S']], my_position, extra_information)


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


# scenario7 39:12
    def test_old_bot_run_scenario7(self):
        """
        Check that the bot is calling the bet.

        It's folding...

        Straight completed on one flop, and nothing changed on that flop and I have top set nut flush draw.
        Other turn nothing completed and I have and overpair and second nut flush draw.

        Opp has SPR of 1 or 1.01 bets and i fold, it is heads up. 100% should be calling. Adding this to the list of short stack turn plays

        CODEWISE:
        - As per above, I would say IF HEADS UP and opp bets and not three-bet I would call in almost ANY scenario
        TODO: add this scenario multi-way.
        - If multi-way the only thing to consider is if someone behind back raises**
        """
        my_position = 4
        num_list = [14, 13, 13, 8, 8, 2]
        suit_list = ['C', 'C', 'D', 'H', 'D', 'C']
        big_blind = 0.4

        turn1, turn2 = [[13, 'H'], [11, 'C'], [9, 'S'], [6, 'C']], [[11, 'S'], [7, 'C'], [3, 'D'], [2, 'D']]
        pot_size = 9.0
        total_pot_incl_bets = 18.0
        biggest_bet = 9.0
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: True, 2: False, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 9.51
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 1.05, 3: 0.0}
        stack_tracker_start_of_street = {4: 85.61, 5: 0, 6: 0, 1: 0, 2: 9.41, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 0.0, 5: 0, 6: 0, 1: 0, 2: 0.0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 2}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [11, 'C'], [9, 'S']], [[7, 'C'], [3, 'D'], [2, 'D']], my_position, extra_information)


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


# scenario8 44:42
    def test_old_bot_run_scenario8(self):
        """
        Check what the bot would do had you called the flop. Should defo continue, or get it in.

        It is indeed betting!

        The existing code plays this to perfection! - it considers the position of the bettor on the flop
        and checks that my position is ahead of his and 'not guy_to_right_bet_size'; and checks if straight
        completed on the flop (which it was).
        """
        my_position = 4
        num_list = [14, 13, 12, 8, 6, 4]
        suit_list = ['D', 'S', 'S', 'S', 'S', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'S'], [12, 'D'], [10, 'S'], [8, 'D']], [[14, 'C'], [13, 'H'], [11, 'D'], [10, 'D']]
        pot_size = 9.32
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {5: 2.1, 6: 0.0, 1: 0.0, 2: 0, 3: 20}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [10, 'S'], [8, 'D']], [[14, 'C'], [13, 'H'], [10, 'D']], my_position, extra_information)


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


# scenario9 45:43
    def test_old_bot_run_scenario9(self):
        """
        Check I am getting it in even against higher SPR.

        It's betting at this SPR, and at higher SPR :)
        It is getting it in :)
        """
        my_position = 3
        num_list = [14, 12, 11, 10, 5, 4]
        suit_list = ['H', 'H', 'C', 'D', 'C', 'S']
        big_blind = 0.4

        turn1, turn2 = [[14, 'C'], [14, 'S'], [12, 'D'], [5, 'H']], [[12, 'C'], [11, 'H'], [8, 'C'], [4, 'D']]
        pot_size = 21
        chips_detection = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 4.6
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 5.53, 3: 0.0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [12, 'D'], [5, 'H']], [[12, 'C'], [11, 'H'], [4, 'D']], my_position, extra_information)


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




# scenario11 1:04:46
    def test_old_bot_run_scenario11(self):
        """
        Love the bet, check it is doing it for the right reasons.

        Code was running through a quite nice play, where opp who bet on flop checked on turn;
        but it does it 3-ways, which is fine but a different guy could have bet vs. checked!
        SO need to add that change.

        Also the code was very generic;
        Should change it to the following;
        - If heads up and I am IP, then leave the current code in
        - If we are three ways, I should have a house or be drawing to a house* so leave current code in??

        TODO: need to have more of a think of above and what is existing, it is quite clear what is the right play;
            I like the existing play a lot because it checks SPR is >= 3 too! AHh no it doesn't it should?
            But would I not do this if SPR <= 1 or >= 3 or anything inbetween? I would.
        """
        my_position = 2
        num_list = [10, 9, 7, 6, 5, 3]
        suit_list = ['H', 'S', 'S', 'H', 'S', 'D']
        big_blind = 0.4

        turn1, turn2 = [[5, 'C'], [5, 'D'], [4, 'C'], [2, 'D']], [[10, 'D'], [3, 'H'], [2, 'C'], [2, 'S']]
        pot_size = 11.4
        total_pot_incl_bets = 11.4
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 10.1
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 2.82, 6: 0.0, 1: 16.9}
        stack_tracker_start_of_street = {2: 115.15, 3: 0, 4: 0, 5: 32.2, 6: 0, 1: 192.7}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[5, 'C'], [4, 'C'], [2, 'D']], [[10, 'D'], [3, 'H'], [2, 'C']], my_position, extra_information)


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


# scenario12 1:06:26
    def test_old_bot_run_scenario12(self):
        """
        TODO: CONSIDER coming back to this. I do like the fold after some thought. Even if multi-way.

        I would and did call in real life; multi-way for sure when there are flush draws for others to miss.
        And I'm drawing to nut house with top fes pairs.

        CODEWISE:
        - Turned nut straight closed with top two pairs and some flush draw
        - N.B. other board is completed, so should be VERY tight with this!
        And absolutely must be multi-way.

        TODO: on second thought I don't hate the fold at all, see what happens.
        """
        my_position = 1
        num_list = [13, 8, 7, 6, 5, 2]
        suit_list = ['D', 'S', 'H', 'S', 'H', 'C']
        big_blind = 0.4

        turn1, turn2 = [[13, 'H'], [6, 'H'], [5, 'S'], [4, 'S']], [[14, 'C'], [14, 'S'], [8, 'D'], [5, 'C']]
        pot_size = 10.8
        total_pot_incl_bets = 27.0
        biggest_bet = 5.3999999999999995
        chips_detection = {1: False, 2: True, 3: False, 4: True, 5: False, 6: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: True, 4: False, 5: True, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 11.49
        SPR_of_table_not_including_me = {2: 3.18, 3: 5.96, 4: 2.81, 5: 0.0, 6: 17.68}
        stack_tracker_start_of_street = {1: 124.06, 2: 34.38, 3: 64.4, 4: 30.4, 5: 0, 6: 190.9}
        stack_tracker_my_turn_on_turn = {1: 124.06, 2: 28.98, 3: 0, 4: 25.0, 5: 0, 6: 185.5}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [6, 'H'], [5, 'S']], [[14, 'C'], [8, 'D'], [5, 'C']], my_position, extra_information)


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


# scenario13 1:20:17
    def test_old_bot_run_scenario13(self):
        """
        TODO: CONSIDER ADDING: if two inside straight draws, mark normal straight draw as true?
            Hmmm not sure about this one - not adding it for now.
            My thoughts are that if inside straight draws are not to nuts I am drawing to dominated stuff?
            But maybe it's worth it. I think so.

        CODEWISE:
        - checked on flop, on turn non-top card pairs and I have house with overhouse avail.
        Guy who I am IP to (even if I wasn't IP to him) bets.
        Other turn I have two inside straight draws and a flush draw above 10.
        Codewise if SPR >= 3; and other board nothing completed I would call once for sure.
        After it was checked on the flop.

        OR can call if something rated on other turn? But I like the call to catch bluffers.
        Since it was checked on the flop, for sure CALL ANY bet as long as it has not been 3-bet.

        Check on river if nothing changes on the river that I am CALLING a BET?
        Can consider folding, but if I hit ANY straight or flush on other board should 100% call.
        If it is heads up that it. Or even multi-way if I am closing action.
        """
        my_position = 5
        num_list = [14, 12, 7, 7, 6, 4]
        suit_list = ['S', 'D', 'H', 'C', 'D', 'C']
        big_blind = 0.4

        turn1, turn2 = [[13, 'D'], [10, 'D'], [8, 'S'], [2, 'C']], [[12, 'H'], [8, 'H'], [6, 'C'], [6, 'H']]
        pot_size = 11.8
        total_pot_incl_bets = 17.2
        biggest_bet = 5.399999999999999
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: True, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: True, 1: True, 2: True, 3: False, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 8.13
        SPR_of_table_not_including_me = {6: 0.0, 1: 0.0, 2: 0.0, 3: 2.67, 4: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [10, 'D'], [2, 'C']], [[12, 'H'], [8, 'H'], [6, 'C']], my_position, extra_information)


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


# scenario14 1:23:45
    def test_old_bot_run_scenario14(self):
        """
        Had I called a BET, or BET out on the flop and opp called,
        leaving an SPR on the turn of <= 1.5, how to proceed?

        I have way too much equity to fold. Especially heads up, but even multi-way.
        Heads up in this case so let's address that.

        Yepp I am folding to a bet...

        TODO: NOTHING TO DO; I'VE MADE A LIST ON MAC WITH SCENARIOS I'M COMPILING
            add more scenarios; all that you can think of where on the turn SPR is <= 1.5 and you have
            too much equity to fold but some non-obv straight completed for example.
            In other words, calculate scenarios when straights completed or even flushes complete where you
            have too much equity to fold. Or SPR is shallow and should defo get it in.
            LIKE IN THIS EXAMPLE.

        CODEWISE:
        - TO begin, if straight completed on turn that was not there on flop, and I have/had top set
        with any flush draw, on the turn SPR between myself and opp is <= 1.5, and heads up -> BET.
        """
        my_position = 1
        num_list = [10, 10, 9, 4, 3, 3]
        suit_list = ['S', 'H', 'S', 'C', 'C', 'D']
        big_blind = 0.4

        turn1, turn2 = [[13, 'H'], [10, 'C'], [9, 'C'], [3, 'S']], [[13, 'C'], [11, 'S'], [4, 'S'], [2, 'C']]
        pot_size = 10
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: True, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 5.39
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 0.0, 2: 1.3, 3: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 2}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [9, 'C'], [3, 'S']], [[11, 'S'], [4, 'S'], [2, 'C']], my_position, extra_information)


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


# 42:20; continuation from flop scenario5; just get it in on the turn.
# In this case he was free rolling to a certain extend but in many cases, other guy who just has 7, you are DOMINATING.