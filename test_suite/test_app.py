import pytest
from poker_bot_final.app import calculate_no_players_to_act
# import mock
import sys
from unittest.mock import patch


# @mock.patch('poker_bot_final.CLICKING.click_fold_call_bet')
@pytest.mark.parametrize('my_position,fold_tracker,expected', [
        (6, {1: False, 2: True, 3: True, 4: True, 5: False, 6: True}, 0),  # I am on the button, so no one ahead of me to act
    ])
def test_calculate_no_players_to_act(my_position, fold_tracker, expected):
    with patch(f"{sys.path[0]}.poker_bot_final.CLICKING.click_fold_call_bet") as complex_function_mock:
        actual = calculate_no_players_to_act(fold_tracker, my_position)
        assert actual == expected
