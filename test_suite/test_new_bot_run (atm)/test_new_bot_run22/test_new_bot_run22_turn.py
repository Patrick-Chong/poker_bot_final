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

    # scenario1 2:05
    def test_new_bot_run_scenario1(self):
        """
        It was min bet (not bet) on flop.

        On turn we are 4 ways, and I am OOP.

        I have second set on one turn on two toned flush turn.

        Other turn I am blocking two of the nut straight nums, and there is a third num on the
        other turn. And the straight was completed on the flop.

        SPR's are high, 10+ for everyone.
        CODEWISE say my_SPR_before_any_betting > 6, and say it was checked on flop.
        And the straight completed on the flop.
        Should bet for sure.

        N.B. I aso have smaller straight on the board where I am blocking nut straight.
        There are only two straights, so I am VERY likely good on that one.
        """
        my_position = 2
        num_list = [9, 9, 7, 5, 4, 3]
        suit_list = ['C', 'D', 'D', 'S', 'H', 'C']
        big_blind = 1.0

        turn1, turn2 = [[13, 'H'], [9, 'S'], [4, 'S'], [2, 'H']], [[10, 'H'], [7, 'C'], [6, 'H'], [3, 'D']]
        pot_size = 38
        chips_detection = {6: False, 1: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 13
        SPR_of_table_not_including_me = {1: 30, 5: 22, 4: 0, 6:20}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [9, 'S'], [4, 'S']], [[10, 'H'], [7, 'C'], [6, 'H']], my_position, extra_information)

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


# scenario1 8:57 EMERGENCY!!! WHY IS IT BETTING???; LOOK AT STACKS MAYBE THAT'S WHY OR POT SIZE
    def test_new_bot_run_scenario2(self):
        """
        Ahh three-bet detected when it has not been, only one person bet how to be 3-bet??
        Because pot_size detected as 0.30 rather than 30.0...

        But has been fixed now.
        """
        my_position = 4
        num_list = [14, 13, 13, 11, 9, 8]
        suit_list = ['H', 'C', 'D', 'H', 'H', 'C']
        big_blind = 1.0

        turn1, turn2 = [[11, 'D'], [10, 'D'], [8, 'D'], [6, 'C']], [[11, 'C'], [9, 'S'], [3, 'S'], [2, 'S']]
        pot_size = 30.0
        total_pot_incl_bets = 50.0
        biggest_bet = 50.0
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        fold_tracker = {5: False, 6: False, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 0.07
        SPR_of_table_not_including_me = {5: 2.38, 6: 21.08, 1: 6.96, 2: 4.47, 3: 12.64}
        stack_tracker_start_of_street = {4: 1.95, 5: 71.38, 6: 632.46, 1: 208.76, 2: 133.96, 3: 379.26}
        stack_tracker_my_turn_on_turn = {4: 1.95, 5: 71.38, 6: 632.46, 1: 188.76, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 1}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'D'], [10, 'D'], [6, 'C']], [[11, 'C'], [3, 'S'], [2, 'S']], my_position, extra_information)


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

# scenario1 11:50
    def test_new_bot_run_scenario3(self):
        """
        Look at what a great bet he is doing, need to emulate that!
        Note the SPR and play on flop and the turn cards that complete both turns!
        The fear that he will bet again on the river is enough to get everyone including myself with
        a flush to fold.

        Guy who is last to act, short-handed did not bet on the flop but was in position to guy who was,
        and guy who bet checks the turn.

        On flop board paired bottom card, on turn Ace hit on that board.
        And flush completed on the other.

        Checked to him, out SPR's are around 4.

        He bet and everyone folded.

        N.B. I think this is effective if SPR's are precisely around 4, because threat of all in on river
        makes people fold on turn.

        CODEWISE:
        - Short handed / heads up and I am IP to bettor
        - Bettor bet on the flop but checked on the turn
        - my_SPR or opp's SPR(s) is 3.5-6 range
        - One flop paired bcp, on the turn A or K hits and higher than non-paired num on flop
        - Other flop paired or like in this case flush completed.

        BET if I don't have the flush or some trips on board pair, if I do then I have showdown?
        Or BET either way, I think bet either way.

        TBF opp bet 9 into 24 on flop so not a strong bet.

        I'm going to adjust the below as if I am last to act, so I am the Neo800 guy in the scenario.
        """
        my_position = 1
        num_list = [14, 11, 11, 10, 3, 3]
        suit_list = ['H', 'H', 'D', 'C', 'S', 'D']
        big_blind = 0.4

        turn1, turn2 = [[14, 'D'], [12, 'H'], [5, 'D'], [5, 'C']], [[13, 'D'], [11, 'C'], [8, 'D'], [4, 'D']]
        pot_size = 51
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 4
        SPR_of_table_not_including_me = {1: 4.3, 3: 12, 4: 4.1, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'H'], [5, 'D'], [5, 'C']], [[11, 'C'], [8, 'D'], [4, 'D']], my_position, extra_information)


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

# scenario1 25:27
    def test_new_bot_run_scenario4(self):
        """
        I have nut flush on one turn, and other turn was bottom card paired from the flop.
        The non-paired card is low; it is 5 5 6 on the flop and 2 on the turn.

        Opp min bet on the flop, and I called.

        I believe the bot would raise here, but I want to CALL instead. As I manually played in the actual bot run.
        Because I have nothing on the board pair.
        And I don't want to get free-rolled int he event that he has a set on the flush completed board.

        My SPR is 8ish and opps is higher.

        I would say anything >= 3, worth a call; but if I had trips some the other board then it is a different story.
        But can cover that elsewhere.

        CODEWISE:
        - if one board paired and non-paired card not very high; say <= 9, and I don't have any of it.
        (On second thought i would always want to just call here? even if the non-paired card was high, makes no sense to raise in any scenario)
        - if I am IP to bettor,
        - CALL a bet if he bets.
        - Then on river if I still have nut flush raise then?

        BOT right now would raise, so get it to CALL instead.

        3-bet detected because the pot-size was detected as 0.2 rather than 28.
        But that issue was fixed so no need to worry.
        """
        my_position = 2
        num_list = [14, 13, 10, 8, 3, 2]
        suit_list = ['D', 'C', 'D', 'C', 'C', 'D']
        big_blind = 1.0

        turn1, turn2 = [[12, 'D'], [8, 'D'], [6, 'H'], [3, 'D']], [[6, 'C'], [5, 'H'], [5, 'C'], [2, 'H']]
        pot_size = 28
        chips_detection = {6: False, 1: True, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 8
        SPR_of_table_not_including_me = {1: 13, 3: 0, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [6, 'H'], [3, 'D']], [[6, 'C'], [5, 'H'], [5, 'C']], my_position, extra_information)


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


# scenario5 14:41
    def test_new_bot_run_scenario5(self):
        """
        Continuation from flop scenario 3.

        I was aggressor on flop with big draws on one flop and decent draw on other.

        CODEWISE:
        Last to act (regardless of position).

        If not last to act I prefer check; I have showdown. And don't want to face a raise.

        On the turn I hit some straight- third nut straight on one turn
        other turn still massive draw/made hand.
        I have top two pair nut flush draw nut straight draw with second nut wrap.

        Importantly-ish on the turn I have third nut straight, I am blocking one of the nut straight num and another
        of the nut straight num (K) is on the other turn board.
        But also crucially there was a flush draw on that board from the flop!

        Let's include one or the other** on turn where I have 3rd nut straight:
        - Either two of the nut straights are blocked in my hand or other turn OR
        - There was a flush draw on the flop
        """
        my_position = 5
        num_list = [14, 13, 9, 8, 7, 5]
        suit_list = ['S', 'S', 'D', 'H', 'C', 'H']
        big_blind = 1.0

        turn1, turn2 = [[12, 'S'], [10, 'D'], [9, 'H'], [6, 'D']], [[13, 'D'], [7, 'S'], [6, 'S'], [2, 'D']]
        pot_size = 36
        chips_detection = {6: False, 1: False, 3: False, 4: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 5
        SPR_of_table_not_including_me = {1: 0, 2: 6, 3: 0, 4: 10, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 5}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [10, 'D'], [6, 'D']], [[13, 'D'], [7, 'S'], [6, 'S']], my_position, extra_information)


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