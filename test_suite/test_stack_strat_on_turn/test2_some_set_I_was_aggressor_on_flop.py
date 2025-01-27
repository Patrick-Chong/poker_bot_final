import pytest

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
                                                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot,
                                                                                am_i_in_position_to_bettor, SPR_of_table)

        return action_on_turn, check_raise_hand_condition

class TestScenarios(TestTurnScenarios):
    """
    I removed this from stack strat on turn because I wouldn't get money in if SPR was deeper and
    faced lots of aggression because odds are I am dominated.
    Instead, just make sure I am playing this hand aggressively, and not checking it,
    and if 3-bet then I fold, unless it is 3-bet all in and stacks are shallow.
    ***********
    If there is a full 1 SPR to play for on the river after I call 3-bet, then I should fold to the
    3-bet.
    ***********
    """

    @pytest.mark.parametrize('turn2, extra_information, num_list, suit_list, guy_to_right_bet_size,'
                             'has_it_been_three_bet,no_players_to_act_ahead_of_me,'
                             'SPR_of_table,exp_action_on_turn,exp_check_raise', [
        # Static turn is [[12,'C'], [8,'C'], [3,'D'], [2, 'H']]

        #TODO: later for 3-bets, maybe only fold if SPR >=4 ? otherwise stack could be too shallow to fold.

        # NOT GETTING IT IN WITH THIS COMBI, there are better spots, but it is a strong hand and should play medium pots,
        # so let's test some combis of it!

        # middle or bottom set
        # ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [8, 8, 7, 7, 3, 3], ['C', 'H', 'D', 'C', 'H', 'H'],
        #  0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet - I should bet from any position
        # ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [8, 8, 7, 7, 3, 3], ['C', 'H', 'D', 'C', 'H', 'H'],
        # 4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet - I should call from any position
        # ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [8, 8, 7, 7, 3, 3], ['C', 'H', 'D', 'C', 'H', 'H'],
        #  20, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet - FOLDING, don't want to get stacks in, there are better situations
        # #                                                                        # (IDEA: check if there are draws? if not then fold, but if yes then continue)
        # ([[13,'S'], [7,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [8, 8, 7, 7, 3, 3], ['C', 'H', 'D', 'C', 'H', 'H'],
        #  20, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # someone 3-bet - but highest SPR < 2.5 get it in, since I was aggressor on flop too
                                                                             # Consider changing this to 1 SPR?

        # nut straight - this is the only combi here where money should go in.
        # ([[7,'C'], [6,'C'], [5,'D'], [2, 'H']], {'i_bet_on_flop':True}, [10, 10, 9, 8, 2, 2], ['C', 'H', 'D', 'C', 'H', 'H'],
        #  0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # not bet - I should bet and get it in
        # ([[7,'C'], [6,'C'], [5,'D'], [2, 'H']], {'i_bet_on_flop':True}, [10, 10, 9, 8, 2, 2], ['C', 'H', 'D', 'C', 'H', 'H'],
        # 4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone bet - I should BET and get it in
        # ([[7,'C'], [6,'C'], [5,'D'], [2, 'H']], {'i_bet_on_flop':True}, [10, 10, 9, 8, 2, 2], ['C', 'H', 'D', 'C', 'H', 'H'],
        #  20, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', True),  # someone 3-bet - I should BET and get it in
        # ([[7,'C'], [6,'C'], [5,'D'], [2, 'H']], {'i_bet_on_flop':True}, [10, 10, 9, 8, 2, 2], ['C', 'H', 'D', 'C', 'H', 'H'],
        #  20, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # someone 3-bet - but highest SPR < 2.5 get it in, since I was aggressor on flop too

        # some set nut flush on completed straight board
        # ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [14, 8, 8, 6, 6, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet - I am betting
        # ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [14, 8, 8, 6, 6, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet - I am calling
        # ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [14, 8, 8, 6, 6, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  12, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet  - I am folding
        # ([[13,'S'], [6,'C'], [5, 'D'], [2,'D']], {'i_bet_on_flop':True}, [14, 8, 8, 6, 6, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  12, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1},'BET',True),  # someone 3-bet  - but SPR is < 2.5, get it in

        # top set some flush on COMPLETED straight board
        # ([[9,'S'], [8,'C'], [7, 'D'], [5,'D']], {'i_bet_on_flop':True}, [12, 9, 9, 7, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  0, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet
        # ([[9,'S'], [8,'C'], [7, 'D'], [5,'D']], {'i_bet_on_flop':True}, [12, 9, 9, 7, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  5, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        # ([[9,'S'], [8,'C'], [7, 'D'], [5,'D']], {'i_bet_on_flop':True}, [12, 9, 9, 7, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  15, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # 3-bet
        # ([[9,'S'], [8,'C'], [7, 'D'], [5,'D']], {'i_bet_on_flop':True}, [12, 9, 9, 7, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  15, True, 3, {1:2, 2: 2, 3: 0, 4: 2, 5:1.5, 6: 1}, 'BET', True),  # 3-bet, but SPR < 2.5
        #
        # # straight + flush draw
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [12, 11, 9, 8, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # not bet, I should BET if <= 1 players ahead of me, as one hand is a big draw and other could be dominated.
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [12, 11, 9, 8, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  4, False, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [12, 11, 9, 8, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  4, True, 3, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet
        # (N.B. if my SPR < 2.5 I still wouldn't get this in)

        # # two pair w top pair + flush draw
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [13, 11, 11, 6, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # no one bet
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [13, 11, 11, 6, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #  4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [13, 11, 11, 6, 3, 3], ['D', 'H', 'D', 'C', 'H', 'H'],
        #   16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet

        # two pair w top pair + straight draw
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [13, 12, 9, 8, 3, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
        #  0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # no bet
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [13, 12, 9, 8, 3, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
        #  4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        # ([[13,'S'], [7,'C'], [6, 'D'], [2,'D']], {'i_bet_on_flop':True}, [13, 12, 9, 8, 3, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
        #  16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet

        # set on completed straight - ONLY REALLY want to continue if I have position, gotta think about the river too!
        # ([[13,'S'], [7,'C'], [6, 'D'], [5,'D']], {}, [13, 7, 7, 8, 3, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
        #  0, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'BET', False),  # no bet, semi-bluffing
        # ([[13,'S'], [7,'C'], [6, 'D'], [5,'D']], {}, [13, 7, 7, 8, 3, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
        #  4, False, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'CALL', False),  # someone bet
        # ([[13,'S'], [7,'C'], [6, 'D'], [5,'D']], {}, [13, 7, 7, 8, 3, 3], ['D', 'H', 'C', 'C', 'H', 'H'],
        #  16, True, 1, {1:7, 2: 12, 3: 14, 4: 2, 5:20, 6: 11}, 'FOLD', False),  # someone 3-bet

        # N.B. For a lot of the scenarios above I get it in with SPR <= 2.5, maybe should change to < 1?
        # 2.5 is a lot to get in if you think about it.

    ])
    def test_bot_run_scenario1(self, turn2, extra_information, num_list, suit_list, guy_to_right_bet_size,
                               has_it_been_three_bet, exp_action_on_turn, no_players_to_act_ahead_of_me,
                               SPR_of_table, exp_check_raise):
        """Middle or Bottom set one turn, it was checked on the flop or I was aggressor on flop"""
        guy_to_right_bet_size = guy_to_right_bet_size
        has_it_been_three_bet = has_it_been_three_bet
        pot_size = 3.5
        total_pot_including_bets = 3.5
        my_position = 5
        num_list = num_list
        suit_list = suit_list
        big_blind = 2

        turn1, turn2 = [[12,'C'], [8,'C'], [3,'D'], [2, 'H']], turn2
        extra_information = extra_information
        no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
        my_SPR = 10
        my_SPR_before_any_betting = 14
        player_plaques = {1:None, 2: None, 3: None, 4: None, 5:None, 6: None}
        SPR_of_table = SPR_of_table
        no_players_in_pot = 5
        am_i_in_position_to_bettor = True

        # Just filling the below with whatever to have access to AMHOF
        AMHOF = FillHandOnFlop(num_list, suit_list, [[6,'C'], [3,'C'], [2,'D']], [[12,'S'], [6,'C'], [3, 'D']], my_position, extra_information)

        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT = self.set_up_fill_turn_ratings(num_list, suit_list, turn1, turn2)

        action_on_turn, check_raise_hand_condition = self.analyse_turn(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT,
                                                                       extra_information, no_players_to_act_ahead_of_me, my_SPR,
                                                                       my_SPR_before_any_betting, has_it_been_three_bet, player_plaques,SPR_of_table,
                                                                       no_players_in_pot, total_pot_including_bets, am_i_in_position_to_bettor, AMHOF)
        # breakpoint()
        assert action_on_turn == exp_action_on_turn
        assert check_raise_hand_condition == exp_check_raise
