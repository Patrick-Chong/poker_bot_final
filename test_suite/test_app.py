# import pytest, unittest, mock
# from mock import patch
#
# from app_old import (are_check_raise_conditions_met, go_to_the_right_street,
#                      fill_my_hand_rating_on_flop_turn_river, run_new_hand, analyse_current_street,
#                      calculate_no_players_to_act, am_i_in_position_to_bettor_calculator, my_SPR_calculator,
#                      check_real_bet, run_this_on_the_flop_app_dot_py, validate_stack_trackers)
#
# from app_new import (are_check_raise_conditions_met, go_to_the_right_street,
#                      fill_my_hand_rating_on_flop_turn_river, run_new_hand, analyse_current_street,
#                      calculate_no_players_to_act, am_i_in_position_to_bettor_calculator, my_SPR_calculator,
#                      check_real_bet, run_this_on_the_flop_app_dot_py, validate_stack_trackers)
#
#
# ############################### (R)!!!!!!!!!!!
# """
# <<<<<<< HEAD
# Note when running unit test on app_old.py you need to comment out the while loop at
# ||||||| e8ffbae
# Note when running unit test on app.py you need to comment out the while loop at
# =======
# Note when running unit test on app_new.py you need to comment out the while loop at
# >>>>>>> 263bd42b1f11efc33f0a503ac82d15ac77356462
# the bottom of the page of it will free, because it's a "while True" statement.
# """
# ###############################
#
#
#
# def test_validate_stack_trackers_valid():
#     stack_start = {1: 100, 2: 200, 3: 150, 4: 120, 5: 80, 6: 90}
#     stack_turn = {1: 90, 2: 180, 3: 140, 4: 110, 5: 70, 6: 80}
#     my_position = 1
#     fold_tracker = {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
#     result_start, result_turn = validate_stack_trackers(stack_start, stack_turn, my_position, fold_tracker)
#     assert result_start == stack_start
#     assert result_turn == stack_turn
#
# def test_validate_stack_trackers_invalid_length():
#     stack_start = {1: 100, 2: 200}
#     stack_turn = {1: 90, 2: 180}
#     my_position = 1
#     fold_tracker = {1: False, 2: False}
#     with pytest.raises(Exception):
#         validate_stack_trackers(stack_start, stack_turn, my_position, fold_tracker)
#
#
#
#
#
#
#
#
#
#
#
#
# # default values that don't matter but need to be passed to some functions as args
# pot_size = 20
# stack_tracker = {1: 80, 2: 80, 3: 80, 4: 80, 5: 80, 6: 80}
# action = 'FOLD'
# extra_information = {}
# my_hand_rating_made_on_board1 = {}
# my_hand_rating_made_on_board2 = {}
# my_hand_rating_draw_on_board1 = {}
# my_hand_rating_draw_on_board2 = {}
# hand_ratings_board1_summary = {}
# hand_ratings_board2_summary = {}
# flop_turn_river_cards_board_1 = None
# flop_turn_river_cards_board_2 = None
# AMHOF = None
# AMHOT = None
# AMHOR = None
# my_position = 6
# streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}
# street_to_num_mapper = {'first_run': -1, 'pre_flop_play': 0, 'on_flop': 1, 'on_turn': 2, 'on_river': 3}
#
# @pytest.mark.parametrize('my_position,fold_tracker,expected', [
#         # I am on the button, so no one ahead of me to act
#         (6, {1: False, 2: True, 3: True, 4: True, 5: False, 6: True}, 0),
#         # I am in fifth position, and person in 6th position has not folded, so one person to act ahead of me
#         (5, {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}, 1),
#         # I am in fourth position, and person in 5th and 6th position have not folded, so 2 players to act ahead of me
#         (4, {1: False, 2: True, 3: True, 4: True, 5: False, 6: False}, 2),
#         # keep going round, same as above spot the pattern
#         (3, {1: False, 2: True, 3: True, 4: False, 5: False, 6: False}, 3),
#         (2, {1: False, 2: True, 3: False, 4: False, 5: False, 6: False}, 4),
#         (1, {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5),
#     ])
# def test_calculate_no_players_to_act(my_position, fold_tracker, expected):
#     actual = calculate_no_players_to_act(fold_tracker, my_position)
#     assert actual == expected
#
#
# @pytest.mark.parametrize('player_plaques,my_position,expected', [
#         # I am on the button, so I am in position to bettor
#         ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'green', 6: ''}, 6, True),
#         # I am in 5th position and player on the button bet so I am NOT in position to bettor
#         ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'green', 6: 'orange'}, 5, False),
#         # I am in 4th position and player 5th position bet so I am NOT in position to bettor
#         ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'orange', 6: 'green'}, 4, False),
#         # I am in 4th position and player 3rd position bet so I am NOT in position to bettor
#         ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'grey', 6: 'green'}, 4, True),
#     ])
# def test_am_i_in_position_to_bettor_calculator(player_plaques, my_position, expected):
#     actual = am_i_in_position_to_bettor_calculator(player_plaques, my_position)
#     assert actual == expected
#
#
# @pytest.mark.parametrize('stack_tracker,has_it_been_three_bet,pot_size,expected', [
#         # It has been 3-bet
#         ({1: 80, 2: 80, 3: 80, 4: 80, 5: 80, 6: 80}, True, 10, (2, 8)),
#         # It has not been 3-bet
#         ({1: 80, 2: 80, 3: 80, 4: 80, 5: 80, 6: 80}, False, 10, (8, 8)),
#     ])
# def test_my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size, expected):
#     actual = my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size, 1)
#     assert actual == expected
#
#
# @pytest.mark.parametrize('fold_tracker,no_players_to_act_ahead_of_me,'
#                          'my_SPR,guy_to_right_bet_size,'
#                          'street_we_are_on,check_raise_hand_condition,'
#                          'my_position,expected', [
#         # not check_raise_hand_condition
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
#           100, 0, 'flop', False, 5, False),
#         # no one is to act ahead of me
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 0,
#           100, 0, 'flop', True, 5, False),
#         # someone has bet
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
#           100, 10, 'flop', True, 5, False),
#         # I am in position 5 and guy in pos 6 has not folded
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
#           100, 0, 'flop', True, 5, True),
#         # I am in position 5 and guy in pos 6 has not folded,
#         # we are on turn but my SPR is not in the check raising range
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
#           1, 0, 'turn', True, 5, False),
#         # Same as above but my SPR is in the check raising range
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
#           2.7, 0, 'turn', True, 5, True),
#         # same as above but we are on the river
#         ({1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 5,
#           2.7, 0, 'river', True, 5, False),
#     ])
# def test_are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
#                                         my_SPR, guy_to_right_bet_size,
#                                         street_we_are_on, check_raise_hand_condition, my_position, expected):
#     actual = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
#                                            pot_size, my_SPR, stack_tracker, guy_to_right_bet_size,
#                                            street_we_are_on, check_raise_hand_condition, my_position=my_position)
#     assert actual == expected
#
#
# def run_this_function_patch(something):
#     return 'FOLD', {}
#
# class GoToRightStreetTest(unittest.TestCase):
#
#     def test_go_to_the_right_street_pre_flop(self):
#         with patch('app.run_this_on_pre_flop_app_dot_py') as mocked_function:
#             mocked_function.side_effect = [run_this_function_patch('something')]
#             street_we_are_on = 'pre_flop_play'
#             go_to_the_right_street(action, street_we_are_on, extra_information,
#                                             my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
#                                             my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
#                                             hand_ratings_board1_summary, hand_ratings_board2_summary,
#                                             flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
#                                             AMHOF, AMHOT, AMHOR)
#             mocked_function.assert_called_once()
#
#     def test_go_to_the_right_street_flop(self):
#         with patch('app.run_this_on_the_flop_app_dot_py') as mocked_function:
#             mocked_function.side_effect = [run_this_function_patch('something')]
#             street_we_are_on = 'on_flop'
#             go_to_the_right_street(action, street_we_are_on, extra_information,
#                                             my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
#                                             my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
#                                             hand_ratings_board1_summary, hand_ratings_board2_summary,
#                                             flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
#                                             AMHOF, AMHOT, AMHOR)
#             mocked_function.assert_called_once()
#
#     def test_go_to_the_right_street_turn(self):
#         with patch('app.run_this_on_the_turn_app_dot_py') as mocked_function:
#             mocked_function.side_effect = [run_this_function_patch('something')]
#             street_we_are_on = 'on_turn'
#             go_to_the_right_street(action, street_we_are_on, extra_information,
#                                             my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
#                                             my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
#                                             hand_ratings_board1_summary, hand_ratings_board2_summary,
#                                             flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
#                                             AMHOF, AMHOT, AMHOR)
#             mocked_function.assert_called_once()
#
# # NOTE I have skipped out testing the functions:
# # run_this_on_pre_flop_app_dot_py
# # run_this_on_the_turn_app_dot_py
# # run_this_on_the_flop_app_dot_py
# # run_this_on_the_river_app_dot_py
#
# # NO POINT IN TESTING THESE FUNCTIONS, LOOK AT THEM.
#
#
# @pytest.mark.parametrize('street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR, expected', [
#         ('pre_flop_play', {}, None, None, None, (True, True, {}, {}, {}, {},
#                                                  None, None, 'pre_flop_play', {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True},
#                                                  False, None, None, None)),
#     ])
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_fill_my_hand_rating_pre_flop(mock_determine_on_what_street,
#                                       street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR,expected):
#     """"
#     Search for 'Mocking Classes' https://docs.python.org/3/library/unittest.mock-examples.html
#     """
#     mock_determine_on_what_street.return_value = street_we_are_on
#     with patch('app.ShouldWePlayThisPreFlopHand') as mock_SWPTHPF:
#         instance = mock_SWPTHPF.return_value
#         instance.does_my_hand_meet_5k_strat.return_value=True
#         instance.extra_pre_flop_hands_to_play.return_value = True
#         actual = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)
#
#     assert actual == expected
#
# @pytest.mark.parametrize('street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR, '
#                          'organise_flop_return_val, expected', [
#         # misdetected_board = True
#         ('on_flop', {}, None, None, None, ([], [], True), ({}, {}, {}, {}, {}, {},
#                                                            None, None, 'on_flop', {'pre_flop_play': False, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True},
#                                                            True, None, None, None)),
#
#         # misdetected_board = False
#         ('on_flop', {}, None, None, None, ([], [], False), ({}, {}, {}, {}, {}, {},
#                                                             [], [], 'on_flop', {'pre_flop_play': False, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True},
#                                                             False, 'to_be_replaced', None, None)),
#     ])
# @mock.patch('app.TheFlop')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_fill_my_hand_rating_on_flop(mock_determine_on_what_street, mock_TheFlop,
#                                      street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR,
#                                      organise_flop_return_val,expected):
#     """"
#     Search for 'Mocking Classes' https://docs.python.org/3/library/unittest.mock-examples.html
#     """
#     instance = mock_TheFlop.return_value
#     instance.organise_flop.return_value = organise_flop_return_val
#     mock_determine_on_what_street.return_value = street_we_are_on
#     streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}
#     with patch('app.FillHandOnFlop') as mock_FillHandOnFlop:
#         instance = mock_FillHandOnFlop.return_value
#         instance.my_hand_ratings_on_both_flops.return_value=(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
#                                                              my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
#                                                              hand_ratings_board1_summary, hand_ratings_board2_summary)
#         actual = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)
#
#     # I am not sure how to set the return value of mock_FillHandOnFlop, if I set it to something,
#     # then instance.my_hand_ratings_on_both_flops throws an error, so just replace the expected value for AMHOF
#     expected_list = list(expected)
#     if expected_list[11] == 'to_be_replaced':
#         expected_list[11] = instance
#         expected = tuple(expected_list)
#     assert actual == expected
#
# @pytest.mark.parametrize('street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR, '
#                          'organise_turn_return_val, expected', [
#     # misdetected_board = True
#     ('on_turn', {}, None, None, None, ([], [], True), ({}, {}, {}, {}, {}, {},
#                                                            None, None, 'on_turn', {'pre_flop_play': False, 'on_flop': False, 'on_turn': True, 'on_river': False, 'first_run': True},
#                                                            True, None, None, None)),
#
#     # misdetected_board = False
#     ('on_turn', {}, None, None, None, ([], [], False), ({}, {}, {}, {}, {}, {},
#                                                        [], [], 'on_turn',
#                                                        {'pre_flop_play': False, 'on_flop': False, 'on_turn': True,
#                                                         'on_river': False, 'first_run': True},
#                                                        False, None, 'to_be_replaced', None)),
#     ])
# @mock.patch('app.TheTurn')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_fill_my_hand_rating_on_turn(mock_determine_on_what_street, mock_TheTurn,
#                                      street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR,
#                                      organise_turn_return_val,expected):
#     """"
#     Search for 'Mocking Classes' https://docs.python.org/3/library/unittest.mock-examples.html
#     """
#     instance = mock_TheTurn.return_value
#     instance.organise_turn.return_value = organise_turn_return_val
#     mock_determine_on_what_street.return_value = street_we_are_on
#     streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}
#     with patch('app.FillMyHandOnTurn') as mock_FillMyHandOnTurn:
#         instance = mock_FillMyHandOnTurn.return_value
#         instance.my_hand_ratings_on_both_turns.return_value=(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
#                                                              my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
#                                                              hand_ratings_board1_summary, hand_ratings_board2_summary)
#         actual = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)
#
#     # I am not sure how to set the return value of FillMyHandOnTurn, if I set it to something,
#     # then instance.my_hand_ratings_on_both_turns throws an error, so just replace the expected value for AMHOT
#     expected_list = list(expected)
#     if expected_list[12] == 'to_be_replaced':
#         expected_list[12] = instance
#         expected = tuple(expected_list)
#     assert actual == expected
#
# @pytest.mark.parametrize('street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR, '
#                          'organise_river_return_val, expected', [
#     # misdetected_board = True
#     ('on_river', {}, None, None, None, ([], [], True), ({}, {}, {}, {}, {}, {},
#                                                            None, None, 'on_river', {'pre_flop_play': False, 'on_flop': False,
#                                                                                     'on_turn': False, 'on_river': True, 'first_run': True},
#                                                            True, None, None, None)),
#
#     # misdetected_board = False
#     ('on_river', {}, None, None, None, ([], [], False), ({}, {}, {}, {}, {}, {},
#                                                        [], [], 'on_river',
#                                                        {'pre_flop_play': False, 'on_flop': False, 'on_turn': False,
#                                                         'on_river': True, 'first_run': True},
#                                                        False, None, None, 'to_be_replaced')),
#     ])
# @mock.patch('app.TheRiver')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_fill_my_hand_rating_on_river(mock_determine_on_what_street, mock_TheRiver,
#                                      street_we_are_on, extra_information, AMHOF, AMHOT, AMHOR,
#                                      organise_river_return_val,expected):
#     """"
#     Search for 'Mocking Classes' https://docs.python.org/3/library/unittest.mock-examples.html
#     """
#     instance = mock_TheRiver.return_value
#     instance.organise_river.return_value = organise_river_return_val
#     mock_determine_on_what_street.return_value = street_we_are_on
#     streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}
#     with patch('app.FillMyHandOnRiver') as mock_FillMyHandOnRiver:
#         instance = mock_FillMyHandOnRiver.return_value
#         instance.my_hand_ratings_on_both_rivers.return_value=({}, {}, {}, {})
#         actual = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)
#
#     # I am not sure how to set the return value of FillMyHandOnRiver, if I set it to something,
#     # then instance.my_hand_ratings_on_both_rivers throws an error, so just replace the expected value for AMHOR
#     expected_list = list(expected)
#     if expected_list[13] == 'to_be_replaced':
#         expected_list[13] = instance
#         expected = tuple(expected_list)
#     assert actual == expected
#
#
# @pytest.mark.parametrize('streets_we_are_on,street_we_are_on,streets_completed,is_it_my_turn_to_act,'
#                          'hit_pre_flop_edge_case,go_to_the_right_street_return_val,expected', [
#         # previous_street_detected
#         ([], 'pre_flop_play',
#          {'pre_flop_play': True, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True}, True, False,
#         (), (None, {}, 'previous_street_detected')),
#         # pre_flop_edge_case_hit
#         (['pre_flop_play'], 'pre_flop_play',
#          {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, True, True,
#         (), (None, {}, 'pre_flop_edge_case_hit')),
#         # pre_flop_edge_case_hit NOT hit, and we FOLDed
#         (['pre_flop_play'], 'pre_flop_play',
#          {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, True, False,
#         ('FOLD', {}), ('FOLD', {}, False)),
#         # Second previous_street_detected
#         (['on_flop', 'pre_flop_play'], 'on_flop',
#          {'pre_flop_play': True, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True}, True, False,
#         ('CALL', {}), (None, {}, 'previous_street_detected')),
#         # Next street detected
#         (['on_flop', 'on_flop', 'on_turn'], 'on_flop',
#          {'pre_flop_play': True, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True}, True, False,
#         ('CALL', {}), ('CALL', {}, False)),
#         # Third and final previous_street_detected
#         (['on_flop', 'on_flop', 'on_flop', 'pre_flop_play'], 'on_flop',
#          {'pre_flop_play': True, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True}, True, False,
#         ('CALL', {}), (None, {}, 'previous_street_detected')),
#     ])
# @mock.patch('app.click_fold_call_bet')
# @mock.patch('app.go_to_the_right_street')
# @mock.patch('app.check_pre_flop_edge_case')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_7_detect_whos_turn_to_act.whos_turn_to_act.IsItMyTurnToAct.is_it_my_turn_to_act')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_analyse_current_street(mock_determine_on_what_street, mock_is_it_my_turn_to_act, mock_check_pre_flop_edge_case,
#                                 mock_go_to_the_right_street, mock_click_fold_call_bet,
#                                 streets_we_are_on, street_we_are_on, streets_completed, is_it_my_turn_to_act,
#                                 hit_pre_flop_edge_case, go_to_the_right_street_return_val, expected):
#     """
#     N.B streets_we_are_on is used to set calls to ftr.determine_on_what_street() in the function.
#     Whereas street_we_are_on is the street that our bot detected when we entered this function.
#     """
#     mock_determine_on_what_street.side_effect = streets_we_are_on
#     mock_is_it_my_turn_to_act.return_value = is_it_my_turn_to_act
#     mock_check_pre_flop_edge_case.return_value = hit_pre_flop_edge_case
#     mock_go_to_the_right_street.return_value = go_to_the_right_street_return_val
#     actual = analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
#                                     my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
#                                     hand_ratings_board1_summary, hand_ratings_board2_summary,
#                                     flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
#                                     street_to_num_mapper, AMHOF, AMHOT, AMHOR)
#     assert actual == expected
#
#
#
# @pytest.mark.parametrize('streets_we_are_on,streets_completed,pre_flop_edge_case,expected', [
#         # First time to act and we are in pre_flop_play, and misdetected a board
#         (['pre_flop_play', 'pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
#          {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}, False,
#          'misdetected_hand_folding_and_moving_to_next_hand'),
#     ])
# @mock.patch('app.click_fold_call_bet')
# @mock.patch('app.fill_my_hand_rating_on_flop_turn_river')
# @mock.patch('app.analyse_current_street')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_run_new_hand_first_time_on_pre_flop_misdetected_hand(mock_determine_on_what_street, mock_analyse_current_street, mock_fill_pre_flop, mock_click_fold_call_bet,
#                                              streets_we_are_on, streets_completed, pre_flop_edge_case, expected):
#
#     mock_determine_on_what_street.side_effect = streets_we_are_on
#     mock_analyse_current_street.return_value = 'FOLD', {}
#     mock_fill_pre_flop.return_value = {}, {}, {}, {}, {}, {},[], [], 'pre_flop_play', streets_completed, True, AMHOF, AMHOT, AMHOR
#     actual = run_new_hand(streets_completed = streets_completed)
#
#     # assert that click_fold_call_bet is called with 'FOLD', False
#     mock_click_fold_call_bet.assert_called_once_with('FOLD', 10)
#     # assert we hit the end of the function call for run_new_hand
#     assert actual == expected
#
#
# @pytest.mark.parametrize('streets_we_are_on,streets_completed,pre_flop_edge_case,'
#                          'analyse_current_street_return_value,expected', [
#         # Continuation from unit test above where we have filled in our pre_flop hand
#         # So we jump into that second while loop -> while streets_completed[street_we_are_on]
#
#         # testing we hit the pre_flop edge case, and end the current hand right there and then
#         (['pre_flop_play', 'pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
#          {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True},
#          True, ('CALL', {}, False), 'end_of_current_hand_due_to_pre_flop_edge_case'),
#
#         # testing no pre_flop edge case, and in analyse_current_street previous_street_detected
#         (['pre_flop_play', 'pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
#          {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True},
#          False, ('CALL', {},'previous_street_detected'),'previous_street_detected'),
#         # Same as above but in analyse_current_street we just FOLDED
#         (['pre_flop_play', 'pre_flop_play', 'pre_flop_play', 'pre_flop_play'],
#          {'pre_flop_play': True, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True},
#          False, ('FOLD', {},False),'end_of_current_hand_we_folded_after_analyse_current_street'),
#
#     ])
# @mock.patch('app.click_fold_call_bet')
# @mock.patch('app.fill_my_hand_rating_on_flop_turn_river')
# @mock.patch('app.analyse_current_street')
# @mock.patch('app.check_pre_flop_edge_case')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_7_detect_whos_turn_to_act.whos_turn_to_act.IsItMyTurnToAct.is_it_my_turn_to_act')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_run_new_hand_pre_flop_hands_filled(mock_determine_on_what_street, mock_is_it_my_turn_to_act,
#                                             mock_check_pre_flop_edge_case, mock_analyse_current_street,
#                                             mock_fill_my_hand_rating_on_flop_turn_river, mock_click_fold_call_bet,
#                                             streets_we_are_on, streets_completed, pre_flop_edge_case, analyse_current_street_return_value, expected):
#     mock_determine_on_what_street.side_effect = streets_we_are_on
#     mock_analyse_current_street.return_value = analyse_current_street_return_value
#     mock_is_it_my_turn_to_act.return_value = True
#     mock_check_pre_flop_edge_case.return_value = pre_flop_edge_case
#
#     actual = run_new_hand(streets_completed = streets_completed)
#
#     assert actual == expected
#
#
# @pytest.mark.parametrize('streets_we_are_on,streets_completed,pre_flop_edge_case,expected', [
#         # test We are in a previous street than the latest one, so must be next hand -> FOLD
#         # testing it when we are inside the second while loop
#         (['on_flop', 'pre_flop_play'],
#          {'pre_flop_play': True, 'on_flop': True, 'on_turn': False, 'on_river': False, 'first_run': True}, True,
#          'end_of_current_hand_previous_street_detected_so_new_hand'),
# ])
# @mock.patch('app.fill_my_hand_rating_on_flop_turn_river')
# @mock.patch('app.analyse_current_street')
# @mock.patch('app.check_pre_flop_edge_case')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_7_detect_whos_turn_to_act.whos_turn_to_act.IsItMyTurnToAct.is_it_my_turn_to_act')
# @mock.patch('all_steps_with_coordinates_new_laptop.step_4_determine_street.flop_turn_river.FlopTurnRiver.determine_on_what_street')
# def test_run_new_hand_previous_street_detected(mock_determine_on_what_street, mock_is_it_my_turn_to_act,
#                                                mock_check_pre_flop_edge_case, mock_analyse_current_street,
#                                                mock_fill_my_hand_rating_on_flop_turn_river,
#                                                streets_we_are_on, streets_completed, pre_flop_edge_case, expected):
#     mock_determine_on_what_street.side_effect = streets_we_are_on
#     mock_analyse_current_street.return_value = 'FOLD', {}
#     mock_is_it_my_turn_to_act.return_value = True
#     mock_check_pre_flop_edge_case.return_value = pre_flop_edge_case
#
#     actual = run_new_hand(streets_completed=streets_completed)
#
#     assert actual == expected
#
#
# @pytest.mark.parametrize('player_plaques, pot_size, total_pot_including_bets,expected', [
#     # two oranges detected, i.e. it has been bet then raised
#     ({1:'grey', 2: 'grey', 3: 'grey', 4: 'blue', 5:'orange', 6: 'orange'}, 10, 35, True),
#     # less than 30% pot bet
#     ({1:'grey', 2: 'grey', 3: 'orange', 4: 'green', 5:'blue', 6: 'grey'},10, 14, False),
#     # normal bet, let's say pot size
#     ({1:'grey', 2: 'grey', 3: 'orange', 4: 'green', 5:'blue', 6: 'grey'},10, 30, True),
# ])
# def test_check_real_bet(player_plaques, pot_size, total_pot_including_bets, expected):
#     actual = check_real_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection, stack_tracker,
#                             hand_ratings_board1_summary, hand_ratings_board2_summary, no_players_in_pot)
#
#     assert actual == expected
#
#
# def test_run_this_on_the_flop_app_dot_py_runtime():
#     PSABM = PotSizeAndActionBehindMe(my_position)
#     run_this_on_the_flop_app_dot_py(extra_information, AMHOF,
#                                     hand_ratings_board1_summary, hand_ratings_board2_summary,
#                                     'flop', pot_size, PSABM, stack_tracker)
#
#     PSABM = PotSizeAndActionBehindMe(my_position)
#     run_this_on_the_flop_app_dot_py(extra_information, AMHOF,
#                                     hand_ratings_board1_summary, hand_ratings_board2_summary,
#                                     'flop', pot_size, PSABM, stack_tracker)
