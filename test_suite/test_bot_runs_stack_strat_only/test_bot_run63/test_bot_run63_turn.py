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
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # bot_run63, 00:53
    def test_bot_run_scenario1(self):
        """
        I checked on the flop, which is okay because I am not in position, and
        although I have nut straight on one flop, I didn't have anything on the other.
        But on the turn I should not fold to a BET.

        Now that I have nut straight on one turn and other turn I have non-nut straight
        draw on straight completed flop and a flush draw.

        Way to code it is that if I am aggressor on flop or checked on flop.
        And i have nut straight on both flop and turn, and on turn other
        board I have ANYTHING, then I should call at the very least!

        I should have raised - I should raise actually.
        """
        my_position = 4
        num_list = [11, 10, 10, 7, 5, 4]
        suit_list = ['H', 'H', 'C', 'S', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'H'], [11, 'S'], [9, 'H'], [2, 'D']], [[14, 'D'], [13, 'D'], [12, 'S'], [7, 'H']]
        pot_size = 1.8
        total_pot_including_bets = 1.8
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey'}
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: False}
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR = 22.872222222222224
        my_SPR_before_any_betting = 22.872222222222224
        SPR_of_table_not_including_me = {4: 22.872222222222224, 5: 10.944444444444445, 6: 20.394444444444446, 1: 16.05,
                                         2: 8.216666666666667, 3: 24.63888888888889}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True}
        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'H'], [11, 'S'], [2, 'D']], [[14, 'D'], [13, 'D'], [12, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # bot_run63, 06:51
    def test_bot_run_scenario2(self):
        """
        I should fold after opp raised but it called.

        It did detect a 3-bet, the issue is that it also detected;

        I called or bet, and a small raise was detected so I am treating it as a calland calling it myself,
        bet_amount calculated is 35.0

        Need TO CHECK HOW THIS IS CALCULATED, ORRR
        DEFAULT THAT IF I BET AND ANOTHER ORANGE ON THE BOARD IT HAS BEEN 3-BET.

        Because if I bet it will NEVER be a MIN-BET so I know any orange
        ahead of me will 99% be a real raise. 

        ADDING:
        - The logic was the other way round for detecting if a tiny raise was made, corrected now.
        - Also add that if has_it_been_three_bet=True, then automatically, a real raise is detected.


        ONE OTHER THING I NOTICED - guy_to_right_bet_size = 0  throughout???
        I do BET on the turn, which is fine that guy_to_right_bet_size = 0, but then when it raises
        and it comes back to me to act, it should have a value!

        - Adding that if has_it_been_three_bet=True, then set guy_to_right_bet_size = pot_size.
        """
        my_position = 4
        num_list = [13, 13, 12, 8, 7, 3]
        suit_list = ['S', 'D', 'C', 'C', 'D', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'S'], [11, 'S'], [7, 'H'], [3, 'D']], [[11, 'D'], [9, 'D'], [5, 'H'], [4, 'D']]
        pot_size = 8.75
        total_pot_including_bets = 8.75
        guy_to_right_bet_size = 8.75
        has_it_been_three_bet = True
        player_plaques = {4: 'grey', 5: 'grey', 6: 'grey', 1: 'blue', 2: 'grey', 3: 'grey'}
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 4
        my_SPR = 0.0
        my_SPR_before_any_betting = 0.0
        SPR_of_table_not_including_me = {4: 0.0, 5: 6.498285714285714, 6: 0.0, 1: 7.448, 2: 0.0, 3: 0.9028571428571429}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False}

        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [11, 'S'], [7, 'H']], [[9, 'D'], [5, 'H'], [4, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'FOLD'
        assert not check_raise_hand_condition

# bot_run63, 18:02
    def test_bot_run_scenario3(self):
        """

        """
        my_position = 6
        num_list = [10, 9, 7, 4, 3, 3]
        suit_list = ['C', 'D', 'C', 'H', 'S', 'C']
        big_blind = 0.2

        turn1, turn2 = [[14, 'D'], [10, 'S'], [9, 'S'], [3, 'D']], [[12, 'C'], [11, 'D'], [7, 'H'], [6, 'C']]
        pot_size = 4.2
        total_pot_including_bets = 8.4
        guy_to_right_bet_size = 4.2
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'orange'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 6
        my_SPR = 9.399999999999999
        my_SPR_before_any_betting = 9.399999999999999
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 17.276190476190475, 3: 7.185714285714285, 4: 0,
                                         5: 4.6952380952380945}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [10, 'S'], [9, 'S']], [[11, 'D'], [7, 'H'], [6, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'FOLD'
        assert not check_raise_hand_condition

    # bot_run63, 24:30
    def test_bot_run_scenario4(self):
        """
        In this scenario I fold on the turn, which I think is okay.

        But I want to test what happens if my SPR <= 1 or my opponent's is <= 1, then I would want to call and go all in
        Since I have nut straight on one turn, but nothing other where flush completed.
        """
        my_position = 5
        num_list = [13, 13, 11, 10, 8, 5]
        suit_list = ['H', 'C', 'C', 'H', 'H', 'D']
        big_blind = 0.2

        turn1, turn2 = [[14, 'S'], [7, 'S'], [6, 'S'], [3, 'C']], [[12, 'H'], [9, 'C'], [8, 'D'], [6, 'D']]
        pot_size = 12
        total_pot_including_bets = 24
        guy_to_right_bet_size = 12
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'blue', 3: 'blue', 4: 'grey', 5: 'orange'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 0
        my_SPR = 1
        my_SPR_before_any_betting = 1  # SPR was 3-4 in the real scenario, but want to test in this case that if SPR <= 1 that I get it in.
        SPR_of_table_not_including_me = {6: 0, 1: 0, 2: 17.276190476190475, 3: 7.185714285714285, 4: 0,
                                         5: 4.6952380952380945}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': True,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[7, 'S'], [6, 'S'], [3, 'C']], [[12, 'H'], [9, 'C'], [8, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run63, 25:46
    def test_bot_run_scenario5(self):
        """
        I am getting it in because SPR of others detected as something extremely low, but in
        the video this is not the case!

        Ahh the two SPR's are the same of opp, one looks right the other is wrong as it is much higher.
        So I'm sure the stacks were misdetected and set as the same as each other.

        ADDING - stack_tracker to logging.

        STACKS ARE BEIN GMISDETECTED BIG TIME!!!!
        fROM THE FLOP ONWARDS; THE STACK IS BEING SET TO MY OWN.
        AND MY SPR DOESN'T LOOK LIKE IT'S BEING DETECTED COIRRECTLY EITHER.

        CHECK!!!

        CAN'T REALLY CHECK WITHOUT KNOWING STACK_TRACKER - ADDED IT TO LOGGING.
        """
        my_position = 6
        num_list = [13, 11, 9, 8, 3, 2]
        suit_list = ['D', 'H', 'S', 'C', 'S', 'D']
        big_blind = 0.2

        turn1, turn2 = [[14, 'S'], [7, 'S'], [6, 'S'], [3, 'C']], [[12, 'H'], [9, 'C'], [8, 'D'], [6, 'D']]
        pot_size = 4.0
        total_pot_including_bets = 6.76
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {6: 'grey', 1: 'grey', 2: 'grey', 3: 'blue', 4: 'grey', 5: 'grey'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR = 0.057692307692307696
        my_SPR_before_any_betting = 0.057692307692307696
        SPR_of_table_not_including_me = {6: 0.057692307692307696, 1: 0.057692307692307696, 2: 0.0, 3: 0.0, 4: 0.0,
                                         5: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': True, 'opp_bet_on_turn': False,
                             'checked_on_turn': False, 'my_on_river_action': 'CALL'}

        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'H'], [13, 'C'], [10, 'H']], [[14, 'C'], [11, 'S'], [9, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # bot_run63 28:22
    def test_bot_run_scenario6(self):
        """
        Not sure why I am calling on the turn - I have nothing, literally.

        Pot_size is misdetected but I am using total_pot_including_bets to calculate SPR, so that is calculated correctly.

        AHH, guy_to_right_bet_size=0! So it is thinking that it is checking...

        Ahh got it - guy_to_right_bet_size = 0, because pot_size is misdetected and I set guy_to_right_bet_size = 0
        based on comparing pot_size and total_pot_size!!!!

        ADDING:
        - raising Exception if pot_size misdetected, it won't break the bot, it will just say something and fold the
        current hand and move to the next street.
        """
        my_position = 3
        num_list = [14, 11, 11, 8, 6, 4]
        suit_list = ['S', 'S', 'D', 'C', 'D', 'S']
        big_blind = 0.2

        turn1, turn2 = [[13, 'D'], [10, 'S'], [9, 'D'], [5, 'C']], [[14, 'D'], [9, 'H'], [7, 'C'], [6, 'C']]
        pot_size = 710.0
        total_pot_including_bets = 14.2
        guy_to_right_bet_size = 0
        has_it_been_three_bet = False
        player_plaques = {3: 'grey', 4: 'grey', 5: 'grey', 6: 'grey', 1: 'orange', 2: 'grey'}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 2.7105633802816906
        my_SPR_before_any_betting = 2.7105633802816906
        SPR_of_table_not_including_me = {3: 2.7105633802816906, 4: 0.0, 5: 0.0, 6: 0.0, 1: 2.71830985915493, 2: 0.0}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'i_bet_on_turn': False, 'opp_bet_on_turn': False,
                             'checked_on_turn': True, 'my_on_river_action': 'BET'}

        # action_on_flop = CALLd just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [9, 'D'], [5, 'C']], [[14, 'D'], [7, 'C'], [6, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table_not_including_me,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition