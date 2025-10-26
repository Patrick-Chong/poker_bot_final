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

    # scenario1 6:16
    def test_new_bot_run_scenario1(self):
        """
        TODO: come back, below has been changed, but not sure why it is checking now but was betting in game.
            Can't see anything misdetected. It is checking when i run it now.
            SOLVED-ish, see last line in docstring here.
        Check why it is betting, I do like the BET, but understand why.
        I believe it is semi-bluffing IP, if so then perfect.
        Check if someone raises that it fold? - im 99% sure it does

        Nope it's checking when I run it now.

        Maybe I took something out, I can see why it is betting, because I hit some straight on one fo the turns;
        third nut straight, and other one I have second nut flush draw on board paired.
        I'm 99% sure I changed something between when the bot ran and now.
        """
        my_position = 5
        num_list = [12, 9, 6, 5, 3, 3]
        suit_list = ['H', 'D', 'C', 'S', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[10, 'S'], [7, 'H'], [5, 'H'], [4, 'D']], [[13, 'H'], [11, 'C'], [11, 'H'], [2, 'H']]
        pot_size = 10.8
        total_pot_incl_bets = 10.8
        biggest_bet = 0
        chips_detection = {5: False, 6: False, 1: False, 2: False, 3: False, 4: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: True, 2: False, 3: True, 4: False, 5: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR_before_any_betting = 5.86
        SPR_of_table_not_including_me = {6: 2.43, 1: 0.0, 2: 8.86, 3: 0.0, 4: 18.32}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_flop = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [5, 'H'], [4, 'D']], [[13, 'H'], [11, 'C'], [2, 'H']], my_position, extra_information)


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


# scenario2 18:37
    def test_new_bot_run_scenario2(self):
        """
        If SPR is <= 1.5 btw myself and opp check that I am calling this off.
        Or BETTING it myself?

        Can code this specific scenario.
        CODEWISE;
        - I was aggressor on flop, on turn SPR <= 0.5 between myself and opp, I hit flush draw one turn.
        Other turn board paired where I had nut straight on flop -> BET.
        """
        my_position = 1
        num_list = [11, 10, 7, 7, 6, 2]
        suit_list = ['C', 'C', 'S', 'D', 'H', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'C'], [10, 'D'], [7, 'C'], [4, 'C']], [[9, 'C'], [9, 'S'], [8, 'H'], [5, 'D']]
        pot_size = 21.6
        total_pot_incl_bets = 21.6
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: True, 4: True, 5: False, 6: True, 1: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.83
        SPR_of_table_not_including_me = {2: 0.0, 3: 0.0, 4: 0.0, 5: 0.36, 6: 0.0}
        stack_tracker_start_of_street = {1: 39.6, 2: 0, 3: 0, 4: 0, 5: 7.88, 6: 0}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'C'], [10, 'D'], [7, 'C']], [[9, 'C'], [8, 'H'], [5, 'D']], my_position, extra_information)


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

# scenario3 24:04
    def test_new_bot_run_scenario3(self):
        """

        I would bet this in real life for sure after it has been checked on the flop.
        One important part is that 2 of the nut straight cards for 4 2 3 are accounted for.
        And it was checked on the flop.
        Any raises, you fold.

        CODEWISE:
        - checked on flop, on turn you turned second nut straight any any straight on other turn.
        - Importantly where you turned second nut straight, two of the nut straight nums are accounted for.
        If above bot met, I don't hate a check OOP to realise equity.
        - Also both straights are closed, worth adding.
        """
        my_position = 3
        num_list = [14, 13, 10, 8, 5, 2]
        suit_list = ['S', 'S', 'D', 'D', 'S', 'D']
        big_blind = 0.4

        turn1, turn2 = [[12, 'D'], [5, 'C'], [4, 'S'], [3, 'C']], [[12, 'S'], [4, 'H'], [3, 'D'], [2, 'C']]
        pot_size = 4.0
        total_pot_incl_bets = 4.0
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: True, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 19.23
        SPR_of_table_not_including_me = {4: 23.39, 5: 5.92, 6: 0.0, 1: 3.9, 2: 7.54}
        stack_tracker_start_of_street = {3: 76.9, 4: 93.57, 5: 23.66, 6: 0, 1: 15.6, 2: 30.14}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [5, 'C'], [3, 'C']], [[12, 'S'], [4, 'H'], [2, 'C']], my_position, extra_information)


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


# scenario4 50:01
    def test_new_bot_run_scenario4(self):
        """
        I should be betting this 100%.
        EVen without the straight if checked on the flop, and on turn I have second nut flush.
        If other board not completed or straight completed (maybe not if straight completed).
        But if not completed should defo bet, and if I have nut straight 10000% I should BET.

        CODEWISE:
        - Was checked on the flop
        - turned second nut flush, where flush completed on the flop;
        - Other turn either not completed or nut straight - latter in this scenario.

        Initially I was thinking no need to code up nut straight but since I am betting OOP, I think to be tighter
        is it not a bad idea. If IP I believe I bet anyway so nothing new to add.

        Look on the river, I should RAISE.
        """
        my_position = 2
        num_list = [14, 13, 10, 4, 4, 3]
        suit_list = ['S', 'S', 'D', 'H', 'C', 'D']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [10, 'H'], [7, 'D'], [6, 'D']], [[12, 'D'], [11, 'D'], [9, 'S'], [6, 'H']]
        pot_size = 2.0
        total_pot_incl_bets = 2.0
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: False, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 19.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 1.73, 5: 26.32, 6: 0.0, 1: 53.6}
        stack_tracker_start_of_street = {2: 39.8, 3: 0, 4: 3.45, 5: 52.64, 6: 0, 1: 107.2}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None,
                             'my_on_river_action': 'FOLD'}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[13, 'D'], [7, 'D'], [6, 'D']], [[11, 'D'], [9, 'S'], [6, 'H']], my_position, extra_information)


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


# scenario5 1:17:26
    def test_new_bot_run_scenario5(self):
        """
        I like a BET here for sure, heads up, my SPR is around 2;
        What did opp bet on flop? defo straight, and good change he will continue.

        Then check on the river I BET with the nut house where it is double paired- very hard to have nut house.

        If three-bet even should CALL.
        board is double paired tcp, and I have nut house.
        Other river I had nut straight on paired board no flush completed on turn, and flush came in on the river.
        CODEWISE, code the first part.

        CODEWISE;
        - neither board paired, I had nut straight on the flop, trips not on the turn still with nut straight;
        - other board I have nut house with overhouse avail.
        The reason I am betting is because opp bet on the flop when there is a straight completed** this is very crucial,
        so 99% he will only have the straight and not the house that i have.

        Ohh it is betting :) let's see why I think semi bluff/equity. I should get it in though if he raises for sure.

        Yepp it is from new_bot_run20 scenario8; similar situation where house with overhouse avail where it wasn't there on the flop and
        other flop I have nut straight on board paired
        """
        my_position = 3
        num_list = [12, 10, 9, 9, 8, 6]
        suit_list = ['D', 'S', 'C', 'D', 'S', 'C']
        big_blind = 0.4

        turn1, turn2 = [[10, 'C'], [6, 'D'], [6, 'H'], [3, 'D']], [[11, 'H'], [8, 'H'], [8, 'D'], [7, 'D']]
        pot_size = 32.4
        total_pot_incl_bets = 32.4
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 2.2
        SPR_of_table_not_including_me = {4: 3.3, 5: 0, 6: 0, 1: 0, 2: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}
        # action_on_flop = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'C'], [6, 'D'], [3, 'D']], [[11, 'H'], [8, 'H'], [7, 'D']], my_position, extra_information)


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


# scenario6 1:29:33
    def test_new_bot_run_scenario6(self):
        """
        Check that I am BETTING after it was checked round on the flop.
        For sure should bet, and fold to raise. and check call if heads up on river and someone bets.

        Nope it's not. Let's get it to BET for sure, after flop was checked.

        CODEWISE:
        - Checked on flop where board paired tcp, I just have trips.
        - On turn I have second nut house.
        - Other turn I have flush above 10 (made on flop but doesn't matter i think, actually yes it does).
        OOP full ring so keep it tight, i.e. code out that the flush was completed on the flop.
        """
        my_position = 1
        num_list = [13, 10, 6, 5, 4, 2]
        suit_list = ['D', 'C', 'H', 'S', 'C', 'D']
        big_blind = 0.4

        turn1, turn2 = [[13, 'C'], [13, 'S'], [12, 'D'], [6, 'S']], [[9, 'C'], [7, 'C'], [3, 'D'], [2, 'C']]
        pot_size = 8.4
        total_pot_incl_bets = 8.4
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 5
        no_players_in_pot = 6
        my_SPR_before_any_betting = 6.62
        SPR_of_table_not_including_me = {2: 17.61, 3: 8.81, 4: 28.45, 5: 2.21, 6: 3.59}
        stack_tracker_start_of_street = {1: 55.63, 2: 147.91, 3: 74.04, 4: 238.94, 5: 18.6, 6: 30.13}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': False, 'checked_on_turn': True, 'pos_of_bettor_on_turn': None}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list,  [[13, 'C'], [13, 'S'], [12, 'D']], [[9, 'C'], [7, 'C'], [2, 'C']], my_position, extra_information)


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


# scenario7 continuation flop scenario7
    def test_new_bot_run_scenario7(self):
        """
        Continuation from flop scenario3;
        On the turn I have AKQJ10 straight with a flush draw on turn which I don't have (nothing compelted on flop)
        other turn I have two pair with nut flush draw.

        hmmm it's folding...
        So let's correct it.

        CRUCIAL THING HERE IS THAT THE AKQJ10 STRAIGHT WAS NOT THERE ON THE FLOP!
        TODO: consider adding that someone, including myself BET, but don't think I would play it differently if someone didn't bet.
        """
        my_position = 6
        num_list = [14, 13, 7, 4, 2, 2]
        suit_list = ['D', 'H', 'C', 'S', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[12, 'H'], [11, 'H'], [10, 'C'], [4, 'C']], [[8, 'S'], [7, 'H'], [4, 'D'], [3, 'D']]
        pot_size = 25.0
        total_pot_incl_bets = 25.0
        biggest_bet = 0
        chips_detection = {2: False, 3: True, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: False, 5: True, 6: True, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR_before_any_betting = 2.9
        SPR_of_table_not_including_me = {3: 0.0, 4: 5.83, 5: 0.0, 6: 0.0, 1: 7.0}
        stack_tracker_start_of_street = {2: 72.5, 3: 0, 4: 145.82, 5: 0, 6: 0, 1: 174.88}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [10, 'C'], [4, 'C']], [[7, 'H'], [4, 'D'], [3, 'D']], my_position, extra_information)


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