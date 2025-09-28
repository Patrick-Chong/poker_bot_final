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

    # scenario1 19:43
    def test_new_bot_run_scenario1(self):
        """
        I folded on the flop in this case, but it was because of pot_size detection error
        which has now been fixed; someone on flop fake-bet and I would have called leading me
        to this turn.

        On the flop I have top pair (there is this top pair on both flops).
        it is checked around full ring and I am OOP.

        On the turn I hit nut straight closed; and other board some weird straight completed
        I have two pair on that board on the turn.

        SPR is 3 for me.

        Someone ahead of me BET (should I be betting out?) and his SPR is 2.

        It folds round to me, I should 100% just get it in given SPRs.

        It is getting it in!
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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


# scenario1 12:20
    def test_new_bot_run_scenario2(self):
        """
        TODO: add below it has not been added
        One turn top card paired and I hit nut house, and the unpaired card is
        also on the other turn.

        Other board also top card paired.

        Both flops were not paired;
        Someone behind me bets 2.4 into 3.6;

        TODO: the important thing is that our SPR is so high that I WANT TO RAISE.
            especially if I am IP to bettor.
        Raising would leave 1.3ish SPR on the turn.
        my_SPR_before_any_betting is 12; so codewise raise it if pot is >= 10.
        IMPORTANTLY that it has NOT been three-bet already of course.

        I think since we are not super super deep, just get it in, especially
        given it was checked on the flop.
        The thing holding me back a bit is that I have nothing on the other turn,
        I do have an overpair to it.

        But without being too results orientated, I would have won the pot for the
        turn where I have nut house.


        It is calling at the moment, which I don't hate.

        ULTIMATELY WHAT MAKES ME WANT TO RAISE IS THAT THE FULL POT SIZE WASN'T BET.

        CODEWISE:
        - Right code the above that I hit nut house on turn neither boards was paired on the flop.
        - And on other board I have overpair / straight draw / flush draw on board paired turn.
        - And that the non-paired card is on the other turn.
        THEN GET IT IN!
        TODO: should add a ceiling; if SPR is >= some large amount, then not sure if you should raise,
            because someone with house on both boards or trips on other board has me in bad shape
            if they also have house on my board.
        """
        my_position = 4
        num_list = [13, 12, 10, 10, 6, 5]
        suit_list = ['C', 'H', 'H', 'D', 'S', 'H']
        big_blind = 0.2

        turn1, turn2 = [[12, 'S'], [12, 'C'], [5, 'S'], [2, 'D']], [[9, 'S'], [9, 'D'], [5, 'C'], [3, 'C']]

        pot_size = 3.6
        chips_detection = {4: False, 5: False, 6: False, 1: False, 2: False, 3: True}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 4
        no_players_in_pot = 6
        my_SPR_before_any_betting = 12.06
        SPR_of_table_not_including_me = {5: 31.72, 6: 24.19, 1: 14.5, 2: 22.74, 3: 13.41}
        am_i_in_position_to_bettor = True
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'i_bet_on_turn': False,
                             'opp_bet_on_turn': True, 'checked_on_turn': False, 'pos_of_bettor_on_turn': 3}
        # action_on_turn = CALL
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [5, 'S'], [2, 'D']], [[9, 'S'], [5, 'C'], [3, 'C']], my_position, extra_information)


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


# scenario3 27:15
    def test_new_bot_run_scenario3(self):
        """
        Checked on the flop, I have top set, then I have ten or above flush hit on turn,
        other turn nut straight closed completed, but I have two of the blockers in my hand and
        the other one is on the other turn.

        Our SPR is 6ish, I should 100% BET.

        Ahh we are hu and I am OOP; opp actually min bet on flop.
        """
        my_position = 2
        num_list = [14, 12, 9, 7, 5, 2]
        suit_list = ['C', 'S', 'H', 'D', 'S', 'H']
        big_blind = 0.4

        turn1, turn2 = [[12, 'C'], [10, 'C'], [7, 'S'], [6, 'D']], [[12, 'D'], [6, 'H'], [4, 'S'], [3, 'D']]
        pot_size = 21.6
        chips_detection = {6: False, 1: False, 3: True, 4: False, 5: False}
        guy_to_right_bet_size = True
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 0, 5:0, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [10, 'C'], [6, 'D']], [[12, 'D'], [4, 'S'], [3, 'D']], my_position, extra_information)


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


# scenario4 28:29
    def test_new_bot_run_scenario4(self):
        """
        Continuation from flop scenario10

        Short-handed three ways, I am last to act.
        (I would do this if I was in position OR if I was aggressor on flop; in this case it is both)

        On the turn I have nut straight draw on open straight completed board (had this on the flop).
        Now there is a flush draw on this turn too.

        On other turn I have second set, had this from the flop, and now I have nut flush draw too,
        nothing completed.
        Add scenarios where rainbow or I have second nut flush draw.

        SPR is <= 2 for everyone. BET and get it in. (it is actually 1.75 for me)
        The way it is played above, I would bet no matter what SPR is.

        N.B. I think it's important that I was aggressor on the flop;
        if I am going to follow on. I think it's better if

        Especially if the SPR is higher on the turn, should think about other
        things; if it is <= 2 then it's easier.

        ALSO, BIG CONSIDERATION ON THE TURN IS THAT ANOTHER ACE HIT ON OTHER TURN,
        SO SOMEONE HAVING ACES IS MUCH LESS, PLUS FACT THAT I WAS AGGRESSOR ON FLOP,
        CAN 99% BE SURE THAT MY MIDDLE SET IS GOOD!

        If you look at the hand in the end, you are crushing opp; well free rolling*** like quite a lot.
        """
        my_position = 6
        num_list = [13, 13, 13, 10, 8, 7]
        suit_list = ['S', 'C', 'D', 'H', 'D', 'C']
        big_blind = 0.4

        turn1, turn2 = [[14, 'S'], [6, 'H'], [5, 'C'], [2, 'S']], [[14, 'D'], [13, 'H'], [7, 'D'], [4, 'C']]
        pot_size = 39.8
        chips_detection = {6: False, 1: False, 3: False, 4: False, 5: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 1.75
        SPR_of_table_not_including_me = {1: 0, 3: 2, 4: 1.75, 5:0.8, 6:0}
        am_i_in_position_to_bettor = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None}

        AMHOF = FillHandOnFlop(num_list, suit_list, [[6, 'S'], [5, 'C'], [2, 'S']], [[14, 'D'], [13, 'H'], [4, 'C']], my_position, extra_information)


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