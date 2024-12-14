"""
In this test package I will write unit tests to make sure that all the functions input and output what I'd expect.

Also, I will test how long it takes to run each of the classes- as timing is crucial when running the bot in real time.
"""
import mock, pytest
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards import TheFlop


class TestTheFlop:

    @pytest.mark.parametrize('detect_flop_nums_and_suit_return_value,expected', [
        # no cards are mis-detected when screen-shooting flop
        (([[14, 'D'], [8, 'H'], [10, 'C']], [[14, 'D'], [8, 'H'], [10, 'C']], False),
         ([[14, 'D'], [10, 'C'], [8, 'H']], [[14, 'D'], [10, 'C'], [8, 'H']], False)),
        # something was mis-detected when screen-shooting flop
        # N.B. that in the function the flops are just not sorted if card is misdetected
        (([[14, 'D'], [8, 'H'], [10, 'C']], [[14, 'D'], [8, 'H'], [10, 'C']], True),
         ([[14, 'D'], [8, 'H'], [10, 'C']], [[14, 'D'], [8, 'H'], [10, 'C']], True)),

        ])
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop.FlopHelper.wrap_draw_on_flop')
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop.FlopHelper.flush_draw_on_flop')
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop.FlopHelper.made_straight_on_flop')
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop.FlopHelper.made_flush_on_flop')
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop.FlopHelper.is_any_board_paired_on_flop')
    # note that the line directly below this comment is to mock out the screenshot taking of the flop; so it will appear quite often.
    @mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit')
    def test_organise_flop(self, mock_detect_turn_nums_and_suit, mock_is_any_board_paired_on_flop, mock_made_flush_on_flop, mock_made_straight_on_flop,
                           mock_flush_draw_on_flop, mock_wrap_draw_on_flop, detect_flop_nums_and_suit_return_value, expected):
        mock_detect_turn_nums_and_suit.return_value = detect_flop_nums_and_suit_return_value
        TF = TheFlop()
        actual_flops = TF.organise_flop()
        assert actual_flops == expected
