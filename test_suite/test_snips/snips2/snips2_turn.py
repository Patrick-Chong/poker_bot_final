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

    # scenario1 continuation flop scenario1
    def test_new_bot_run_scenario1(self):
        """
        Continuation from scenario1;
        I have trips which blocks 3 of the same nut straight closed on other flop.

        Checked to me in position heads up and I bet the flop.

        On the turn I hit second nut house bcp; and other board still same nut straight completed.
        But not I have a flush draw to go with it.

        Checked to me again -> CHECK THAT I AM BETTING.

        VERY NICE, it is betting

        Ahh it's running through some generic code heads up, which i don't hate, but let's see if it is betting if I removed that.
        Lots of generic code that is safe.

        I realised I turned lower straight on other straight completed board.

        TODO: want to add second nut house bcp? To be a bit more precise rather than weak house?
            it already exists: turned_second_nut_house_with_one_overhouse_avail_turn1

        ADDING, if it was full ring, and I was last to act, I would still like a BET; especially since I was aggressor on flop or checked on flop.
        And i Have 3 same straight blockers to nut straight closed and hit 'second nut house bcp' on turn.

        Let's remove the fact that I have a straight, because I would like to play like this without that straight.


        CODEWISE:
        - last to act, either checked on flop all round or I was aggressor;
        - SPR >= 3 for everyone? Or maybe not, any SPR BET if checked to me, and fold to a proper 3-bet.
        - have 3 of same straight blockers to nut straight closed on one turn, and other turn I hit second nut house bcp.

        Hmm after some thought, I don't really care about the three-straight blockers as much per-se.
        I am SEMI-bluffing more on the second nut house bcp. Given the weakness, so let's do that.
        And can do IP rather than last to act, it is a SEMI-bluff; can code if nothing completed or I am blocking 2-3 same nut straight blockers.
        """
        my_position = 6
        num_list = [3, 9, 6, 3, 12, 3]
        suit_list = ['H', 'S', 'S', 'D', 'D', 'S']
        big_blind = 2

        turn1, turn2 = [[13, 'H'], [12, 'H'], [12, 'S'], [6, 'D']], [[11, 'D'], [9, 'S'], [8, 'C'], [7, 'S']]
        pot_size = 32.66
        total_pot_incl_bets = 32.66
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 4
        my_SPR_before_any_betting = 6
        SPR_of_table_not_including_me = {5: 0, 2: 8, 1: 0, 4: 0, 3: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 14,
                             'total_pot_incl_bets_on_flop': 14, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[13, 'D'], [12, 'S'], [12, 'H']], [[11, 'S'], [9, 'D'], [8, 'C']], my_position, extra_information)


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



# scenario2 continuation flop scenario2
    def test_new_bot_run_scenario2(self):
        """
        Continuation from flop_scenario2.

        On the flop I have nut flush draw nut wrap one flop.
        Other top two pair above ten with nut straight draw.

        On the turn nothing completed on the board where I had top two pair above ten.

        And nothing completed on board where I have monster draw.

        On the turn if BET into me, I would call.
        If I am OOP I would BET out.

        It is check folding if SPR is 1.


        CODEWISE:
        - I would call ANY bet with this hand no matter how it was played on flop.

        - If I Have nut flush draw and nut wrap
        - and other board I have any straight + flush draw; or top two pair or two pair with top pair on non-complete baord
        CALL a BET.
        Or BET if checked to me; if I was aggressor on the flop or checked on the flop IP.

        TODO: add consideration for river? Where I bricked the big draw but my top two pair is still top two pair, but some straights got there!
        """
        my_position = 4
        num_list = [13, 12, 11, 10, 4, 3]
        suit_list = ['S', 'C', 'S', 'C', 'C', 'S']
        big_blind = 2

        turn1, turn2 = [[12, 'D'], [10, 'S'], [7, 'H'], [5, 'D']],  [[14, 'S'], [13, 'C'], [9, 'S'], [4, 'C']]
        pot_size = 126
        total_pot_incl_bets = 126
        biggest_bet = 0
        chips_detection = {1: True, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 1.5
        SPR_of_table_not_including_me = {6: 1, 2: 0, 1: 0, 4: 0, 3: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'BET', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 14,
                             'total_pot_incl_bets_on_flop': 14, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [10, 'S'], [5, 'D']],  [[14, 'S'], [13, 'C'], [9, 'S']], my_position, extra_information)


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


# scenario3 00:35
    def test_new_bot_run_scenario3(self):
        """
        Checked on flop, I am OOP heads up.

        I hit second nut straight on the turn, and open-ended straight on other turn; rainbow (but I don't think it matters rainbow or not SINCE IT IS HEADS UP!)
        SPR is >= 5.
        The straight is closed;

        It is checking as it stands.


        check what I am doing if say full ring and I am IP checked to me too.
        """
        my_position = 4
        num_list = [14, 11, 8, 7, 5, 4]
        suit_list = ['D', 'S', 'S', 'C', 'C', 'S']  # didn't change, doesn't matter I have no flush draw or flush
        big_blind = 2

        turn1, turn2 = [[12, 'D'], [10, 'D'], [9, 'H'], [5, 'C']],  [[14, 'H'], [10, 'S'], [6, 'C'], [5, 'D']]
        pot_size = 14
        total_pot_incl_bets = 14
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 12
        SPR_of_table_not_including_me = {6: 6, 2: 0, 1: 0, 4: 0, 3: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 14,
                             'total_pot_incl_bets_on_flop': 14, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'D'], [9, 'H'], [5, 'C']],  [[14, 'H'], [10, 'S'], [5, 'D']], my_position, extra_information)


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


# scenario4 00:53 continuation from turn scenario4
    def test_new_bot_run_scenario4(self):
        """

        CODEWISE:
        - short-handed last to act
        - I bet on flop; on turn A2345 straight completed but I have set,
        - Other board I have any straight with flush draw or any straight; checked to me -> BET

        TODO: not sure whether to add on turn2 non-obv straight c ompleted. Not adding for now.

        SPR if about 3 for opp and 6-7 for me.

        I would say if SPR <= 3 between opp and myself and it has been 3-bet and it is short-handed, GET IT IN.

        Nice it is betting, but check why. It is because it goes through some generic semi-bluff for HEADS UP only
        at the top of the function, when SPR of myself and opp >= 3 and I was aggressor on flop and checked to me on turn,
        I like this generalisation actually.

        But for the case of this, let's set SPR of opp to 2.9 so it doesn't go through that generic code.

        And it is indeed checking. So let's change that.
        """
        my_position = 6
        num_list = [14, 9, 6, 4, 3, 3]
        suit_list = ['D', 'S', 'D', 'S', 'S', 'H']
        big_blind = 2

        turn1, turn2 = [[14, 'S'], [9, 'H'], [4, 'D'], [3, 'C']],  [[11, 'S'], [7, 'S'], [6, 'H'], [5, 'H']]
        pot_size = 30
        total_pot_incl_bets = 30
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 2
        my_SPR_before_any_betting = 6.5
        SPR_of_table_not_including_me = {2: 2.9, 1: 0, 4: 0, 3: 0}  # if opp SPR <= 3 then it goes through generic
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': 6, 'pot_size_on_flop': 10,
                             'total_pot_incl_bets_on_flop': 10, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [9, 'H'], [3, 'C']],  [[11, 'S'], [6, 'H'], [5, 'H']], my_position, extra_information)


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


# scenario5 1:05
    def test_new_bot_run_scenario5(self):
        """
        SHORT-handed, I like this play;

        Checked round on the flop and checked to me on the turn, LAST TO ACT.
        I have top two pair on one-toned flush turn where (in this case I have second nut flush) but can code above 10 flush draw.
        Say top pair is A or K

        Other board was bcp paired on turn where non-paired card was J, and a higher A hit on the turn -> BET.

        TODO: add general where I have something strongish on one turn and other one got tighter on the turn, and it was checked on flop
            BET if I am IP full ring.
            If short-handed BET from any position as long as it has been checked to me.

        CODEWISE:
        - set or top two pair  nut second nut lfush draw
        """
        my_position = 4
        num_list = [13, 11, 10, 8, 6, 5]
        suit_list = ['D', 'D', 'S', 'S', 'H', 'S']
        big_blind = 2

        turn1, turn2 = [[13, "C"], [8, "D"], [4, "H"], [2, "D"]],  [[14, "S"], [11, "H"], [3, "S"], [3, "D"]]
        pot_size = 18
        total_pot_incl_bets = 18
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 20
        SPR_of_table_not_including_me = {2: 0, 1: 0, 4: 0, 6: 10}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 18,
                             'total_pot_incl_bets_on_flop': 18, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[8, "D"], [4, "H"], [2, "D"]],  [[11, "H"], [3, "S"], [3, "D"]], my_position, extra_information)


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


# scenario6 2:10
    def test_new_bot_run_scenario6(self):
        """
        Check that i am BETTING here. I love it. And calling any 3-bet.
        But if someone before me BET, and I am in position to bettor, then I like a CALL.

        CODEWISE:
        - checked on the flop full ring
        - checked to me on the turn
        - I have open-ended straight straight draw with nut flush draw
        - and top two pair on other flop that is rainbow (or I have flush draw), and top pair is A, and two pair is above 10, nothing completed.
        (Straight is completed in this case where I have open-ended higher straight draw)
        - check that straight completed is OPEN indeed.

        On second thought I don't love a raise, bet if checked to me, otherwise call a BET or even a 3-bet
        TODO: I would add considerations about how big the SPR is, when calling a 3-bet because I want to leave
            at least one SPR by the river, OR if it is multiway I don't mind either, because I am getting pot odds.
            WHy I like calling a 3-bet even if that someone likely has the nut straight on other board, which I am drawing heavily to
            and I am likely good on the other turn.


        TODO: add river scenario heads up, and make sure I am BETTING*** if SPR >= 1 for BOTH of us, I am IP and checked to me.
            Should add that nuts changed, two same nums blocked, and someone bet on the turn.
            NOTE that this is a VERY good semi-bluff, I should 100% it as long as SPR is >= 1.
            In the actual scenario SPR was 2.
        """
        my_position = 4
        num_list = [14, 11, 10, 5, 5, 2]
        suit_list = ['C', 'D', 'H', 'H', 'D', 'C']
        big_blind = 0.6

        turn1, turn2 = [[9, 'D'], [8, 'S'], [6, 'C'], [3, 'C']],  [[14, 'H'], [11, 'S'], [9, 'C'], [3, 'D']]
        pot_size = 16.2
        total_pot_incl_bets = 16.2
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 2
        no_players_in_pot = 6
        my_SPR_before_any_betting = 5.5
        SPR_of_table_not_including_me = {2: 10, 1: 5, 4: 10, 3: 0}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 16.2,
                             'total_pot_incl_bets_on_flop': 16.2, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'D'], [6, 'C'], [3, 'C']],  [[11, 'S'], [9, 'C'], [3, 'D']], my_position, extra_information)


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


# scenario7 1:35
    def test_new_bot_run_scenario7(self):
        """
        Continuation from flop scenario6

        It is betting, I love this play, exactly like I did in person :)

        TODO: NOTHING TO DO, MORE TO NOTE.
            IF ON THE FLOP FLUSH OR BOARD PAIRED ON OTHER FLOP, THEN I LIKE A BET.
            SEMI-BLUFFING THE EARLIER YOU DO IT THE BETTER, BUT NOT**** WHEN THERE ARE DRAWS AVAILABLE
            I THINK THIS IS A V IMPORTANTY DISTINCTION TO MAKE.
        """
        my_position = 6
        num_list = [14, 12, 12, 9, 4, 3]
        suit_list = ['D', 'H', 'S', 'C', 'H', 'H']
        big_blind = 2

        turn1, turn2 = [[9, 'S'], [7, 'C'], [6, 'S'], [7, 'S']],  [[12, 'C'], [11, 'S'], [4, 'C'], [2, 'D']]
        pot_size = 27
        total_pot_incl_bets = 27
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 17
        SPR_of_table_not_including_me = {2: 17, 1: 0, 5:0, 3: 8}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 27,
                             'total_pot_incl_bets_on_flop': 27, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[9, 'S'], [7, 'C'], [6, 'S']],  [[12, 'C'], [11, 'S'], [4, 'C']], my_position, extra_information)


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


# scenario8 01:49
    def test_new_bot_run_scenario8(self):
        """
        Continuation from flop scenario8

        It is indeed betting.
        It is running through generic heads up code right at the start of the analysis, which I don't hate.
        """
        my_position = 6
        num_list = [14, 12, 12, 10, 10, 2]
        suit_list = ['C', 'S', 'D', 'S', 'D', 'D']
        big_blind = 1

        turn1, turn2 = [[12, 'C'], [11, 'C'], [3, 'D'], [2, 'S']],  [[13, 'D'], [13, 'H'], [9, 'H'], [5, 'C']]
        pot_size = 13.5
        total_pot_incl_bets = 13.5
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 17
        SPR_of_table_not_including_me = {2: 17, 1: 0, 5:0, 3: 8}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 27,
                             'total_pot_incl_bets_on_flop': 27, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[12, 'C'], [11, 'C'], [3, 'D']],  [[13, 'D'], [9, 'H'], [5, 'C']], my_position, extra_information)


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


# scenario9 01:56
    def test_new_bot_run_scenario9(self):
        """
        TODO: add turn made up below, in the event that I missed my draws on turn but still have strong draws, I want to continue
            in a lot of cases.
        Continuation from flop scenario9

        In the actual scenario I hit straight flush which is nice.

        But say I missed and someone bet or no one bet, how do I proceed?
        """
        my_position = 6
        num_list = [14, 14, 5, 5, 3, 2]
        suit_list = ['D', 'H', 'D', 'S', 'S', 'H']
        big_blind = 0.6

        turn1, turn2 = [[11, 'S'], [4, 'D'], [3, 'D']],  [[11, 'H'], [9, 'S'], [5, 'H']]
        pot_size = 13.5
        total_pot_incl_bets = 13.5
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 0
        no_players_in_pot = 3
        my_SPR_before_any_betting = 17
        SPR_of_table_not_including_me = {2: 17, 1: 0, 5:0, 3: 8}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': False, 'opp_bet_on_flop': False,
                             'checked_on_flop': True, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 27,
                             'total_pot_incl_bets_on_flop': 27, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[11, 'S'], [4, 'D'], [3, 'D']],  [[11, 'H'], [9, 'S'], [5, 'H']], my_position, extra_information)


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


# scenario10 02:21
    def test_new_bot_run_scenario10(self):
        """
        Continuation from flop scenario10

        Add the turn, where flush completed one board, I am OOP and SPR >= 2.5, and it is HEADS UP (or short-handed?) tbd
        I was aggressor on flop.

        I have nut flush blocker where nut flush came in on the turn.

        Other turn straight completed on turn, it is OPEN straight with flush draw*
        OR
        code non-obv straight completed with flush draw on board.

        """
        my_position = 1
        num_list = [14, 14, 11, 8, 4, 3]
        suit_list = ['C', 'H', 'D', 'D', 'D', 'D']
        big_blind = 1

        turn1, turn2 = [[14, 'S'], [9, 'C'], [6, 'C'], [2, 'C']],  [[11, 'C'], [10, 'H'], [8, 'S'], [3, 'H']]
        pot_size = 46.66
        total_pot_incl_bets = 46.66
        biggest_bet = 0
        chips_detection = {1: False, 2:False , 3: False, 4: False, 5: False, 6: False}
        guy_to_right_bet_size = False
        has_it_been_three_bet = False
        no_players_to_act_ahead_of_me = 1
        no_players_in_pot = 2
        my_SPR_before_any_betting = 3.6
        SPR_of_table_not_including_me = {2: 0, 1: 0, 5:0, 3: 5.3}
        am_i_in_position_to_bettor = False
        short_stack_all_in_bet = False
        extra_information = {'my_on_flop_action': 'CALL', 'i_bet_on_flop': True, 'opp_bet_on_flop': False,
                             'checked_on_flop': False, 'pos_of_bettor_on_flop': None, 'pot_size_on_flop': 13,
                             'total_pot_incl_bets_on_flop': 13, }
        # action_on_turn = BET
        AMHOF = FillHandOnFlop(num_list, suit_list, [[14, 'S'], [6, 'C'], [2, 'C']],  [[11, 'C'], [10, 'H'], [3, 'H']], my_position, extra_information)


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
