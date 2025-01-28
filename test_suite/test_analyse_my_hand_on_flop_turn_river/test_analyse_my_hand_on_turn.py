import pytest
import mock
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision

# DEFAULT values when their values doesn't matter in the function but need to be passed as an argument
stack_tracker = {1:500, 2:600, 3:100, 4:100, 5:300, 6:200}
SPR_tracker = {1:5, 2:6, 3:1, 4:1, 5:3, 6:2}
guy_to_right_bet_size = 100
has_it_been_three_bet = False
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4
turn1 = [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']]
turn2 = [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']]
AMHOF = mock.Mock()
my_SPR = 3
my_SPR_before_any_betting = 10
no_players_to_act_ahead_of_me = 3
AMHOT = mock.Mock()
no_players_in_pot = 5
hit_anything_hand_ratings_turn1 = False
hit_anything_hand_ratings_turn2 = False
am_i_in_position_to_bettor = False

class TestAnalyseTurnDecision:

    @pytest.mark.parametrize('turned_top_set_nothing_completed_turn1,'
                             'turned_top_set_nothing_completed_turn2,'
                             'turned_nut_house_turn1,turned_nut_house_turn2,'
                             'did_board_pair_on_turn1,did_board_pair_on_turn2,'
                             'did_flush_completed_on_turn1,did_flush_completed_on_turn2,', [
        # I have top set nothing complete on flop1 and flop2
        (True, False, False, False, False, False, False, False),])
    def test_analyse_action_on_turn(self, turned_top_set_nothing_completed_turn1, turned_top_set_nothing_completed_turn2,
                                    turned_nut_house_turn1,turned_nut_house_turn2, did_board_pair_on_turn1,
                                    did_board_pair_on_turn2, did_flush_completed_on_turn1,did_flush_completed_on_turn2):
        """Test that
        - turned_top_set_nothing_completed_on_a_turn,
        - turned_nut_house_on_a_turn
        - board_paired_on_turn
        - flush_completed_on_turn_play
        are called in the analyse_action_on_turn function."""
        atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                  my_position, num_list, suit_list, big_blind)
        AMHOT.turned_top_set_nothing_completed_turn1 = turned_top_set_nothing_completed_turn1
        AMHOT.turned_top_set_nothing_completed_turn2 = turned_top_set_nothing_completed_turn2
        AMHOT.turned_nut_house_turn1 = turned_nut_house_turn1
        AMHOT.turned_nut_house_turn2 = turned_nut_house_turn2
        AMHOT.did_board_pair_on_turn1 = did_board_pair_on_turn1
        AMHOT.did_board_pair_on_turn2 = did_board_pair_on_turn2
        AMHOT.did_flush_completed_on_turn1 = did_flush_completed_on_turn1
        AMHOT.did_flush_completed_on_turn2 = did_flush_completed_on_turn2

        # TO DO: this was added later, add unit testing for cases with am_i_in_position_to_bettor
        am_i_in_position_to_bettor = False

        actual = atd.analyse_action_on_turn({}, {},
                                            {}, {},
                                            {},{},
                                            {},
                                            AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                            guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot,am_i_in_position_to_bettor)
        # NOT SURE HOW TO DO IT, come back; it's to do with mock
        # if I figure this out do it for the flop as well because I skipped it.

    @pytest.mark.parametrize('turned_top_set_nothing_completed_turn1,'
                             'turned_top_set_nothing_completed_turn2,'
                             'hit_anything_hand_ratings_turn1,hit_anything_hand_ratings_turn2,'
                             'did_flush_completed_on_turn1,did_flush_completed_on_turn2,'
                             'did_board_pair_on_turn1,did_board_pair_on_turn2,'
                             'nothing_completed_turn1,nothing_completed_turn2,'
                             'did_straight_complete_on_turn1,did_straight_complete_on_turn2,'
                             'no_players_to_act_ahead_of_me,guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,no_players_in_pot,'
                             'extra_information,expected', [
        # I have top set nothing complete on flop1 and something rated on flop2
        (True, False, False, True, False, False, False,False, False, False, False, False,
         0, 4, 4, 10, 3, {}, ('BET', True)),
        # I have top set nothing complete on flop2 and something rated on flop1
        (False, True, True, False, False, False, False,False, False, False, False, False,
         0, 4, 4, 10, 3, {}, ('BET', True)),

        # SEMI- BLUFFING; top set turn1, turn2 flush or board pair
        # I am last to act, no one bet, SPR > 10
        (True, False, False, False, False, True, False,False, False, False, False, False,
         0, 0, 4, 10, 3, {}, ('BET', False)),
        # less than 3 players in pot, was checked on flop, no one before me bet, I am last or second last to act, SPR > 4
        (True, False, False, False, False, True, False,False, False, False, False, False,
         1, 0, 4, 10, 3, {'checked_on_flop': True}, ('BET', False)),
        # For the above I didn't flip the flops and test other way, but no need I think in this case

        # top set turn1 and nothing completed on turn2
        # I am last to act and no one bet before me
        (True, False, False, False, False, False, False,False, False, True, False, False,
         0, 0, 4, 10, 3, {}, ('BET', False)),
        # less than 3 players in pot, was checked on flop, no one before me bet, I am last or second last to act, SPR > 4
        (True, False, False, False, False, False, False,False, False, True, False, False,
         1, 0, 4, 10, 3, {'checked_on_flop': True}, ('BET', False)),

        # top set one turn, straight completed on other
        # I am last to act and no one bet
        (True, False, False, False, False, False, False,False, False, False, False, True,
         0, 0, 4, 10, 3, {}, ('BET', False)),
        # less than 3 players in pot, was checked on flop, no one before me bet, I am last or second last to act, SPR > 4
        (True, False, False, False, False, False, False,False, False, False, False, True,
         1, 0, 4, 10, 3, {'checked_on_flop': True}, ('BET', False)),
    ])
    def test_turned_top_set_nothing_completed_on_a_turn(self, turned_top_set_nothing_completed_turn1, turned_top_set_nothing_completed_turn2,
                                                        hit_anything_hand_ratings_turn1,hit_anything_hand_ratings_turn2,
                                                        did_flush_completed_on_turn1,did_flush_completed_on_turn2,
                                                        did_board_pair_on_turn1,did_board_pair_on_turn2,
                                                        nothing_completed_turn1,nothing_completed_turn2,
                                                        did_straight_complete_on_turn1,did_straight_complete_on_turn2,
                                                        no_players_to_act_ahead_of_me,guy_to_right_bet_size,
                                                        my_SPR,my_SPR_before_any_betting,no_players_in_pot, extra_information,
                                                        expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)
            AMHOT.turned_top_set_nothing_completed_turn1 = turned_top_set_nothing_completed_turn1
            AMHOT.turned_top_set_nothing_completed_turn2 = turned_top_set_nothing_completed_turn2
            AMHOT.did_flush_completed_on_turn1 = did_flush_completed_on_turn1
            AMHOT.did_flush_completed_on_turn2 = did_flush_completed_on_turn2
            AMHOT.did_board_pair_on_turn1 = did_board_pair_on_turn1
            AMHOT.did_board_pair_on_turn2 = did_board_pair_on_turn2
            AMHOT.nothing_completed_turn1 = nothing_completed_turn1
            AMHOT.nothing_completed_turn2 = nothing_completed_turn2
            AMHOT.did_straight_complete_on_turn1 = did_straight_complete_on_turn1
            AMHOT.did_straight_complete_on_turn2 = did_straight_complete_on_turn2
            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot
            actual = atd.turned_top_set_nothing_completed_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                                                    {}, {}, hit_anything_hand_ratings_turn1,hit_anything_hand_ratings_turn2,
                                                                    AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot, SPR_of_table)
            assert actual == expected

    @pytest.mark.parametrize('turned_nut_house_turn1,turned_nut_house_turn2,'
                             'hand_ratings_board1_summary,hand_ratings_board2_summary,'
                             'did_flush_completed_on_turn1,did_flush_completed_on_turn2,'
                             'did_board_pair_on_turn1,did_board_pair_on_turn2,'
                             'did_straight_complete_on_turn1,did_straight_complete_on_turn2,'
                             'nothing_completed_turn1,nothing_completed_turn2,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
        # top set turn1 and something strong rated turn2
        (True, False, {}, {'strong_backup_hand':True}, False, False, False, False, False, False, False, False,
         0, 4, 4, 10, 3, {}, False, ('BET', True)),
        # top set turn1 and weak draw turn2, no one bet
        (True, False, {}, {'weaker_draw':True}, False, False, False, False, False, False, False, False,
         0, 0, 4, 10, 3, {}, False, ('BET', False)),
        # top set turn1 and weak draw turn2, someone bet
        (True, False, {}, {'weaker_draw':True}, False, False, False, False, False, False, False, False,
         0, 4, 4, 10, 3, {}, False, ('CALL', False)),

         # I have nut house turn1 and turn2 is completed (but I don't have anything, or would be rated above)
         # no one bet before me
        (True, False, {}, {}, False, False, False, False, False, False, False, True,
         0, 0, 4, 10, 3, {}, False, ('BET', False)),
        # Same as above, but has been bet
        (True, False, {}, {}, False, False, False, False, False, False, False, True,
         0, 3, 4, 10, 3, {}, False, ('CALL', False)),
        # Same as above, but has been 3-bet
        (True, False, {}, {}, False, False, False, False, False, False, False, True,
         0, 0, 11, 10, 3, {}, True, ('FOLD', False)),

        # I have nut house turn1 and turn2 board is paired or flush completed or straight completed
        # I'm last to act, no one bet,
        (True, False, {}, {}, True, False, False, False, False, False, False, True,
         0, 0, 4, 10, 3, {}, False, ('BET', False)),
        # Same as above, but someone bet
        (True, False, {}, {}, True, False, False, False, False, False, False, True,
         0, 4, 4, 10, 3, {}, False, ('CALL', False)),
        # Same as above, was checked on flop
        (True, False, {}, {}, True, False, False, False, False, False, False, True,
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same as above, was I bet on flop
        (True, False, {}, {}, True, False, False, False, False, False, False, True,
         0, 0, 4, 10, 3, {'i_bet_on_flop':True}, False, ('BET', False)),
        # Same as above, but it was 3-bet
        (True, False, {}, {}, True, False, False, False, False, False, False, True,
         0, 11, 4, 10, 3, {'i_bet_on_flop':True}, True, ('FOLD', False)),
    ])
    def test_turned_nut_house_on_a_turn(self, turned_nut_house_turn1, turned_nut_house_turn2,
                                        hand_ratings_board1_summary,hand_ratings_board2_summary, did_flush_completed_on_turn1,did_flush_completed_on_turn2,
                                        did_board_pair_on_turn1,did_board_pair_on_turn2, did_straight_complete_on_turn1,
                                        did_straight_complete_on_turn2, nothing_completed_turn1, nothing_completed_turn2,
                                        no_players_to_act_ahead_of_me, guy_to_right_bet_size, my_SPR, my_SPR_before_any_betting,
                                        no_players_in_pot, extra_information, has_it_been_three_bet, expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOT.turned_nut_house_turn1 = turned_nut_house_turn1
            AMHOT.turned_nut_house_turn2 = turned_nut_house_turn2
            AMHOT.did_flush_completed_on_turn1 = did_flush_completed_on_turn1
            AMHOT.did_flush_completed_on_turn2 = did_flush_completed_on_turn2
            AMHOT.did_board_pair_on_turn1 = did_board_pair_on_turn1
            AMHOT.did_board_pair_on_turn2 = did_board_pair_on_turn2
            AMHOT.nothing_completed_turn1 = nothing_completed_turn1
            AMHOT.nothing_completed_turn2 = nothing_completed_turn2
            AMHOT.did_straight_complete_on_turn1 = did_straight_complete_on_turn1
            AMHOT.did_straight_complete_on_turn2 = did_straight_complete_on_turn2
            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot
            actual = atd.turned_nut_house_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, {}, {},
                                                    {}, {}, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                    False,False, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot,
                                                    has_it_been_three_bet)
            assert actual == expected

    @pytest.mark.parametrize('turned_trips_turn1,turned_trips_turn2,'
                             'turned_underhouse_turn1,turned_underhouse_turn2,'
                             'turned_weak_house_turn1,turned_weak_house_turn2,'
                             'hit_anything_hand_ratings_turn1,hit_anything_hand_ratings_turn2,'
                             'nothing_completed_turn1,nothing_completed_turn2,'
                             'hand_ratings_board1_summary,hand_ratings_board2_summary,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
        # I am last to act

        # Was checked on flop or I bet on flop and others called, no one bet ahead of me on turn
        # I turned trips turn1 and nothing completed turn2
        (True, False, False, False, False, False, False, False, False, True, {}, {},
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Exact same as above but different combi
        (False, False, False, False, False, True, False, False, True, False, {}, {},
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same as above but someone bet - note my BIG comment in the code, this is weakest spot I can be in
        # in paired baords, I either want to be the aggressor or I want to actually have the nuts/dominating hand
        # which is NOT what I have in this function.
        # my_SPR_before_any_betting <= 1
        (True, False, False, False, False, False, False, False, False, True, {}, {'strong_backup_hand': True},
         0, 3, 4, 0.5, 3, {'checked_on_flop':True}, False, ('CALL', False)),
        # Same as above, has_it_been_three_bet = True
        (True, False, False, False, False, False, False, False, False, True, {}, {'strong_backup_hand': True},
         0, 3, 4, 2, 3, {'checked_on_flop':True}, True, ('FOLD', False)),
        # Same as above, but it has just been bet
        (True, False, False, False, False, False, False, False, False, True, {}, {'strong_backup_hand': True},
         0, 3, 4, 2, 3, {'checked_on_flop':True}, False, ('CALL', False)),

        # I am not last to act

        # One of the houses + something storng and made
        # checked on the flop, and no one bet before me on turn
        (True, False, False, False, False, False, False, False, False, True, {}, {'strong_backup_hand': True},
         3, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same as above but different combi
        (False, True, False, False, False, False, False, False, False, True, {'strong_backup_hand': True}, {},
         3, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same as above but it has been three bet
        (False, True, False, False, False, False, False, False, False, True, {'strong_backup_hand': True}, {},
         3, 12, 4, 10, 3, {'checked_on_flop':True}, True, ('FOLD', False)),
        # Same as above but my_SPR_before_any_betting SPR is lower than 1.5
        (False, True, False, False, False, False, False, False, False, True, {'strong_backup_hand': True}, {},
         3, 5, 4, 0.5, 3, {'checked_on_flop':True}, False, ('CALL', False)),
        # Same as above but it has just been bet
        (False, True, False, False, False, False, False, False, False, True, {'strong_backup_hand': True}, {},
         3, 5, 4, 10, 3, {'checked_on_flop':True}, False, ('CALL', False)),

        # mini exploit - I don't have anything on paired board but something on other board
        # checked on flop or I bet on flop, I'm last to act and checked to me, my_SPR > 4
        (False, False, False, False, False, False, False, False, False, True, {}, {'strong_backup_hand': True},
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same exploit as above but <= 3 players in pot, and checked to me if I am not first to act
        (False, False, False, False, False, False, False, False, False, True, {}, {'strong_backup_hand': True},
         0, 0, 4, 10, 2, {'checked_on_flop':True}, False, ('BET', False)),
    ])
    def test_board_paired_on_turn(self, turned_trips_turn1,turned_trips_turn2,
                             turned_underhouse_turn1,turned_underhouse_turn2,
                             turned_weak_house_turn1,turned_weak_house_turn2,
                             hit_anything_hand_ratings_turn1,hit_anything_hand_ratings_turn2,
                             nothing_completed_turn1,nothing_completed_turn2,
                             no_players_to_act_ahead_of_me,
                             guy_to_right_bet_size,
                             my_SPR,my_SPR_before_any_betting,
                             hand_ratings_board1_summary,hand_ratings_board2_summary,
                             no_players_in_pot,
                             extra_information,has_it_been_three_bet,
                             expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOT.turned_trips_turn1 = turned_trips_turn1
            AMHOT.turned_trips_turn2 = turned_trips_turn2
            AMHOT.turned_underhouse_turn1 = turned_underhouse_turn1
            AMHOT.turned_underhouse_turn2 = turned_underhouse_turn2
            AMHOT.turned_weak_house_turn1 = turned_weak_house_turn1
            AMHOT.turned_weak_house_turn2 = turned_weak_house_turn2
            AMHOT.hit_anything_hand_ratings_turn1 = hit_anything_hand_ratings_turn1
            AMHOT.hit_anything_hand_ratings_turn2 = hit_anything_hand_ratings_turn2
            AMHOT.nothing_completed_turn1 = nothing_completed_turn1
            AMHOT.nothing_completed_turn2 = nothing_completed_turn2
            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot
            actual = atd.board_paired_on_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                              {}, {}, {}, {}, hand_ratings_board1_summary,hand_ratings_board2_summary,
                                              hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                              my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet)
            assert actual == expected


    @pytest.mark.parametrize('did_flush_completed_on_turn1,did_flush_completed_on_turn2,'
                             'turned_some_flush_turn1,turned_some_flush_turn2,'
                             'hand_ratings_board1_summary,hand_ratings_board2_summary,'
                             'turned_second_nut_flush_turn1, turned_second_nut_flush_turn2,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
        # exploit
        # <= 3 players in pot, no one bet on flop or I bet, and no one bet on turn
        # flush made on turn1, and I have something decent on turn2 (doesn't matter if I have flush or not)
        (True, False, False, False, {}, {'strong_backup_hand':True}, False, False,
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same as above but my SPR is < 4
        (True, False, False, False, {}, {'strong_backup_hand':True}, False, False,
         0, 0, 2, 10, 3, {'checked_on_flop':True}, False, ('CALL', False)),
        # Same as above but flip the turns
        (False, True, False, False, {'strong_backup_hand':True}, {}, False, False,
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),

        # I have second nut flush and something decent on other board
        # I am last to act, checked on flop, no one bet, my_SPR > 4
        (False, False, False, False, {}, {'made_hand_but_pot_dominated':True}, True, False,
         0, 0, 4, 10, 3, {'checked_on_flop':True}, False, ('BET', False)),
        # Same as above but someone bet (not 3-bet)
        (False, False, False, False, {}, {'made_hand_but_pot_dominated':True}, True, False,
         0, 5, 4, 10, 3, {'checked_on_flop':True}, False, ('CALL', False)),
        # Same as above but someone 3-bet
        (False, False, False, False, {}, {'made_hand_but_pot_dominated':True}, True, False,
         0, 12, 4, 10, 3, {'checked_on_flop':True}, True, ('FOLD', False)),
    ])
    def test_flush_completed_on_turn_play(self, did_flush_completed_on_turn1,did_flush_completed_on_turn2,
                                          turned_some_flush_turn1,turned_some_flush_turn2,
                                          hand_ratings_board1_summary,hand_ratings_board2_summary,
                                          turned_second_nut_flush_turn1, turned_second_nut_flush_turn2,
                                          no_players_to_act_ahead_of_me,
                                          guy_to_right_bet_size,
                                          my_SPR,my_SPR_before_any_betting,
                                          no_players_in_pot,
                                          extra_information,has_it_been_three_bet,
                                          expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOT.did_flush_completed_on_turn1 = did_flush_completed_on_turn1
            AMHOT.did_flush_completed_on_turn2 = did_flush_completed_on_turn2
            AMHOT.turned_some_flush_turn1 = turned_some_flush_turn1
            AMHOT.turned_some_flush_turn2 = turned_some_flush_turn2
            AMHOT.turned_second_nut_flush_turn1 = turned_second_nut_flush_turn1
            AMHOT.turned_second_nut_flush_turn2 = turned_second_nut_flush_turn2
            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot
            actual = atd.flush_completed_on_turn_play(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                                      hand_ratings_board1_summary,hand_ratings_board2_summary,
                                                      hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                                      my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet)
            assert actual == expected


    @pytest.mark.parametrize('is_straight_completed_on_flop1,is_straight_completed_on_flop2,'
                             'did_flush_completed_on_turn1,did_flush_completed_on_turn2,'
                             'hand_ratings_turn1_summary,hand_ratings_turn2_summary,'
                             'AKQJ10_nut_straight_in_my_hand_turn1,AKQJ10_nut_straight_in_my_hand_turn2,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,am_i_in_position_to_bettor,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
        # I have absolute nuts on turn1
        (False, False, False, False, {}, {'absolute_nuts':True}, False, False,
         0, 0, 4, 10, 3, False, {}, False, ('BET', True)),
        # # I have shared nuts on both turns
        (False, False, False, False, {'shared_nuts': True}, {'shared_nuts': True}, False, False,
         0, 0, 4, 10, 3, False, {}, False, ('BET', True)),

        # OPPONENT WAS AGGRESSOR ON FLOP, i.e. extra_information.get('opp_bet_on_flop')
        # shared nuts (nut straight) COMPLETED ON TURN with something strong to go with it
        # <= 3 players in pot, I am in position to bettor, no one bet
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 0, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('BET', True)),
        # Same as above but someone bet
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),

        # kind of same as above, but I am not in position to bettor, someone bet
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('BET', True)),
        # Same as above but no one bet
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 0, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('BET', True)),

        # full ring play
        # I am in position to the person who bet on flop,
        # Was checked to me on turn and I have nut straight(shared_nuts) with something decent
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 0, 4, 2, 6, True, {'opp_bet_on_flop': True}, False, ('BET', False)),
        # Exact same as above but someone bet, could be guy who bet on the flop or someone else
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 6, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Exact same as above but I am not in position to player who bet on flop
        # opponent bet, raising as my hand is too strong to do anything else
        (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 6, False, {'opp_bet_on_flop': True}, False, ('BET', False)),

        # shared nuts (nut straight) MADE ON TURN + weak draw
        # I am in position to bettor, no one bet, <=3 players in pot
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 0, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('BET', False)),
        # same as above but full ring, and I am last to act
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 0, 4, 2, 6, True, {'opp_bet_on_flop': True}, False, ('BET', False)),
        # Exact same as above but I am not last to act
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         2, 0, 4, 2, 6, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but someone bet, but not 3-bet, <=3 players in pot
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 3, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but full ring
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 3, 4, 2, 5, True, {'opp_bet_on_flop': True}, False, ('FOLD', False)),
        # Same as above but it was 3-bet
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 3, 4, 2, 3, True, {'opp_bet_on_flop': True}, True, ('FOLD', False)),

        # Same as above but I am NOT in position to bettor, no one bet, <=3 players in pot
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 0, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but someone bet
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 3, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but full-ring, I am last to act and checked to me
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 0, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but I am not last to act
        (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         3, 0, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
    ])
    def test_analyse_action_on_turn_nut_straight_made_on_turn(self, is_straight_completed_on_flop1,is_straight_completed_on_flop2,
                                                           did_flush_completed_on_turn1,did_flush_completed_on_turn2,
                                                           hand_ratings_turn1_summary,hand_ratings_turn2_summary,
                                                           AKQJ10_nut_straight_in_my_hand_turn1,AKQJ10_nut_straight_in_my_hand_turn2,
                                                           no_players_to_act_ahead_of_me,
                                                           guy_to_right_bet_size,
                                                           my_SPR,my_SPR_before_any_betting,
                                                           no_players_in_pot, am_i_in_position_to_bettor,
                                                           extra_information,has_it_been_three_bet,
                                                           expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOT.turned_top_set_nothing_completed_turn1 = False
            AMHOT.turned_top_set_nothing_completed_turn2 = False
            AMHOT.turned_nut_house_turn1 = False
            AMHOT.turned_nut_house_turn2 = False
            AMHOT.did_board_pair_on_turn1 = False
            AMHOT.did_board_pair_on_turn2 = False
            AMHOT.did_flush_completed_on_turn1 = False
            AMHOT.did_flush_completed_on_turn2 = False
            AMHOF.is_straight_completed_on_flop1 = is_straight_completed_on_flop1
            AMHOF.is_straight_completed_on_flop2 = is_straight_completed_on_flop2

            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot

            actual = atd.analyse_action_on_turn({},{}, {},
                                                {}, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor)
            assert actual == expected

    @pytest.mark.parametrize('is_straight_completed_on_flop1,is_straight_completed_on_flop2,'
                             'did_flush_completed_on_turn1,did_flush_completed_on_turn2,'
                             'hand_ratings_turn1_summary,hand_ratings_turn2_summary,'
                             'AKQJ10_nut_straight_in_my_hand_turn1,AKQJ10_nut_straight_in_my_hand_turn2,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,am_i_in_position_to_bettor,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
        # shared nuts (nut straight) MADE ON FLOP, and still have nut straight on the turn
        # I have nut straight with something strong made and <= 3 players in pot
        # I am in position to bettor, and no one bet
        (True, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 0, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('BET', True)),
        # Same as above but someone bet, but not 3-bet
        (True, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('BET', True)),
        # Same as above but someone 3-bet
        (True, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 3, True, {'opp_bet_on_flop': True}, True, ('BET', True)),
        # Same as above but I am not in position to bettor
        (True, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False, False,
         0, 4, 4, 2, 3, False, {'opp_bet_on_flop': True}, True, ('BET', True)),

        # Same as above but I have stronger draw on other turn
        # I am last to act and checked to me
        (True, False, False, False, {'shared_nuts': True}, {'stronger_draw': True}, False, False,
         0, 0, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('BET', False)),
        # I am last to act and 3-bet before me
        (True, False, False, False, {'shared_nuts': True}, {'stronger_draw': True}, False, False,
         0, 4, 4, 2, 3, True, {'opp_bet_on_flop': True}, True, ('CALL', False)),
        # Same as above but I am not last to act
        # no one bet, I am in position of bettor
        (True, False, False, False, {'shared_nuts': True}, {'stronger_draw': True}, False, False,
         3, 0, 4, 2, 3, True, {'opp_bet_on_flop': True}, False, ('BET', False)),
        # same as above but I am not in position to bettor
        (True, False, False, False, {'shared_nuts': True}, {'stronger_draw': True}, False, False,
         3, 0, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # same as above but someone bet
        (True, False, False, False, {'shared_nuts': True}, {'stronger_draw': True}, False, False,
         3, 6, 4, 2, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),

        # Same as above but I have weaker draw on other turn
        # it has been 3-bet, and my_SPR_before_any_betting > 1.5
        (True, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 11, 4, 10, 3, True, {'opp_bet_on_flop': True}, True, ('FOLD', False)),
        # Same as above but my_SPR_before_any_betting < 1.5
        (True, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 11, 4, 1, 3, True, {'opp_bet_on_flop': True}, True, ('CALL', False)),
        # Same as above but it was bet rather than 3-bet
        (True, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 3, 4, 1, 3, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but no one bet and I am last to act
        (True, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False, False,
         0, 0, 4, 1, 3, True, {'opp_bet_on_flop': True}, False, ('BET', False)),

        # strong but not nutted made hand + strong draw
        # <= 3 players in pot, someone 3-bet
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 12, 4, 1, 3, True, {'opp_bet_on_flop': True}, True, ('FOLD', False)),
        # <= 3 players in pot, someone just bet and not 3-bet, and my_SPR_before_any_betting >= 4
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 4, 4, 10, 3, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but no one bet
        # I am in position to bettor
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 0, 4, 10, 3, True, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but I am NOT in position to bettor
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 0, 4, 10, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),

        # Same as above but full-ring play
        # it has been 3-bet
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 12, 4, 10, 6, False, {'opp_bet_on_flop': True}, True, ('FOLD', False)),
        # someone bet but not 3-bet and my_SPR_before_any_betting >= 3
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 4, 4, 10, 6, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but no one bet
        (True, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False, False,
         0, 4, 4, 10, 6, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),

        # SEMI-bluff where I have nut straight on one board that was made on the turn, but nothing on the other turn;
        # <= 3 players in pot, at most one guy ahead of me to act, no one bet
        (False, False, False, False, {'shared_nuts': True}, {}, False, False,
         1, 0, 4, 10, 3, False, {'opp_bet_on_flop': True}, False, ('BET', False)),
        # Same as above but someone bet, but not 3-bet
        (False, False, False, False, {'shared_nuts': True}, {}, False, False,
         1, 4, 4, 10, 3, False, {'opp_bet_on_flop': True}, False, ('CALL', False)),
        # Same as above but full ring play, I am last to act and it is checked to me
        (False, False, False, False, {'shared_nuts': True}, {}, False, False,
         0, 0, 4, 10, 3, False, {'opp_bet_on_flop': True}, False, ('BET', False)),
    ])
    def test_analyse_action_on_turn_nut_straight_made_on_flop(self, is_straight_completed_on_flop1,is_straight_completed_on_flop2,
                                                           did_flush_completed_on_turn1,did_flush_completed_on_turn2,
                                                           hand_ratings_turn1_summary,hand_ratings_turn2_summary,
                                                           AKQJ10_nut_straight_in_my_hand_turn1,AKQJ10_nut_straight_in_my_hand_turn2,
                                                           no_players_to_act_ahead_of_me,
                                                           guy_to_right_bet_size,
                                                           my_SPR,my_SPR_before_any_betting,
                                                           no_players_in_pot, am_i_in_position_to_bettor,
                                                           extra_information,has_it_been_three_bet,
                                                           expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOT.turned_top_set_nothing_completed_turn1 = False
            AMHOT.turned_top_set_nothing_completed_turn2 = False
            AMHOT.turned_nut_house_turn1 = False
            AMHOT.turned_nut_house_turn2 = False
            AMHOT.did_board_pair_on_turn1 = False
            AMHOT.did_board_pair_on_turn2 = False
            AMHOT.did_flush_completed_on_turn1 = False
            AMHOT.did_flush_completed_on_turn2 = False
            AMHOF.is_straight_completed_on_flop1 = is_straight_completed_on_flop1
            AMHOF.is_straight_completed_on_flop2 = is_straight_completed_on_flop2

            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot
            actual = atd.analyse_action_on_turn({},{}, {},
                                                {}, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor)
            assert actual == expected

    @pytest.mark.parametrize('is_straight_completed_on_flop1,is_straight_completed_on_flop2,'
                             'did_flush_completed_on_turn1,did_flush_completed_on_turn2,'
                             'hand_ratings_turn1_summary,hand_ratings_turn2_summary,'
                             'AKQJ10_nut_straight_in_my_hand_turn1,AKQJ10_nut_straight_in_my_hand_turn2,'
                             'no_players_to_act_ahead_of_me,'
                             'guy_to_right_bet_size,'
                             'my_SPR,my_SPR_before_any_betting,'
                             'no_players_in_pot,am_i_in_position_to_bettor,'
                             'extra_information,has_it_been_three_bet,'
                             'expected', [
             # I WAS AGGRESSOR ON FLOP OR NO AGGRESSOR, i.e. extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop')
             # shared nuts with strong made hand or stronger draw
             # <= 3 players in pot
             (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False,
              False, 0, 0, 4, 2, 3, True, {'i_bet_on_flop': True}, False, ('BET', True)),
            # it has been 3-bet
            (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False,
             False, 0, 0, 4, 2, 3, True, {'i_bet_on_flop': True}, True, ('CALL', False)),
             # same as above but full-ring play
             # no one ahead of me and no one bet
            (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False,
             False, 0, 0, 4, 2, 6, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # Same as above but someone bet
            (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False,
             False, 0, 3, 4, 2, 6, True, {'i_bet_on_flop': True}, False, ('CALL', False)),
            # Same as above but I am not last to act, and no one bet
            (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False,
             False, 2, 0, 4, 2, 6, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # Same as above but someone bet
            (False, False, False, False, {'shared_nuts': True}, {'strong_backup_hand': True}, False,
             False, 2, 3, 4, 2, 6, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # Nut striaght with weaker draw
            # <= 3 players in pot, no more than 1 person to act ahead of me, no one bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 0, 0, 4, 2, 3, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # Same as above, but someone bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 0, 3, 4, 2, 3, True, {'i_bet_on_flop': True}, False, ('CALL', False)),
            # Same as above, but three ways and I am first to act
            # it has been three-bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 2, 3, 4, 2, 3, True, {'i_bet_on_flop': True}, True, ('FOLD', False)),
            # Same as above but it was only bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 2, 3, 4, 2, 3, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # Same as above but full-ring play
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 0, 0, 4, 2, 5, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # Same as above but it has been 3-bet, my_SPR_before_any_betting < 1
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 0, 12, 0.5, 0.5, 5, True, {'i_bet_on_flop': True}, True, ('CALL', False)),
            # Same as above it has been 3-bet, but my_SPR_before_any_betting > 1
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 0, 12, 2, 2, 5, True, {'i_bet_on_flop': True}, True, ('FOLD', False)),
            # Same as above but it has just been bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 0, 3, 2, 2, 5, True, {'i_bet_on_flop': True}, False, ('CALL', False)),
            # Same as above but I am not last to act, and no one bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 2, 0, 4, 2, 5, True, {'i_bet_on_flop': True}, False, ('CALL', False)),
            # Same as above I am not last to act, but someone bet
            (False, False, False, False, {'shared_nuts': True}, {'weaker_draw': True}, False,
             False, 2, 3, 4, 2, 5, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # strong but not nutted made hand + strong draw
            # <= 3 players in pot, no one bet
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 0, 0, 4, 2, 3, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # Same as above but someone 3-bet, and my_SPR_before_any_betting <= 1
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 0, 12, 1, 1, 3, True, {'i_bet_on_flop': True}, True, ('CALL', False)),
            # Same as above someone 3-bet, but my_SPR_before_any_betting > 1
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 0, 12, 2, 2, 3, True, {'i_bet_on_flop': True}, True, ('FOLD', False)),
            # Same as above but someone just bet
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 0, 3, 2, 2, 3, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # Same as above but full-ring play
            # I am last to act and no one bet
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 0, 0, 2, 2, 6, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # I am last to act and no one bet
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 0, 0, 2, 2, 6, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # Same as above but there are players to act ahead of me
            # someone bet but not 3-bet
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 2, 3, 2, 2, 6, True, {'i_bet_on_flop': True}, False, ('CALL', False)),
            # someone 3-bet and my_SPR_before_any_betting <= 1
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 2, 3, 1, 1, 6, True, {'i_bet_on_flop': True}, True, ('CALL', False)),
            # someone 3-bet and my_SPR_before_any_betting > 1
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 2, 3, 2, 2, 6, True, {'i_bet_on_flop': True}, True, ('FOLD', False)),
            # no one bet
            (False, False, False, False, {'strong_backup_hand': True}, {'stronger_draw': True}, False,
             False, 2, 0, 2, 2, 6, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # stronger draw both hands
            # someone 3-bet and my_SPR_before_any_betting <= 1
            (False, False, False, False, {'stronger_draw': True}, {'stronger_draw': True}, False,
             False, 0, 12, 1, 1, 6, True, {'i_bet_on_flop': True}, True, ('CALL', False)),
            # someone 3-bet and my_SPR_before_any_betting > 1
            (False, False, False, False, {'stronger_draw': True}, {'stronger_draw': True}, False,
             False, 0, 12, 2, 2, 6, True, {'i_bet_on_flop': True}, True, ('FOLD', False)),
            # someone bet but not 3-bet, and my_SPR_before_any_betting < 2
            (False, False, False, False, {'stronger_draw': True}, {'stronger_draw': True}, False,
             False, 0, 4, 1, 1, 6, True, {'i_bet_on_flop': True}, False, ('FOLD', False)),
            # someone bet but not 3-bet, and my_SPR_before_any_betting >= 2
            (False, False, False, False, {'stronger_draw': True}, {'stronger_draw': True}, False,
             False, 0, 4, 2, 2, 6, True, {'i_bet_on_flop': True}, False, ('CALL', False)),
            # no one bet
            (False, False, False, False, {'stronger_draw': True}, {'stronger_draw': True}, False,
             False, 0, 0, 2, 2, 6, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # SEMI-bluff where I have nut straight on one board that was made on the turn, but nothing on other;
            # <= 3 players in pot, I am last or second last to act, and no one bet
            (False, False, False, False, {'shared_nuts': True}, {}, False,
             False, 0, 0, 1, 1, 3, True, {'i_bet_on_flop': True}, True, ('BET', False)),
            # Same as above but its been 3-bet and my_SPR_before_any_betting <= 1
            (False, False, False, False, {'shared_nuts': True}, {}, False,
             False, 0, 12, 1, 1, 3, True, {'i_bet_on_flop': True}, True, ('CALL', False)),
            # Same as above but its been 3-bet and my_SPR_before_any_betting > 1
            (False, False, False, False, {'shared_nuts': True}, {}, False,
             False, 0, 12, 3, 3, 3, True, {'i_bet_on_flop': True}, True, ('FOLD', False)),
            # Same as above but it's just been bet - bluff catcher
            (False, False, False, False, {'shared_nuts': True}, {}, False,
             False, 0, 3, 3, 3, 3, True, {'i_bet_on_flop': True}, False, ('CALL', False)),

            # Same as above but full-ring play and I am last to act and no one bet
            (False, False, False, False, {'shared_nuts': True}, {}, False,
             False, 0, 0, 3, 3, 3, True, {'i_bet_on_flop': True}, False, ('BET', False)),

            # From both_hands_turn...
            # I have AKQJ10_nut_straight_in_my_hand_turn1 or AKQJ10_nut_straight_in_my_hand_turn2 on one hand
            # and nothing rated on the other
            # if not one bet and I am last to act
            (False, False, False, False, {}, {}, True,
             False, 0, 0, 3, 3, 6, True, {'i_bet_on_flop': True}, False, ('BET', False)),
            # if not one bet and it is 3-handed (regardless if there are others to act ahead of me)
            (False, False, False, False, {}, {}, True,
             False, 1, 0, 3, 3, 3, True, {'i_bet_on_flop': True}, False, ('BET', False)),
    ])
    def test_analyse_action_on_turn_I_was_aggressor_or_no_aggreor_on_flop(self, is_straight_completed_on_flop1,is_straight_completed_on_flop2,
                                                                           did_flush_completed_on_turn1,did_flush_completed_on_turn2,
                                                                           hand_ratings_turn1_summary,hand_ratings_turn2_summary,
                                                                           AKQJ10_nut_straight_in_my_hand_turn1,AKQJ10_nut_straight_in_my_hand_turn2,
                                                                           no_players_to_act_ahead_of_me,
                                                                           guy_to_right_bet_size,
                                                                           my_SPR,my_SPR_before_any_betting,
                                                                           no_players_in_pot, am_i_in_position_to_bettor,
                                                                           extra_information,has_it_been_three_bet,
                                                                           expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            atd = AnalyseTurnDecision(guy_to_right_bet_size,pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOT.turned_top_set_nothing_completed_turn1 = False
            AMHOT.turned_top_set_nothing_completed_turn2 = False
            AMHOT.turned_nut_house_turn1 = False
            AMHOT.turned_nut_house_turn2 = False
            AMHOT.did_board_pair_on_turn1 = False
            AMHOT.did_board_pair_on_turn2 = False
            AMHOT.did_flush_completed_on_turn1 = False
            AMHOT.did_flush_completed_on_turn2 = False
            AMHOF.is_straight_completed_on_flop1 = is_straight_completed_on_flop1
            AMHOF.is_straight_completed_on_flop2 = is_straight_completed_on_flop2

            AMHOT.no_players_to_act_ahead_of_me = no_players_to_act_ahead_of_me
            AMHOT.guy_to_right_bet_size = guy_to_right_bet_size
            AMHOT.my_SPR = my_SPR
            AMHOT.my_SPR_before_any_betting = my_SPR_before_any_betting
            AMHOT.no_players_in_pot = no_players_in_pot

            # TO DO: this was added later, add unit testing for cases with am_i_in_position_to_bettor
            am_i_in_position_to_bettor = False

            actual = atd.analyse_action_on_turn({},{}, {},
                                                {}, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                                                AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                                guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor)
            assert actual == expected
