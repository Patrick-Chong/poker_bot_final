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
                     my_SPR_before_any_betting, has_it_been_three_bet, SPR_of_table,
                     no_players_in_pot, am_i_in_position_to_bettor, AMHOF, SPR_of_table_not_including_me,
                     pos_of_bettor_on_flop, bet_tracker={}):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, bet_tracker)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # dr17_turn scenario1 2:06
    def test_detection_rec_scenario1(self):
        """
        Checking that I do check in this scenario, rather than BET, which is what I did in game- I was playing, not bot.

        I was aggressor on flop, I had some wrap on two-toned flop where I did not have flush draw.
        board paired on the turn.
        Other flop I had top two pair with some straight draw, rainbow flop.
        Made second nut straight on the turn.

        Heads up all the way, checked to me on the turn IP.

        I bet on the turn, he calls then POPs the river, when I still have second nut straight on one river, and
        second nut straight on other river too but board is paired ofc.

        NOT SURE ACTUALLY IF I PREFER A BET OR CHECK ON TURN - I DON'T MIND EITHER, I PREFER A BET ACTUALLY.
        Given how it is played, and the SPR.

        But a pot size BET on river I should 100% fold. he likely has nut straight in which case I am getting scooped.

        It is betting on turn, and folding to a bet on the turn, I don't hate it. Leave it as it is.

        ACTUALLY IT IS FLOWING THROUGH GENERIC CODE THAT SIMPLY SAYS THAT IF HEADS UP AND I WAS AGGRESOR ON FLOP,
        AND CHECKED TO ME IP ON TURN, THEN BET IF SPR >= 3.
        Without this, it is checking.
        """
        my_position = 6
        num_list = [14, 12, 11, 10, 8, 5]
        suit_list = ['S', 'C', 'D', 'S', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[10, 'H'], [9, 'H'], [9, 'S'], [2, 'D']], [[12, 'H'], [10, 'D'], [9, 'D'], [2, 'C']]
        biggest_bet = 0.0
        pot_size = 22.5
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        fold_tracker = {1: True, 2: True, 3: True, 4: True, 5: False, 6: False}
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR = 895.56
        my_SPR_before_any_betting = 895.56
        stack_tracker_start_of_street = {6: 201.5, 1: 0, 2: 0, 3: 0, 4: 0, 5: 114.4}
        stack_tracker_my_turn_on_turn = {6: 201.5, 1: 0, 2: 0, 3: 0, 4: 0, 5: 114.4}
        SPR_of_table_not_including_me = {6: 0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 508.44}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        # action_on_turn = BET
        bet_tracker = {5: False, 2: False, 4: False, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'H'], [9, 'H'], [2, 'D']], [[12, 'H'], [10, 'D'], [2, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # dr18_turn scenario2 4:08
    def test_detection_rec_scenario2(self):
        """
        Nothing to do with analysis, my stack is detected as 1.7, when in all other cases in this hand
        it is detected as 176.6.
        This is dangerous because I play very aggro getting it in if my stack is low.

<<<<<<< HEAD
        I am adding the function validate_stack_trackers() to app_old.py for every street.
||||||| e8ffbae
        I am adding the function validate_stack_trackers() to app.py for every street.
=======
        I am adding the function validate_stack_trackers() to app_new.py for every street.
>>>>>>> 263bd42b1f11efc33f0a503ac82d15ac77356462
        """
        return 'nothing to do, was stack misdetected see function notes '

# dr17_turn scenario3 6:09
    def test_detection_rec_scenario3(self):
        """
        Tricky scenario this one.

        I am checking that it FOLDs, as I do in game correctly as seen by the outcome, and other players' hands.
        When I say outcome I don't mean who won, I mean how slim I was drawing on turn; and how badly I am getting
        ROLLED on the turn.

        It's currently getting it in, which is incorrect.

        WELL after some thought, I think it's just a cooler TBH.
        Odds of the other guy having 89, when 3 of the 9's are accounted for

        TODO: NOTE WHY IT IS IMPORTANT TO PLAY HIGH SUITED HANDS!!!!!
        IT TOTALLY DOMINATES OTHER HANDS.

        bababamama is rolling everything.
        """
        my_position = 1
        num_list = [12, 11, 9, 9, 8, 4]
        suit_list = ['C', 'C', 'H', 'C', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [13, 'C'], [12, 'S'], [9, 'D']], [[12, 'H'], [10, 'C'], [7, 'H'], [6, 'D']]
        biggest_bet = 108
        pot_size = 27
        is_pot_size_same_as_total_pot_size = False
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 3
        my_SPR = 1.01
        my_SPR_before_any_betting = 6
        SPR_of_table_not_including_me = {6: 0, 2: 0, 3: 0, 4: 2.5, 5: 10, 1:7}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': True,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {5: True, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [12, 'S'], [9, 'D']], [[12, 'H'], [10, 'C'], [6, 'D']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# dr17_turn scenario4 11:50
    def test_detection_rec_scenario4(self):
        """
        Checked on the flop.

        On the turn I am IP (second last to act full-ring table).

        I have nut straight closed with nut flush draw and a set.
        Other turn I have just higher than 10 flush draw; straight is completed.

        What makes me want to 3-bet is that I have 2 of the nut straight cards and a third one is on the other turn.
        So there is just one last of those cards left in the deck.
        (BUT THIS LAST PART LEAVE OUT).

        Code it exactly as per above to 3-bet; someone BET into me, but has not been 3-bet.


        It's actually FOLDING!

        TODO: add later, quite a lot to code, maybe leave out the part where I am blocking the nut straight on
        other board where I have higher than 10 flush draw
        """
        my_position = 5
        num_list = [13, 12, 10, 9, 7, 7]
        suit_list = ['S', 'H', 'S', 'C', 'H', 'C']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [6, 'H'], [4, 'C'], [3, 'H']], [[14, 'D'], [8, 'H'], [7, 'S'], [6, 'S']]
        biggest_bet = 8
        pot_size = 12
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 5
        my_SPR = 11
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {6: 10, 2: 10, 3: 0, 4: 11, 1:11}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: True, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [6, 'H'], [3, 'H']], [[14, 'D'], [8, 'H'], [6, 'S']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# dr17_turn scenario4 13:22
    def test_detection_rec_scenario5(self):
        """
        Continuation from flop scenario, where I was aggressor.
        Both flops rainbow I had top set one flop other flop open-ended straight draw.

        On turn I hit my straight but second nut straight. Also have second nut flush draw to go with it.

        Other board I have second set now.

        SPR is about 3. Should defo BET.

        It is indeed betting :)
        """
        my_position = 5
        num_list = [13, 12, 10, 9, 7, 7]
        suit_list = ['S', 'H', 'S', 'C', 'H', 'C']
        big_blind = 0.6

        turn1, turn2 = [[11, 'H'], [6, 'S'], [5, 'D'], [3, 'S']], [[12, 'H'], [9, 'S'], [6, 'D'], [4, 'C']]
        biggest_bet = 0
        pot_size = 28.8
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR = 10
        my_SPR_before_any_betting = 10
        SPR_of_table_not_including_me = {6: 0, 2: 0, 3: 0, 4: 3.2, 5:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: True, 1: False, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'H'], [5, 'D'], [3, 'S']], [[9, 'S'], [6, 'D'], [4, 'C']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

# dr17_turn scenario6 15:38
    def test_detection_rec_scenario6(self):
        """
        Checking that I do BET out.

        Checked on flop.

        One flop board paired I have nothing on flop, but on turn I hit second overhouse.
        Other flop straight completed on the turn but I am blocking the nut straight with two nums in my hand and
        a third is on the other turn, so there is only one more card that makes the nut straight out there.

        It is indeed betting :)

        Not so nice is it is getting it in?? Ahh because it is detecting that I have absolute nuts on the paired board.
        Need to address this.
        """
        my_position = 1
        num_list = [11, 9, 7, 7, 6, 2]
        suit_list = ['H', 'H', 'S', 'D', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[10, 'S'], [6, 'D'], [5, 'H'], [4, 'D']], [[11, 'D'], [7, 'H'], [4, 'C'], [4, 'H']]
        biggest_bet = 0
        pot_size = 4.8
        guy_to_right_bet_size = True
        has_it_been_three_bet = True
        no_players_to_act_ahead_of_me = 3
        no_players_in_pot = 4
        my_SPR = 60
        my_SPR_before_any_betting = 60
        SPR_of_table_not_including_me = {6: 40, 2: 0, 3: 0, 4: 30, 5:20}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': True,
                             'opp_bet_on_turn': False, 'checked_on_turn': False, 'pos_of_bettor_on_turn': None}
        bet_tracker = {6: False, 2: False, 4: False, 1: True, 3: False}
        AMHOF = FillHandOnFlop(num_list, suit_list, [[10, 'S'], [6, 'D'], [4, 'D']], [[11, 'D'], [4, 'C'], [4, 'H']], my_position, extra_information)


        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2, extra_information, AMHOF)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me,
                                                                       my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet,
                                                                       SPR_of_table_not_including_me,
                                                                       no_players_in_pot, am_i_in_position_to_bettor,
                                                                       AMHOF,
                                                                       SPR_of_table_not_including_me,
                                                                       extra_information.get('pos_of_bettor_on_flop'),
                                                                       bet_tracker=bet_tracker)
        breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition
