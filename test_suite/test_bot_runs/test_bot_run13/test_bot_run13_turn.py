from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

class TestTurnScenarios:

    def set_up_fill_turn_ratings(self, num_list, suit_list, turn1, turn2):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
        hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT

    def analyse_turn(self, guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                     hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                     extra_information, no_players_to_act_ahead_of_me, my_SPR,
                     my_SPR_before_any_betting, has_it_been_three_bet, player_plaques, SPR_of_table,
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF):
        # I don't think any of the made or draw variables actually are used, so set them to empty dicts
        hand_rating_on_turn1_made, hand_rating_on_turn1_draw = {}, {}
        hand_rating_on_turn2_made, hand_rating_on_turn2_draw = {}, {}

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                                                                                hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # 12:09
    # bot_run13_scenario1 - top_set_two_toned_board_nothing_complete_ob_low_SPR
    def test_bot_run_scenario1(self):
        """
        I had top set nothing complete on flop, on turn nothing completed but it became
        a two-toned turn where I have the top set.
        Nothing completed on other turn, and nothing was completed on flop;
        on flop I had inside straight draw with overpair, and I still have the same on turn.

        Someone bet tiny as an all in, and I folded - this is corrected now so 'fake bet'
        is detected.
        But even if it was a real bet I would at the very least want to call it, if not
        get it in!

        ADDING condition about my_SPR <= 1.5 and top set nothing complete + nothing complete ob -> get it in.
        OR if max of opp SPR is <= 1.5 then same.

        BUT even if above condition is not met and we had decent SPR, I don't want to fold to a bet, so need
        to change something.

        ADDING: same as on flop, if overpair + inside straight draw -> rate it as WEAK DRAW
        (ACTUALLY, NOT ADDING THE ABOVE).

        ADDING: On second thought, if SPR >= 1.5 and I am facing a pot sized bet, not sure if I should continue.
        I think so actually, the top set is too strong.

        ***********
        LATER: worth considering if I am in position SPR is <= 3 and it was bet to me, I think call.
        But if OOP I think fold!!!
        ************
        """
        guy_to_right_bet_size = 2.63
        pot_size = 32.4
        total_pot_including_bets = 35.03
        my_position = 1
        num_list = [13, 13, 12, 9, 8, 7]
        suit_list = ['C', 'H', 'H', 'H', 'H', 'S']
        big_blind = 0.6

        turn1, turn2 = [[11,'S'], [8,'D'], [3,'H'], [2, 'D']], [[13,'D'], [12, 'D'], [5,'S'], [4,'H']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 1
        my_SPR = 1.3
        my_SPR_before_any_betting = 1.3
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'grey', 3: 'orange', 4: 'grey', 5:'grey', 6: 'grey'}
        SPR_of_table = {1:1.3, 2: 0, 3: 0.03, 4: 0, 5:0, 6: 0}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11,'S'], [8,'D'], [3,'H']], [[13,'D'], [5,'S'], [4,'H']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # 13:29
    # bot_run13_scenario2 - both_boards_paired_nut_house_with_overhouse_avail_and_noth_on_ob
    def test_bot_run_scenario2(self):
        """
        Not sure why it checked in game - should be betting.
        (yes it does bet - it didn't in the game, but I think my code changed since then)

        And should call a bet even. But fold to 3-bet.
        (yes it does call)
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 0
        num_list = [14, 12, 10, 9, 6, 3]
        suit_list = ['S', 'C', 'C', 'H', 'C', 'C']
        big_blind = 0.6

        turn1, turn2 = [[14,'D'], [7,'C'], [7,'D'], [4,'H']], [[12,'S'], [6,'H'], [6,'D'], [2,'D']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: 'blue', 4:'blue', 5:'blue', 6: 'blue'}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'D'], [7,'C'], [4,'H']], [[12,'S'], [6,'H'], [2,'D']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)

        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition

    # 13:29
    # bot_run13_scenario3 -
    def test_bot_run_scenario3(self):
        """
        I have nut flush on one turn and the other turn is paired.

        It does bet now, I noticed this issue before where board pair was being hit first.

        Not actually sure why it doesn't bet, even before, because I start the turn analysis function
        saying that if I have the absolute nuts on either boards, and nut flush is one of them, then
        just bet.
        Nothing misdetected in the logs.
        It says previous street detected on the turn, so that might be why.

        MONITOR
        """
        guy_to_right_bet_size = 0
        pot_size = 3.6
        total_pot_including_bets = 3.6
        my_position = 4
        num_list = [14, 13, 11, 8, 8, 2]
        suit_list = ['H', 'C', 'H', 'S', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[14,'C'], [13,'S'], [10,'C'], [8, 'C']], [[12,'C'], [12, 'D'], [11,'D'], [6,'C']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 2
        my_SPR = 17
        my_SPR_before_any_betting = 17
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2:'blue', 3: 'blue', 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 6.5, 3: 5, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 6
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'C'], [13,'S'], [10,'C']], [[12,'C'], [11,'D'], [6,'C']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)

        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition


    # 24:13
    # bot_run13_scenario3_turned_nut_house_overhouse_avail_checked_on_flop
    def test_bot_run_scenario4(self):
        """
        Initially thought extend to any house, but yes other houses like underhouse if I am more in position.
        But for nut house with overhouse avail, bet from any position.

        Reminder: the less nutted your hand and the more you're guessing the more you should be in position.
        """
        guy_to_right_bet_size = 0
        pot_size = 2.4
        total_pot_including_bets = 2.4
        my_position = 1
        num_list = [14, 12, 7, 5, 3, 2]
        suit_list = ['C', 'C', 'S', 'C', 'D', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14,'H'], [7,'D'], [7,'H'], [4, 'C']], [[10,'S'], [9, 'S'], [9,'H'], [4,'H']]
        extra_information = {'checked_on_flop':True}
        no_players_to_act_ahead_of_me = 3
        my_SPR = 21
        my_SPR_before_any_betting = 21
        has_it_been_three_bet = False
        player_plaques = {1:None, 2:None, 3: None, 4:None, 5:None, 6: None}
        SPR_of_table = {1:17, 2: 0, 3: 0, 4: 2, 5:20, 6: 7}
        no_players_in_pot = 4
        am_i_in_position_to_bettor = True

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14,'H'], [7,'D'], [4, 'C']], [[10,'S'], [9, 'S'], [4,'H']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition
