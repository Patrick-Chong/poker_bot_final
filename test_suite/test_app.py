import pytest
import mock
import unittest
from unittest.mock import Mock
from mock import patch

from poker_bot_final.app import (calculate_no_players_to_act, am_i_in_position_to_bettor_calculator, my_SPR_calculator,
<<<<<<< HEAD
                                 are_check_raise_conditions_met, go_to_the_right_street, run_this_on_pre_flop_app_dot_py,
                                 fill_my_hand_rating_on_flop_turn_river, run_new_hand)
||||||| 8606f78
                                 are_check_raise_conditions_met, go_to_the_right_street, run_this_on_pre_flop_app_dot_py)
=======
                                 are_check_raise_conditions_met, go_to_the_right_street, run_this_on_pre_flop_app_dot_py,
                                 fill_my_hand_rating_on_flop_turn_river)
>>>>>>> 209466468fbdfc25399b97cd6685178ff1a16e07

###############################
"""
Note when running unit test on app.py you need to comment out the while loop at 
the bottom of the page of it will free, because it's a "while True" statement. 
"""
###############################

# default values that don't matter but need to be passed to some functions as args
pot_size = 20
stack_tracker = {1: 80, 2: 80, 3: 80, 4: 80, 5: 80, 6: 80}
action = 'FOLD'
extra_information = {}
my_hand_rating_made_on_board1 = {}
my_hand_rating_made_on_board2 = {}
my_hand_rating_draw_on_board1 = {}
my_hand_rating_draw_on_board2 = {}
hand_ratings_board1_summary = {}
hand_ratings_board2_summary = {}
flop_turn_river_cards_board_1 = None
flop_turn_river_cards_board_2 = None
AMHOF = None
AMHOT = None
AMHOR = None
my_position = 6
streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}

@pytest.mark.parametrize('my_position,fold_tracker,expected', [
        # I am on the button, so no one ahead of me to act
        (6, {1: False, 2: True, 3: True, 4: True, 5: False, 6: True}, 0),
        # I am in fifth position, and person in 6th position has not folded, so one person to act ahead of me
        (5, {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}, 1),
        # I am in fourth position, and person in 5th and 6th position have not folded, so 2 players to act ahead of me
        (4, {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}, 2),
        # keep going round, same as above spot the pattern
        (3, {1: False, 2: True, 3: True, 4: False, 5: False, 6: False}, 3),
        (2, {1: False, 2: True, 3: False, 4: False, 5: False, 6: False}, 4),
        (1, {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5),
    ])
def test_calculate_no_players_to_act(my_position, fold_tracker, expected):
    actual = calculate_no_players_to_act(fold_tracker, my_position)
    assert actual == expected


@pytest.mark.parametrize('player_plaques,my_position,expected', [
        # I am on the button, so I am in position to bettor
        ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'green', 6: ''}, 6, True),
        # I am in 5th position and player on the button bet so I am NOT in position to bettor
        ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'green', 6: 'orange'}, 5, False),
        # I am in 4th position and player 5th position bet so I am NOT in position to bettor
        ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'orange', 6: 'green'}, 4, False),
        # I am in 4th position and player 3rd position bet so I am NOT in position to bettor
        ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'grey', 6: 'green'}, 4, True),
    ])
def test_am_i_in_position_to_bettor_calculator(player_plaques, my_position, expected):
    actual = am_i_in_position_to_bettor_calculator(player_plaques, my_position)
    assert actual == expected


@pytest.mark.parametrize('stack_tracker,has_it_been_three_bet,pot_size,expected', [
        # It has been 3-bet
        ({1: 80, 2: 80, 3: 80, 4: 80, 5: 80, 6: 80}, True, 10, (2, 8)),
        # It has not been 3-bet
        ({1: 80, 2: 80, 3: 80, 4: 80, 5: 80, 6: 80}, False, 10, (8, 8)),
    ])
def test_my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size, expected):
    actual = my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size, 1)
    assert actual == expected


@pytest.mark.parametrize('fold_tracker,no_players_to_act_ahead_of_me,'
                         'my_SPR,guy_to_right_bet_size,'
                         'street_we_are_on,check_raise_hand_condition,'
                         'my_position,expected', [
        # not check_raise_hand_condition
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
          100, 0, 'flop', False, 5, False),
        # no one is to act ahead of me
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 0,
          100, 0, 'flop', True, 5, False),
        # someone has bet
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
          100, 10, 'flop', True, 5, False),
        # I am in position 5 and guy in pos 6 has not folded
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
          100, 0, 'flop', True, 5, True),
        # I am in position 5 and guy in pos 6 has not folded,
        # we are on turn but my SPR is not in the check raising range
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
          1, 0, 'turn', True, 5, False),
        # Same as above but my SPR is in the check raising range
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
          2.7, 0, 'turn', True, 5, True),
        # same as above but we are on the river
        ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
          2.7, 0, 'river', True, 5, False),
    ])
def test_are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                        my_SPR, guy_to_right_bet_size,
                                        street_we_are_on, check_raise_hand_condition, my_position, expected):
    actual = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                           pot_size, my_SPR, stack_tracker, guy_to_right_bet_size,
                                           street_we_are_on, check_raise_hand_condition, my_position=my_position)
    assert actual == expected


def run_this_function_patch(something):
    return 'FOLD', {}

class GoToRightStreetTest(unittest.TestCase):

    def test_go_to_the_right_street_pre_flop(self):
        with patch('poker_bot_final.app.run_this_on_pre_flop_app_dot_py') as mocked_function:
            mocked_function.side_effect = [run_this_function_patch('something')]
            street_we_are_on = 'pre_flop_play'
            go_to_the_right_street(action, street_we_are_on, extra_information,
                                            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                            hand_ratings_board1_summary, hand_ratings_board2_summary,
                                            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                            AMHOF, AMHOT, AMHOR)
            mocked_function.assert_called_once()

    def test_go_to_the_right_street_flop(self):
        with patch('poker_bot_final.app.run_this_on_the_flop_app_dot_py') as mocked_function:
            mocked_function.side_effect = [run_this_function_patch('something')]
            street_we_are_on = 'on_flop'
            go_to_the_right_street(action, street_we_are_on, extra_information,
                                            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                            hand_ratings_board1_summary, hand_ratings_board2_summary,
                                            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                            AMHOF, AMHOT, AMHOR)
            mocked_function.assert_called_once()

    def test_go_to_the_right_street_turn(self):
        with patch('poker_bot_final.app.run_this_on_the_turn_app_dot_py') as mocked_function:
            mocked_function.side_effect = [run_this_function_patch('something')]
            street_we_are_on = 'on_turn'
            go_to_the_right_street(action, street_we_are_on, extra_information,
                                            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                            hand_ratings_board1_summary, hand_ratings_board2_summary,
                                            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                            AMHOF, AMHOT, AMHOR)
            mocked_function.assert_called_once()


<<<<<<< HEAD
# NOTE I have skipped out testing the functions:
# run_this_on_pre_flop_app_dot_py
# run_this_on_the_turn_app_dot_py
# run_this_on_the_flop_app_dot_py
# run_this_on_the_river_app_dot_py

# NO POINT IN TESTING THESE FUNCTIONS, LOOK AT THEM.


@pytest.mark.parametrize('street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR,expected', [
        # not check_raise_hand_condition
        ('pre_flop_play', {}, None, None, None, {}),
    ])
@mock.patch('poker_bot_final.app.ShouldWePlayThisPreFlopHand')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
def test_fill_my_hand_rating_on_flop_turn_river(mock_determine_on_what_street, mock_sth, street_we_are_on,
                                                extra_information, AMHOF, AMHOT, AMHOR,expected):
    with patch('poker_bot_final.app.ShouldWePlayThisPreFlopHand') as mock_SWPTPFH:
        mock_determine_on_what_street.return_value=street_we_are_on
        # instance = mock_SWPTPFH.return_value
        # mock_SWPTPFH.side_effect = [run_this_function_patch]
        # instance.does_my_hand_meet_5k_strat.return_value = False

        actual = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)

        assert actual == expected




@pytest.mark.parametrize('streets_we_are_on,streets_completed,pre_flop_edge_case,expected', [
        # First time to act and we are in pre_flop_play, and misdetected a board
        (['pre_flop_play', 'pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
         {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, False,
         'misdetected_hand_folding_and_moving_to_next_hand'),
    ])
@mock.patch('poker_bot_final.app.click_fold_call_bet')
@mock.patch('poker_bot_final.app.fill_my_hand_rating_on_flop_turn_river')
@mock.patch('poker_bot_final.app.analyse_current_street')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
def test_run_new_hand_first_time_on_pre_flop_misdetected_hand(mock_determine_on_what_street, mock_analyse_current_street, mock_fill_pre_flop, mock_click_fold_call_bet,
                                             streets_we_are_on, streets_completed, pre_flop_edge_case, expected):

    mock_determine_on_what_street.side_effect = streets_we_are_on
    mock_analyse_current_street.return_value = 'FOLD', {}
    mock_fill_pre_flop.return_value = {}, {}, {}, {}, {}, {},[], [], 'pre_flop_play', streets_completed, True, AMHOF, AMHOT, AMHOR
    actual = run_new_hand(streets_completed = streets_completed)

    # assert that click_fold_call_bet is called with 'FOLD', False
    mock_click_fold_call_bet.assert_called_once_with('FOLD', False)
    # assert we hit the end of the function call for run_new_hand
    assert actual == expected


@pytest.mark.parametrize('streets_we_are_on,streets_completed,pre_flop_edge_case,expected', [
        # Continuation from unit test above where we have filled in our pre_flop hand
        # So we jump into that second while loop -> while streets_completed[street_we_are_on]

        # testing we hit the pre_flop edge case, and end the current hand right there and then
        (['pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
         {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, True, 'end_of_current_hand_due_to_pre_flop_edge_case'),

        # testing no pre_flop edge case, and analyse_current_street is called and just set it to FOLD, since we are just testing the flow of code
        (['pre_flop_play', 'pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
         {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, False, 'end_of_current_hand_we_folded_after_analyse_current_street'),

    ])
@mock.patch('poker_bot_final.app.fill_my_hand_rating_on_flop_turn_river')
@mock.patch('poker_bot_final.app.analyse_current_street')
@mock.patch('poker_bot_final.app.check_pre_flop_edge_case')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act.IsItMyTurnToAct.is_it_my_turn_to_act')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
def test_run_new_hand_pre_flop_hands_filled(mock_determine_on_what_street, mock_is_it_my_turn_to_act, mock_check_pre_flop_edge_case, mock_analyse_current_street, mock_fill_my_hand_rating_on_flop_turn_river,
                      streets_we_are_on, streets_completed, pre_flop_edge_case, expected):
    mock_determine_on_what_street.side_effect = streets_we_are_on
    mock_analyse_current_street.return_value = 'FOLD', {}
    mock_is_it_my_turn_to_act.return_value = True
    mock_check_pre_flop_edge_case.return_value = pre_flop_edge_case

    actual = run_new_hand(streets_completed = streets_completed)

    assert actual == expected


@pytest.mark.parametrize('streets_we_are_on,streets_completed,pre_flop_edge_case,expected', [
        # test We are in a previous street than the latest one, so must be next hand -> FOLD
        # testing it when we are inside the second while loop
        (['on_flop', 'pre_flop_play'],
         {'pre_flop_play': True, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True}, True, 'end_of_current_hand_previous_street_detected_so_new_hand'),

        # Same as above but testing it when we are in the outer while loop
        (['on_flop', 'pre_flop_play'],
         {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, True,
         'end_of_current_hand_previous_street_detected_so_new_hand'),

])
@mock.patch('poker_bot_final.app.fill_my_hand_rating_on_flop_turn_river')
@mock.patch('poker_bot_final.app.analyse_current_street')
@mock.patch('poker_bot_final.app.check_pre_flop_edge_case')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act.IsItMyTurnToAct.is_it_my_turn_to_act')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
def test_run_new_hand_previous_street_detected(mock_determine_on_what_street, mock_is_it_my_turn_to_act, mock_check_pre_flop_edge_case, mock_analyse_current_street, mock_fill_my_hand_rating_on_flop_turn_river,
                      streets_we_are_on, streets_completed, pre_flop_edge_case, expected):
    mock_determine_on_what_street.side_effect = streets_we_are_on
    mock_analyse_current_street.return_value = 'FOLD', {}
    mock_is_it_my_turn_to_act.return_value = True
    mock_check_pre_flop_edge_case.return_value = pre_flop_edge_case

    actual = run_new_hand(streets_completed = streets_completed)

    assert actual == expected

||||||| 8606f78
=======

@pytest.mark.parametrize('street_we_are_on,expected', [
        # I am on the button, so I am in position to bettor
        ('pre_flop_play', [True, True, {}, {}, {}, {},
                           None, None, 'pre_flop_play',
                           {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True},
                           False, None, None, None]),
        # ('on_flop'),
        # ('on_turn'),
        # ('on_river')
])
@mock.patch('poker_bot_final.app.ShouldWePlayThisPreFlopHand')
@mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
def test_fill_my_hand_rating_on_flop_turn_river(mock_determine_on_what_street, mock_ShouldWePlayThisPreFlopHand,
                                                street_we_are_on, expected):
    mock_determine_on_what_street.return_value = street_we_are_on
    mock_ShouldWePlayThisPreFlopHand.does_my_hand_meet_5k_strat.return_value = True
    mock_ShouldWePlayThisPreFlopHand.does_my_hand_meet_5k_strat.return_value = True
    fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR,
                                           my_hand_rating_made_on_board1={}, my_hand_rating_made_on_board2={},
                                           my_hand_rating_draw_on_board1={}, my_hand_rating_draw_on_board2={},
                                           hand_ratings_board1_summary={}, hand_ratings_board2_summary={},
                                           response_to_three_bet=None, flop_turn_river_cards_board_1=None, flop_turn_river_cards_board_2=None,
                                           misdetected_board=False,
                                           my_position=None, num_list=[], suit_list=[])

>>>>>>> 209466468fbdfc25399b97cd6685178ff1a16e07
