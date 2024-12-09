import pytest
from poker_bot_final.app import calculate_no_players_to_act, am_i_in_position_to_bettor_calculator

###############################
"""
Note when running unit test on app.py you need to comment out the while loop at 
the bottom of the page of it will free, because it's a "while True" statement. 
"""
###############################


@pytest.mark.parametrize('my_position,fold_tracker,expected', [
        (6, {1: False, 2: True, 3: True, 4: True, 5: False, 6: True}, 0),  # I am on the button, so no one ahead of me to act
    ])
def test_calculate_no_players_to_act(my_position, fold_tracker, expected):
    actual = calculate_no_players_to_act(fold_tracker, my_position)
    assert actual == expected


@pytest.mark.parametrize('player_plaques,my_position,expected', [
        # I am on the button, so I am in position to bettor
        ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'green', 6: ''}, 6, True),
        # I am on the button, so I am in position to bettor
        ({1: 'orange', 2: 'grey', 3: 'orange', 4: 'grey', 5: 'green', 6: ''}, 6, True),
    ])
def test_am_i_in_position_to_bettor_calculator(player_plaques, my_position, expected):
    actual = am_i_in_position_to_bettor_calculator(player_plaques, my_position)
    assert actual == expected
