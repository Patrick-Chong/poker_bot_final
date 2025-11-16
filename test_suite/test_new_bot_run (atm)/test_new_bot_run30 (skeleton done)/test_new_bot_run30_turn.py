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
                     pos_of_bettor_on_flop, chips_detection, short_stack_all_in_bet):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection,
                                                                                short_stack_all_in_bet)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # scenario1 00:56
    def test_new_bot_run_scenario1_1(self):
        """
        Consider checking? I would in real life (BUT SHOULDN'T! - SEE LOGIC BELOW)

        CODEWISE:
        TODO: JUST TO PUT EMPHASIS ON:
        ***********************
        - IF I HAVE A BIG DRAW on other turn or something rated, then check and faint weakness.
        But if I have NOTHING, then BET, because I WANT FOLDS!!!
        ************************

        It falls under absolute_nuts rating- so add a special case in there, just like with FLOP.

        So given the above logic, in this case I have basically nothing on the other turn, so I like a BET.
        Because even draw wise I have like 3 cards in the deck that helps me.

        However, I will add a special case, where we have overhouse like here, but on other board I have any straight + flush draw.
        AND the bettor on flop is in position to me CHECK RAISE!
        BUT IT NEEDS TO BE A SPECIAL CHECK RAISE, BECAUSE THE NORMAL ONE IS ALREADY SET,
        SO IT WOULD BE SOMETHING LIKE CHECK IF NO ONE BET, AND BET IF SOMEONE BET!
        (clever- setting a manual check raise).
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [7, 'S'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # scenario1 same as above scenario
    def test_new_bot_run_scenario1_2(self):
        """
        Same scenario as above but on other turn I have any flush and straight draw.
        To check that it is running through the special case logic.
        """
        my_position = 1
        num_list = [10, 8, 8, 7, 5, 4]
        suit_list = ['H', 'S', 'H', 'H', 'H', 'H']
        big_blind = 0.6

        turn1, turn2 = [[8, 'D'], [7, 'D'], [3, 'S'], [3, 'D']], [[11, 'S'], [6, 'H'], [4, 'D'], [2, 'H']]
        pot_size = 15.0
        total_pot_incl_bets = 15.0
        biggest_bet = 0
        chips_detection = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {2: True, 3: False, 4: True, 5: False, 6: False, 1: False}
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 0
        my_SPR_before_any_betting = 3.75
        SPR_of_table_not_including_me = {2: 0.0, 3: 2.65, 4: 0.0, 5: 5.29, 6: 6.4}
        stack_tracker_start_of_street = {1: 56.25, 2: 0, 3: 39.68, 4: 0, 5: 79.37, 6: 96.01}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 3.0,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 15.0,
                             'total_pot_incl_bets_on_turn': 15.0}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'D'], [7, 'D'], [3, 'S']], [[11, 'S'], [7, 'S'], [2, 'H']],
                               my_position, extra_information)

        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                      suit_list,
                                                                                                      turn1, turn2,
                                                                                                      extra_information,
                                                                                                      AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
            hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
            extra_information, no_players_to_act_ahead_of_me,
            my_SPR_before_any_betting, has_it_been_three_bet,
            no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
            extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# scenario2 04:47
    def test_new_bot_run_scenario2(self):
        """
        TODO: NOTHING TO DO, JUST NOTE OTHER PLAYER'S PLAY (Frankenst8)
            BUT WHEN I REWATCH IT, IT ISN'T SO GREAT, SOMEONE COULD CHECK RAISE IN THE WEEDS.

        NOTE THE BLUFF/SEMI-BLUFF FROM THE GUY; WHETHER HE HAS IT OR NOT
        IT IS A GOOD BET. In that he is doing it in position.
        """


# scenario3 14:07
    def test_new_bot_run_scenario3(self):
        """
        TODO: add below scenario
        Should be betting this, I intervened manually to bet as it wa checking.

        Codewise;
        - second nut house tcp
        - checked around on the flop
        BET, if I have anything rated/weak on other turn.

        - if I am IP, then BET even if nothing rated on other turn.
        """
        my_position = 3
        num_list = [14, 12, 10, 7, 4, 2]
        suit_list = ['S', 'D', 'D', 'S', 'H', 'S']
        big_blind = 0.6

        turn1 = [[11, 'S'], [11, 'C'], [5, 'C'], [4, 'H']]
        turn2 = [[10, 'C'], [7, 'D'], [3, 'H'], [2, 'C']]
        pot_size = 8.4
        total_pot_incl_bets = 8.4
        biggest_bet = 0
        chips_detection = {3: False, 4: False, 5: False, 6: False, 1: False, 2: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {4: False, 5: True, 6: False, 1: True, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 0
        my_SPR_before_any_betting = 6.89
        SPR_of_table_not_including_me = {4: 4.03, 5: 0.0, 6: 7.98, 1: 0.0, 2: 7.37}
        stack_tracker_start_of_street = {3: 57.9, 4: 33.83, 5: 0, 6: 67.04, 1: 0, 2: 61.93}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 8.4,
                             'total_pot_incl_bets_on_flop': 8.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 8.4,
                             'total_pot_incl_bets_on_turn': 8.4}
        # action_on_turn = CALL

        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'S'], [5, 'C'], [4, 'H']], [[10, 'C'], [3, 'H'], [2, 'C']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario4 17:05
    def test_new_bot_run_scenario4(self):
        """
        Note if flush didn't come in on second turn, should I call?
        I think so, what is the guy repping, quads??

        CODEWISE:
        i.e. if I had top set nothing completed one turn and other top card paired, and it was checked on flop
        we are heads up and he bet into me and SPR >= 4
        AND let's say that the non-paired card on turn that is paired is <= 7.

        If say the jacks, top card paired.

        I would say if SPR >= 3 I would call, esp heads up.
        But even multi-way, more equity. But make sure I AM LAST TO ACT multi-way.

        N.B. in this scenario the flush completed, so I am tweaking it so the flush does not complete.

        ADDED RIVER SCENARIO4: if higher non-paired card hits on river and other board nothing completed or weird straight completed (with say ONE combination
            of straight completed max), BET if checked to me. And consider calling a BET.
        """
        my_position = 4
        num_list = [14, 10, 10, 8, 6, 4]
        suit_list = ['S', 'S', 'D', 'H', 'S', 'D']
        big_blind = 0.6

        turn1 = [[11, 'S'], [11, 'C'], [5, 'C'], [4, 'H']]
        turn2 = [[10, 'C'], [7, 'D'], [3, 'H'], [2, 'C']]
        pot_size = 13.5
        total_pot_incl_bets = 27.0
        biggest_bet = 13.5
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {5: True, 6: True, 1: False, 2: True, 3: True, 4: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 4.0
        SPR_of_table_not_including_me = {5: 0.0, 6: 0.0, 1: 6.32, 2: 0.0, 3: 0.0}
        stack_tracker_start_of_street = {4: 54.0, 5: 0, 6: 0, 1: 85.35, 2: 0, 3: 0}
        stack_tracker_my_turn_on_turn = {4: 54.0, 5: 0, 6: 0, 1: 71.85, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 1, 'pot_size_on_flop': 4.5,
                             'total_pot_incl_bets_on_flop': 9.0, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 1, 'pot_size_on_turn': 13.5,
                             'total_pot_incl_bets_on_turn': 27.0}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario5 22:04
    def test_new_bot_run_scenario5(self):
        """
        TODO: below is now folding, ever since I changed absolute_nuts only to having nut overhouse.
        It is raising, I much prefer a call unless I have TOP set.
        If I am dead on other turn since it is completed.

        If I had anything decent on other board I don't HATE a raise here, especially since top card two of them are on turns;
        one is on each turn.
        But if there was just one J, then for sure no matter what just call.

        if it has been 3-bet, and I have SPR higher, consider FOLDING for sure, if I have nothing on the other board.
        And DEFINITELY if not two J J on boards

        """
        my_position = 6
        num_list = [14, 12, 9, 9, 5, 4]
        suit_list = ['D', 'C', 'C', 'D', 'C', 'C']
        big_blind = 0.6

        turn1 = [[11, 'D'], [10, 'H'], [5, 'H'], [2, 'H']]
        turn2 = [[11, 'C'], [9, 'H'], [7, 'S'], [7, 'H']]
        pot_size = 2.4
        total_pot_incl_bets = 7.2
        biggest_bet = 2.3999999999999986
        chips_detection = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: False, 4: False, 5: True, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 24.75
        SPR_of_table_not_including_me = {1: 0.0, 2: 0.0, 3: 42.63, 4: 11.25, 5: 46.88}
        stack_tracker_start_of_street = {6: 59.4, 1: 0, 2: 0, 3: 102.32, 4: 27.0, 5: 112.51}
        stack_tracker_my_turn_on_turn = {6: 59.4, 1: 0, 2: 0, 3: 99.92, 4: 24.6, 5: 0}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 2.4,
                             'total_pot_incl_bets_on_flop': 2.4, 'i_bet_on_turn': True, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 4, 'pot_size_on_turn': 2.4,
                             'total_pot_incl_bets_on_turn': 7.2, 'my_on_river_action': 'CALL'}
        # action_on_turn = BET

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario6 23:19
    def test_new_bot_run_scenario6(self):
        """
        TODO: change below. CONSIDER ADDING, BUT LOOK ON RIVER.
            YOU ARE NOT IN GREAT SHAPE AT ALL!
            SO MAYBE DON'T ADD :)
            GOES TO SHOW ONLY PLAYING NUTTED MADE HANDS ON TURN!!!

        Not the easiest to code, but if A2345 straight
        completed not likely someone has it but could do.
        And I have top two pair with high flush draw.

        And nothing completed on other turn and I have two decent pairs

        And crucially, it was checked on flop;
        and I am IP to bettor on turn, I would call once.
        """
        my_position = 2
        num_list = [14, 13, 11, 8, 6, 2]
        suit_list = ['S', 'D', 'C', 'D', 'C', 'H']
        big_blind = 0.2

        turn1, turn2 = [[8, 'H'], [6, 'S'], [4, 'C'], [3, 'D']], [[13, 'H'], [11, 'D'], [7, 'D'], [6, 'H']]
        pot_size = 1.8
        total_pot_incl_bets = 5.4
        biggest_bet = 3.6000000000000005
        chips_detection = {2: False, 3: False, 4: False, 5: True, 6: True, 1: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR_before_any_betting = 25.46
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        stack_tracker_start_of_street = {2: 45.82, 3: 20.69, 4: 19.76, 5: 19.15, 6: 16.07, 1: 23.96}
        stack_tracker_my_turn_on_turn = {2: 45.82, 3: 20.69, 4: 19.76, 5: 17.35, 6: 14.27, 1: 0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 6,
                             'my_on_river_action': 'CALL'}
        # action_on_turn = FOLD

        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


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

# scenario7 24:28
    def test_new_bot_run_scenario7(self):
        """
        After checked on flop I would for sure bet this on turn.

        CODEWISE:
        - Both Straights closed completed on flop, nothing changed on turn, and I have second set with top set blocker.
        OR I have top set.
        We are 4 ways; code this in I don't love this full ring.
        BET out if checked on flop and nothing changed on turn.
        - AHHHH CRUCIALLY, check that on the turn where I have set, that there is only ****ONE**** combination that completes the straight. Q J in this case.

        TODO: on river add that if turn where I had top/middle set with blocker nothing changes, and someone is IP to me
            and I check to them and they bet, call it. If they have the patience not to BET being IP, they deserve it.
        """
        my_position = 2
        num_list = [14, 13, 13, 12, 5, 2]
        suit_list = ['C', 'H', 'D', 'D', 'D', 'D']
        big_blind = 0.6

        turn1 = [[14, 'S'], [13, 'C'], [10, 'D'], [7, 'S']]
        turn2 = [[10, 'S'], [8, 'S'], [7, 'D'], [5, 'H']]
        pot_size = 8.4
        total_pot_incl_bets = 8.4
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: True, 4: True, 5: False, 6: False, 1: False, 2: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 0
        my_SPR_before_any_betting = 6.89
        SPR_of_table_not_including_me = {3: 0.0, 4: 0.0, 5: 10.03, 6: 2.32, 1: 15.38}
        stack_tracker_start_of_street = {2: 57.9, 3: 0, 4: 0, 5: 84.29, 6: 19.5, 1: 129.23}
        stack_tracker_my_turn_on_turn = {}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 8.4,
                             'total_pot_incl_bets_on_flop': 8.4, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'pos_of_bettor_on_turn': None, 'pot_size_on_turn': 8.4,
                             'total_pot_incl_bets_on_turn': 8.4}
        # action_on_turn = CALL


        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, 'H'], [6, 'S'], [4, 'C']], [[13, 'H'], [11, 'D'], [6, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario8 46:54
    def test_new_bot_run_scenario8(self):
        """
        Interesting spot here after min-bet on flop!

        Given spr <= 1.5, it should absolutely BET. And it is.

        But if my SPR was higher I would prefer a check-call for sure.
        But nope it is betting.
        TODO: consider checking if SPR was say in the neighbourhood of 4?
            It's hard to code out these specific SPR scenarios.
            IDEA: is to only play nuts and play passively OOP
            and ONLY play aggro in position, makes things so much easier and it would be the correct play.
            Unless SPR is shallow of course.
        """
        my_position = 1
        num_list = [14, 12, 12, 10, 9, 7]
        suit_list = ['C', 'C', 'D', 'C', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[12, 'S'], [9, 'H'], [6, 'H'], [2, 'D']], [[14, 'H'], [14, 'S'], [11, 'H'], [8, 'S']]
        pot_size = 33.9
        total_pot_incl_bets = 33.9
        biggest_bet = 0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {3: False, 4: False, 5: False, 6: False, 1: True, 2: False}
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 5
        my_SPR_before_any_betting = 6
        SPR_of_table_not_including_me = {3: 11.49, 4: 10.98, 5: 10.64, 6: 8.93, 1: 13.31}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        short_stack_all_in_bet = False
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'H'], [6, 'H'], [2, 'D']], [[14, 'H'], [11, 'H'], [8, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario9 57:46
    def test_new_bot_run_scenario9(self):
        """
        Continuation flop scenario 14.

        CRUCIAL SPOT HERE.

        ADD THIS SCENARIO AND REASONING.

        Note the power of two pair.
        WHen 3 of the straight nuts are blocked short-handed.

        CODEWISE:
        - I was aggressor on flop, and I am IP checked to me on turn
        - We are SHORT-HANDED
        - I have some flush draw and some set on one turn,
        - Other turn I have top two pair (was dry on flop) and on turn straight closed completed
        but 3 of the nut straight nums (same num, 4 in this case) are blocked by me holding it and it being on other turn.

        BET.

        Check on river is say SPR is <= 1.5 and >= 1.5; I did hit some straight on one; should for sure call.
        """
        my_position = 4
        num_list = [11, 10, 8, 6, 4, 4]
        suit_list = ['H', 'H', 'D', 'S', 'C', 'D']
        big_blind = 0.6

        turn1, turn2 = [[13, 'D'], [7, 'D'], [4, 'H'], [3, 'S']], [[10, 'C'], [6, 'D'], [3, 'C'], [2, 'S']]
        pot_size = 12
        total_pot_incl_bets = 12
        biggest_bet =0
        chips_detection = {2: False, 3: False, 4: False, 5: False, 6: False, 1: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 4.5
        SPR_of_table_not_including_me = {3: 10, 5: 0, 6: 0, 1: 0, 2: 3.1}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 4}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [7, 'D'], [4, 'H']], [[10, 'C'], [6, 'D'], [2, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition



# scenario10 1:14:39
    def test_new_bot_run_scenario10(self):
        """
        One to add to special turn plays?
        The bet is > 30% pot which is why it is a real bet.

        See how it plays out, I 100% should call this.
        After it was checked on flop.

        CODEWISE:
        - checked on flop, on turn someone bet and I am IP, not 3-bet.
        - I have ANY set on one flop nothing completed
        - other flop, straight completed but two flush draws on turn, and I have nut flush draw
        or two way flush draw.
        (Since it was checked on flop, SPR will be quite high)

        TODO: add on river if any flush completes, and nothing completes on other board or weird straight completes on other board that I BET
            if heads up and it is checked to me.
            And add other river scenarios you can think of.
        """
        my_position = 5
        num_list = [14, 13, 5, 4, 4, 2]
        suit_list = ['S', 'C', 'S', 'S', 'D', 'S']
        big_blind = 0.6

        turn1, turn2 = [[12, 'S'], [9, 'S'], [8, 'H'], [5, 'H']], [[13, 'S'], [7, 'C'], [4, 'C'], [2, 'H']]
        pot_size = 7.2
        total_pot_incl_bets = 9.6
        biggest_bet = 2.3999999999999986
        chips_detection = {5: False, 6: False, 1: False, 2: True, 3: False, 4: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        fold_tracker = {6: False, 1: False, 2: False, 3: True, 4: True, 5: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 4
        my_SPR_before_any_betting = 20.21
        SPR_of_table_not_including_me = {6: 17.33, 1: 3.67, 2: 7.45, 3: 14.58, 4: 9.94}
        stack_tracker_start_of_street = {5: 145.52, 6: 124.8, 1: 26.42, 2: 53.65, 3: 104.99, 4: 71.54}
        stack_tracker_my_turn_on_turn = {5: 145.52, 6: 124.8, 1: 26.42, 2: 51.25, 3: 0, 4: 0}
        am_i_in_position_to_bettor = True
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 7.2,
                             'total_pot_incl_bets_on_flop': 7.2, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'pos_of_bettor_on_turn': 2, 'pot_size_on_turn': 7.2,
                             'total_pot_incl_bets_on_turn': 9.6}


        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [9, 'S'], [5, 'H']], [[13, 'S'], [7, 'C'], [2, 'H']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


# scenario11 1:16:25
    def test_new_bot_run_scenario11(self):
        """

        Check that I am just calling on the turn if SPR is in range of 4;
        not worth getting it in when I could be dead on other turn
        or likely am.

        Nicee it is calling only.
        """
        my_position = 4
        num_list = [14, 10, 10, 9, 6, 5]
        suit_list = ['H', 'S', 'H', 'S', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[13, 'H'], [12, 'H'], [6, 'H'], [2, 'H']], [[11, 'D'], [11, 'H'], [8, 'D'], [7, 'S']]
        pot_size = 27.9
        total_pot_incl_bets = 41.85
        biggest_bet = 13.95
        chips_detection = {4: False, 5: False, 6: False, 1: True, 2: False, 3: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 9.48
        SPR_of_table_not_including_me = {5: 0, 6: 0, 1: 2.5, 2: 0, 3: 0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'FOLD', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 3, 'pot_size_on_flop': 18.0,
                             'total_pot_incl_bets_on_flop': 24.6}
        # action_on_flop = FOLD
        short_stack_all_in_bet = False
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [12, 'H'], [6, 'H']], [[11, 'D'], [11, 'H'], [7, 'S']], my_position, extra_information)


        hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(
            guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
             hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
             extra_information, no_players_to_act_ahead_of_me,
             my_SPR_before_any_betting, has_it_been_three_bet,
             no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
             extra_information.get('pos_of_bettor_on_flop'), chips_detection, short_stack_all_in_bet)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition