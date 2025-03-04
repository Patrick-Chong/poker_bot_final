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
                     no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                     SPR_of_table_not_including_me):

        ATD = AnalyseTurnDecision(guy_to_right_bet_size,pot_size, my_position, num_list, suit_list, big_blind)
        action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                SPR_of_table_not_including_me)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):

    # 00:00
    # bot_run25_scenario1 top set nothing complete one turn other turn straight completed
    def test_bot_run_scenario1(self):
        """
        I am not in the pot for this one, but watching.
        I am pretending to be guy on the button.

        A straight is completed on flop, someone OOP bet.
        Higher straight is possible on turn.
        Guy OOP bets again.
        And river flush gets there on the board and guy OOP checks.

        The guy in position had top set nothing compelte on OB, and nothing
        completed on flop (it was dry_board on flop), on turn nothing completed
        on river board paired.

        Guy in position scooped, guy OOP was bluffing-ish.
        Guy in position had tiny straight on straight completing board.

        On the turn the SPR is exactly 3, or at least for the smaller SPR player.
        I definitely want to be calling a bet in this position,
        especially if there is a change the board with straight could change nuts.

        Guy on the straight board had bottom set as well.
        This goes to show, just play high EQUITY hands, and you will print, simple as.
        """
        guy_to_right_bet_size = 12
        pot_size = 12
        total_pot_including_bets = 24
        my_position = 6
        num_list = [14, 14, 10, 7, 2, 2]
        suit_list = ['S', 'D', 'S', 'H', 'S', 'C']
        big_blind = 0.6

        turn1, turn2 = [[5,'D'], [4,'H'], [3,'S'], [2, 'H']], [[14,'H'], [9, 'D'], [7,'S'], [3,'C']]
        extra_information = {'opp_bet_on_flop':True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 9
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1:'blue', 2: 'grey', 3: 'orange', 4: 'grey', 5:'grey', 6: None}
        SPR_of_table = {1:4, 2: 0, 3: 4, 4: 0, 5:10, 6: 0}
        SPR_of_table_not_including_me = {opp:SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8,'D'], [5,'H'], [2, 'D']], [[7, 'C'], [5,'C'], [4,'D']], my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'CALL'
        assert not check_raise_hand_condition

    # 02:12
    # bot_run25_scenario2
    def test_bot_run_scenario2(self):
        """
        I folded on flop but should have called - it does with current bot run.

        Then I would want to get it in on turn, so checking that here.

        It does call on turn, but I would want to get it in.

        On one turn I have second highest set, but I also have the blocker to top set.
        **** TO DO: (this is what I want to change - I will act as though I have top set in thise case, if
        someone has top set when I block one of the cards then it is just a cooler).

        On other turn, I have top two pair above ten with a straight draw,and some flush draw.
        Massive draw and something decent made.
        """
        guy_to_right_bet_size = 10.8
        pot_size = 10.8
        total_pot_including_bets = 32.4
        my_position = 4
        num_list = [13, 12, 12, 11, 10, 7]
        suit_list = ['D', 'C', 'D', 'H', 'H', 'C']
        big_blind = 0.6

        turn1, turn2 = [[13, 'C'], [12, 'H'], [7, 'H'], [5, 'C']], [[11, 'S'], [10, 'S'], [5, 'H'], [3, 'H']]
        extra_information = {'opp_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.3
        my_SPR_before_any_betting = 9
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'grey', 6: None}
        SPR_of_table = {1: 4, 2: 0, 3: 4, 4: 0, 5: 10, 6: 0}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'C'], [7, 'H'], [5, 'C']],
                               [[11, 'S'], [10, 'S'], [5, 'H']],
                               my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # 04:02
    # bot_run25_scenario3
    def test_bot_run_scenario3(self):
        """
        This is one where I should fold on turn because I am likely getting rolled.
        Checking that I do in fact fold.

        YES! - IT DOES INDEED FOLD. without changing anything in the code.
        But it's because it doesn't detect that I have the shared nuts... so checking why that is.

        TODO: I recall that somewhere I wrote that if I have nut straight one turn and SPR <=2.5
        then just go with it, or something like that, but this situation demonstrates clearly
        that if o that nut straight turn there are lots of draws available, then I should fold
        if say MY SPR > 0.5 and I have nothing on the other board.
        """
        guy_to_right_bet_size = 12
        pot_size = 14.4
        total_pot_including_bets = 38.4
        my_position = 3
        num_list = [9, 8, 6, 6, 4, 3]
        suit_list = ['S', 'D', 'S', 'C', 'S', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'S'], [13, 'H'], [5, 'C'], [2, 'H']], [[14, 'H'], [12, 'D'], [4, 'C'], [3, 'H']]
        extra_information = {'opp_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.3
        my_SPR_before_any_betting = 3
        has_it_been_three_bet = False
        player_plaques = {1: 'grey', 2: 'green', 3: 'blue', 4: 'grey', 5: 'orange', 6: 'grey'}
        SPR_of_table = {1: 0, 2: 3, 3: 3, 4: 0, 5: 5, 6: 0}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [5, 'C'], [2, 'H']], [[12, 'D'], [4, 'C'], [3, 'H']],
                               my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition

    # 05:57
    # bot_run25_scenario4
    def test_bot_run_scenario4(self):
        """
        On the fence about this one, I was tempted to add a scenario where if I am last two act,
        two nutted wraps on any board (it happens to be bot flush draw in this case),
        then call if SPR of everyone is >= 4 before any betting.
        Because I'm quite sure that gives me odds.
        Being last to act is paramount, because if I hit a nut straight and other completes somehow,
        if checked to me and I bet odds are others will fold.

        Let's add it; last to act, two nut wraps, SPR before betting of me and at least one opp is >= 3.5.
        And IT HAS NOT BEEN 3-BET OF COURSE.
        """
        guy_to_right_bet_size = 10.8
        pot_size = 10.8
        total_pot_including_bets = 32.4
        my_position = 1
        num_list = [14, 11, 10, 9, 8, 7]
        suit_list = ['H', 'D', 'D', 'C', 'C', 'C']
        big_blind = 0.6

        turn1, turn2 = [[13, 'H'], [12, 'S'], [5, 'H'], [3, 'S']], [[14, 'C'], [13, 'S'], [6, 'D'], [5, 'S']]
        extra_information = {'opp_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 1.4
        my_SPR_before_any_betting = 5
        has_it_been_three_bet = False
        player_plaques = {1: 'blue', 2: 'orange', 3: 'grey', 4: 'green', 5: 'grey', 6: 'grey'}
        SPR_of_table = {1: 5, 2: 4, 3: 0, 4: 4.6, 5: 0, 6: 0}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 3
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'S'], [5, 'H'], [3, 'S']], [[14, 'C'], [6, 'D'], [5, 'S']],
                               my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        breakpoint()
        assert action_on_turn == 'BET'
        assert check_raise_hand_condition


    # 22:28
    # bot_run25_scenario5
    def test_bot_run_scenario5(self):
        """
        """
        guy_to_right_bet_size = 18
        pot_size = 18
        total_pot_including_bets = 108
        my_position = 5
        num_list = [14, 11, 8, 8, 6, 2]
        suit_list = ['H', 'H', 'S', 'D', 'H', 'D']
        big_blind = 0.6

        turn1, turn2 = [[14, 'D'], [14, 'C'], [13, 'D'], [3, 'S']], [[14, 'S'], [12, 'C'], [9, 'D'], [7, 'H']]
        extra_information = {'i_bet_on_flop': True}
        no_players_to_act_ahead_of_me = 0
        my_SPR = 0.3
        my_SPR_before_any_betting = 2.5
        has_it_been_three_bet = True
        player_plaques = {1: 'grey', 2: 'grey', 3: 'grey', 4: 'grey', 5: 'orange', 6: 'orange'}
        SPR_of_table = {1: 0, 2: 0, 3: 0, 4: 0, 5: 2.5, 6: 0.1}
        SPR_of_table_not_including_me = {opp: SPR_of_table[opp] for opp in SPR_of_table if opp != my_position}
        no_players_in_pot = 2
        am_i_in_position_to_bettor = False

        # AMHOF is added just as a filler so things don't break downstream
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'D'], [14, 'C'], [3, 'S']], [[12, 'C'], [9, 'D'], [7, 'H']],
                               my_position, extra_information)
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list,
                                                                                                        suit_list,
                                                                                                        turn1,
                                                                                                        turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position,
                                                                       num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary,
                                                                       hand_ratings_board2_summary, AMHOT,
                                                                       extra_information,
                                                                       no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting,
                                                                       has_it_been_three_bet, player_plaques,
                                                                       SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets,
                                                                       am_i_in_position_to_bettor, AMHOF,
                                                                       SPR_of_table_not_including_me)
        # breakpoint()
        assert action_on_turn == 'BET'
        assert not check_raise_hand_condition