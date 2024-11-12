import pytest
import mock
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn


stack_tracker = {1:500, 2:600, 3:100, 4:100, 5:300, 6:200}
SPR_tracker = {1:5, 2:6, 3:1, 4:1, 5:3, 6:2}
guy_to_right_bet_size = 100
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4
turn1 = [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']]
turn2 = [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']]


class TestFillMyHandOnTurn:

    @pytest.mark.parametrize('turn1_nums,turn2_nums,expected_res', [
        ([10, 10, 7, 2], [10, 10, 7, 2], (True, True, True, True)),  # board paired, and top card paired
        ([10, 7, 7, 2], [10, 7, 7, 2], (True, False, True, False)),  # board paired, and NOT top card paired
        ([10, 8, 7, 2], [10, 8, 7, 2], (False, False, False, False)),  # NOT board paired, and NOT top card paired
    ])
    def test_did_board_pair_on_turn(self, turn1_nums,turn2_nums,expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turn1_nums = turn1_nums
        amhot.turn2_nums = turn2_nums

        actual = amhot.did_board_pair_on_turn()
        assert actual == expected_res

    @pytest.mark.parametrize('turn1,turn2,did_board_pair_on_turn,expected', [
        ([[10, 'S'], [10, 'S'], [7, 'S'], [2, 'C']], [[10, 'S'], [10, 'S'], [7, 'S'], [2, 'C']], False,
         (True, 14, 'S', True, 14, 'S', 13, 13)),
        ([[14, 'C'], [13, 'S'], [2, 'C'], [2, 'C']], [[14, 'C'], [13, 'S'], [2, 'C'], [2, 'C']], False,
         (True, 13, 'C', True, 13, 'C', 12, 12)),
        # Test no flush completed
        ([[10, 'S'], [9, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [7, 'C'], [2, 'S']], False,
         (False, None, None, False, None, None, None, None)),
        # Test if the other board contains the nut flush nums
        ([[14, 'S'], [13, 'S'], [12, 'S'], [2, 'C']], [[11, 'S'], [10, 'C'], [3, 'S'], [2, 'S']], False,
         (True, 10, 'S', True, 10, 'S', 9, 9)),
        # Test if flush completed but board pair
        ([[14, 'S'], [13, 'S'], [12, 'S'], [12, 'C']], [[11, 'S'], [10, 'C'], [10, 'S'], [3, 'S']], True,
         (False, None, None, False, None, None, None, None)),
    ])
    def test_flush_completed_on_turn(self, turn1, turn2, did_board_pair_on_turn, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.did_board_pair_on_turn1 = did_board_pair_on_turn
        amhot.did_board_pair_on_turn2 = did_board_pair_on_turn
        actual = amhot.flush_completed_on_turn()
        assert actual == expected

    @pytest.mark.parametrize('turn,straight_completed,list_of_two_card_straight_completing_combi', [
        # checking for straight btw first 3 cards
        ([[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], True, [[9, 8]]),
        ([[10, 'S'], [9, 'S'], [6, 'S'], [2, 'C']], True, [[8, 7]]),
        ([[10, 'S'], [8, 'S'], [6, 'S'], [2, 'C']], True, [[9, 7]]),
        ([[10, 'S'], [9, 'S'], [8, 'S'], [2, 'C']], True, [[12, 11], [11, 7], [7, 6]]),
        ([[14, 'S'], [13, 'S'], [12, 'S'], [2, 'C']], True, [[11, 10]]),
        ([[14, 'S'], [12, 'C'], [11, 'C'], [2, 'C']], True, [[13, 10]]),
        ([[14, 'S'], [11, 'C'], [10, 'C'], [6, 'C']], True, [[13, 12]]),
        ([[13, 'S'], [12, 'C'], [10, 'C'], [6, 'C']], True, [[14, 11], [11, 9]]),
        ([[13, 'S'], [12, 'C'], [11, 'C'], [6, 'C']], True, [[14, 10], [10, 9]]),
        ([[12, 'S'], [11, 'C'], [9, 'C'], [6, 'C']], True, [[13, 10], [10, 8]]),
        ([[10, 'S'], [9, 'C'], [3, 'C'], [2, 'S']], False, []),
        # # checking for straight btw 2nd 3rd and 4th cards
        ([[14, 'S'], [7, 'S'], [4, 'S'], [3, 'C']], True, [[6, 5]]),
        ([[14, 'S'], [7, 'S'], [6, 'S'], [3, 'C']], True, [[5, 4]]),
        ([[14, 'S'], [7, 'S'], [5, 'S'], [3, 'C']], True, [[6, 4]]),
        ([[14, 'S'], [7, 'S'], [6, 'S'], [5, 'C']], True, [[9, 8], [8, 4], [4, 3]]),
        ([[11, 'S'], [11, 'S'], [10, 'S'], [7, 'C']], True, [[9, 8]]),
        # # # From running bot - AQJ on the flop
        ([[14, 'S'], [12, 'C'], [11, 'D'], [6, 'C']], True, [[13, 10]]),
        # bot - 14 11 5 4 (2 3 for the made straight) - i.e. test 14 is considered 1 as well
        ([[14, 'S'], [11, 'C'], [5, 'D'], [4, 'C']], True, [[3, 2]]),
        ([[14, 'S'], [11, 'C'], [3, 'D'], [2, 'C']], True, [[5, 4]]),
        ([[14, 'S'], [11, 'C'], [5, 'D'], [3, 'C']], True, [[4, 2]]),
        ([[13, 'S'], [4, 'C'], [3, 'D'], [2, 'C']], True, [[6, 5], [5, 1]]),
        ([[10, 'S'], [5, 'C'], [4, 'D'], [3, 'C']], True, [[7, 6], [6, 2], [2, 1]]),  # from bot
    ])
    def test_any_straight_completed_on_turn(self, turn, straight_completed, list_of_two_card_straight_completing_combi):
        # N.B. If you look at the last test, the [5, 1], in the other made_straight function where I check
        # if I have a made straight, I will do the 'change' there, i.e. if I have 14 in my hand I will consider it a 1 as well.
        amhot = FillMyHandOnTurn(num_list, suit_list, turn, turn)
        actual = amhot.any_straight_completed_on_turn(turn)
        assert straight_completed == actual[0]
        for two_card_combi in list_of_two_card_straight_completing_combi:
            assert two_card_combi in actual[1]

    @pytest.mark.parametrize('turn1,turn2,expected', [
        ([[14, 'S'], [13, 'S'], [12, 'H'], [2, 'C']], [[14, 'S'], [13, 'S'], [12, 'H'], [2, 'C']],
         ([[11, 10]], [[11, 10]])),
        ([[14, 'S'], [13, 'S'], [12, 'H'], [11, 'C']], [[14, 'S'], [13, 'S'], [12, 'H'], [11, 'C']],
         ([[14, 10], [13, 10], [12, 10], [11, 10]], [[14, 10], [13, 10], [12, 10], [11, 10]])),
        ([[14, 'S'], [13, 'S'], [12, 'H'], [10, 'C']], [[14, 'S'], [13, 'S'], [12, 'H'], [10, 'C']],
         ([[14, 11], [13, 11], [12, 11], [11, 10]], [[14, 11], [13, 11], [12, 11], [11, 10]])),
        ([[14, 'S'], [13, 'S'], [12, 'S'], [2, 'C']], [[14, 'S'], [13, 'S'], [12, 'S'], [2, 'C']], ([], [])),
        # flush completed
        ([[14, 'S'], [13, 'S'], [12, 'C'], [12, 'C']], [[14, 'S'], [13, 'S'], [12, 'C'], [12, 'C']], ([], [])),
        # board paired
    ])
    def test_two_cards_completing_AKQJ10_straight_turn(self, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.two_cards_completing_AKQJ10_straight_turn()
        assert actual == expected

    @pytest.mark.parametrize('turn1,turn2,board_pair_top_card_turn,expected', [
        ([[10, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], False,
         (True, [[14, 'S']], True, [[14, 'S']])),
        ([[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], [[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], False,
         (True, [[12, 'S'], [14, 'H']], True, [[12, 'S'], [14, 'H']])),
        # Test no flush draw
        ([[14, 'S'], [13, 'C'], [8, 'H'], [2, 'D']], [[14, 'S'], [13, 'C'], [8, 'H'], [2, 'D']], False,
         (False, [], False, [])),
        # Test board paired
        ([[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], [[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], True,
         (False, [], False, [])),
        # Testing if nut flush nums is on other board
        ([[14, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], [[13, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], False,
         (True, [[12, 'S']], True, [[12, 'S']])),
        # from bot; flush draw on flop so also on turn
        ([[13, 'H'], [12, 'H'], [7, 'H'], [2, 'D']], [[10, 'S'], [5, 'D'], [4, 'C'], [3, 'S']], False,
         (False, [], True, [[14, 'S']])),
    ])
    def test_any_flush_draw_on_turn(self, turn1, turn2, board_pair_top_card_turn, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.board_pair_top_card_turn1 = board_pair_top_card_turn
        amhot.board_pair_top_card_turn2 = board_pair_top_card_turn
        actual = amhot.any_flush_draw_on_turn()
        assert actual == expected

    @pytest.mark.parametrize('turn,is_wrap_on_board,list_of_wraps', [
        # ignore the PAIRED cards below; this gets dealt with later - I used it just for testing the other cards create the correct wrap!
        ([[12, 'S'], [8, 'S'], [2, 'H'], [2, 'C']], True, [[11, 10, 9]]),
        ([[14, 'S'], [10, 'S'], [6, 'H'], [2, 'C']], True, [[13, 12, 11], [9, 8, 7], [5, 4, 3]]),
        ([[10, 'S'], [7, 'S'], [2, 'H'], [2, 'C']], True, [[11, 9, 8], [9, 8, 6]]),
        ([[10, 'S'], [7, 'S'], [6, 'H'], [6, 'H']], False, []),  # this should return False as there is made straight
        ([[13, 'S'], [8, 'C'], [5, 'H'], [2, 'D']], True, [[9, 7, 6], [7, 6, 4], [6, 4, 3], [4, 3, 1]]),
        ([[14, 'S'], [13, 'C'], [7, 'H'], [4, 'D']], True, [[12, 11, 10], [8, 6, 5], [6, 5, 3]]),
        ([[13, 'S'], [12, 'C'], [7, 'H'], [2, 'D']], True, [[14, 11, 10], [11, 10, 9]]),
        ([[8, 'S'], [7, 'C'], [2, 'H'], [2, 'D']], True, [[11, 10, 9], [10, 9, 6], [9, 6, 5], [6, 5, 4]]),
        ([[8, 'S'], [6, 'C'], [2, 'H'], [2, 'D']], True, [[10, 9, 7], [9, 7, 5], [7, 5, 4], [5, 4, 3]]),
        ([[14, 'S'], [8, 'C'], [2, 'H'], [2, 'D']], False, [[]])
    ])
    def test_any_wrap_draw_on_turn(self, turn, is_wrap_on_board, list_of_wraps):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn, turn)
        expected_is_wrap_on_board = is_wrap_on_board
        expected_list_of_wraps = list_of_wraps
        actual_wrap_generator = amhot.any_wrap_draw_on_turn(turn)
        actual_wrap_on_board = actual_wrap_generator[0]
        actual_list_of_wraps = actual_wrap_generator[1]

        assert actual_wrap_on_board == expected_is_wrap_on_board
        assert all(wraps in expected_list_of_wraps for wraps in actual_list_of_wraps)

    @pytest.mark.parametrize('turn1,turn2,did_flush_completed_on_turn, expected', [
        ([[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], True, []),
        # no straight flush available
        ([[10, 'S'], [9, 'S'], [7, 'S'], [2, 'C']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], True,
         [[[11, 'S'], [8, 'S']], [[8, 'S'], [6, 'S']]]),  # straight flush available
        ([[10, 'S'], [9, 'S'], [7, 'S'], [2, 'C']], [[6, 'C'], [5, 'C'], [4, 'C'], [2, 'S']], True,
         [[[11, 'S'], [8, 'S']], [[8, 'S'], [6, 'S']], [[8, 'C'], [7, 'C']], [[7, 'C'], [3, 'C']],
          [[3, 'C'], [2, 'C']]]),  # straight flush available
        ([[10, 'S'], [10, 'C'], [9, 'S'], [8, 'S']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], True,
         [[[12, 'S'], [11, 'S']], [[11, 'S'], [7, 'S']], [[7, 'S'], [6, 'S']]]),
        # straight flush available but with paired card
    ])
    def test_two_card_straight_flush_combis_on_turn_generator(self, turn1, turn2, did_flush_completed_on_turn,
                                                              expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.did_flush_completed_on_turn1 = did_flush_completed_on_turn
        amhot.did_flush_completed_on_turn2 = did_flush_completed_on_turn
        actual = amhot.two_card_straight_flush_combis_on_turn_generator()
        assert actual == expected

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        (
                [14, 14, 12, 11, 10, 6], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
                [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
                (True, True, True, True)),  # I have top set
        (
                [13, 13, 12, 11, 10, 6], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
                [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
                (False, False, True, True)),  # I have middle set
        ([12, 12, 9, 9, 10, 6], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
         (False, False, True, True)),  # I have middle set
        ([12, 12, 8, 8, 5, 5], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
         (False, False, True, True)),  # I have bottom set
        (
                [14, 14, 12, 11, 10, 6], [[14, 'S'], [13, 'C'], [5, 'S'], [5, 'C']],
                [[14, 'S'], [13, 'C'], [5, 'S'], [5, 'C']],
                (False, False, False, False)),  # I have top set but board is paired
    ])
    def test_set_on_turn(self, num_list, turn1, turn2, expected):
        """N.B. If I have top set it marks that I have any set too according to the above."""
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.set_on_turn()
        assert actual == expected

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        ([14, 14, 13, 13, 10, 10], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']],
         (True, True, True, True)),  # I have top set
        ([14, 14, 13, 13, 7, 7], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']],
         (False, False, True, True)),  # I have middle set
        ([14, 14, 13, 13, 2, 2], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']],
         (False, False, True, True)),  # I have bottom set
        ([14, 14, 13, 13, 3, 3], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']],
         (False, False, False, False)),  # I have no set
    ])
    def test_is_any_set_my_hand_turn(self, num_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.is_any_set_my_hand_turn()
        assert actual == expected

    @pytest.mark.parametrize('turn1,turn2,num_list,suit_list,expected', [
        ([[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [14, 13, 12, 12, 10, 9],
         ['S', 'S', 'S', 'C', 'C', 'S'], (True, False, True, False, True, True)),  # nut flush in my hand
        ([[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [13, 12, 11, 10, 9, 8],
         ['S', 'S', 'S', 'C', 'C', 'S'], (False, True, False, True, True, True)),  # turned second nut flush
        ([[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [12, 12, 11, 10, 9, 8],
         ['S', 'S', 'S', 'C', 'C', 'S'], (False, True, False, True, False, False)),  # some flush not nut or second nut flush
        ([[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [[10, 'S'], [7, 'S'], [3, 'C'], [2, 'S']], [14, 13, 12, 12, 10, 9],
         ['S', 'C', 'C', 'C', 'C', 'C'], (False, False, False, False, False, False)),  # nut flush num in my hand but no flush
    ])
    def test_did_i_turn_any_flush(self, turn1, turn2, num_list, suit_list, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.did_i_turn_any_flush()
        assert actual == expected

    @pytest.mark.parametrize('turn1,turn2,num_list,suit_list,expected', [
        ([[10, 'S'], [7, 'S'], [6, 'C'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'C'], [2, 'C']], [14, 13, 12, 12, 9, 8],
         ['S', 'S', 'S', 'C', 'C', 'S'], (True, False, True, False)),  # nut straight in my hand
        ([[10, 'S'], [8, 'S'], [7, 'C'], [2, 'C']], [[10, 'S'], [8, 'S'], [7, 'C'], [2, 'C']], [14, 13, 11, 11, 9, 8],
         ['S', 'S', 'S', 'C', 'C', 'S'], (True, False, True, False)),  # nut straight in my hand
        ([[10, 'S'], [8, 'S'], [7, 'C'], [2, 'C']], [[10, 'S'], [8, 'S'], [7, 'C'], [2, 'C']], [14, 13, 12, 12, 9, 6],
         ['S', 'S', 'S', 'C', 'C', 'S'], (False, True, False, True)),  # some straight in my hand
        ([[10, 'S'], [8, 'S'], [7, 'C'], [2, 'C']], [[10, 'S'], [8, 'S'], [7, 'C'], [2, 'C']], [14, 13, 12, 12, 9, 5],
         ['S', 'S', 'S', 'C', 'C', 'S'], (False, False, False, False)),  # I do not have any straight
        ([[10, 'S'], [7, 'S'], [6, 'C'], [6, 'C']], [[10, 'S'], [7, 'S'], [6, 'C'], [6, 'C']], [14, 13, 12, 12, 9, 8],
         ['S', 'S', 'S', 'C', 'C', 'S'], (False, False, False, False)),  # nut straight but board paired
        ([[10, 'S'], [7, 'S'], [6, 'C'], [2, 'S']], [[10, 'S'], [7, 'S'], [6, 'C'], [2, 'S']], [14, 13, 12, 12, 9, 8],
         ['S', 'S', 'S', 'C', 'C', 'S'], (False, False, False, False)),  # nut straight but flush completed
        ([[14, 'S'], [13, 'S'], [12, 'C'], [2, 'C']], [[14, 'S'], [13, 'S'], [12, 'C'], [2, 'C']],
         [14, 13, 11, 10, 9, 8], ['S', 'S', 'S', 'C', 'C', 'S'], (True, False, True, False)),
        # AKQJ10 nut straight in my hand
        ([[14, 'S'], [13, 'S'], [12, 'C'], [11, 'C']], [[14, 'S'], [13, 'S'], [12, 'C'], [11, 'C']],
         [14, 13, 11, 10, 9, 8], ['S', 'S', 'S', 'C', 'C', 'S'], (True, False, True, False)),
        # AKQJ10 nut straight in my hand with 4 of those cards on the turn
        ([[14, 'S'], [13, 'S'], [12, 'C'], [11, 'C']], [[14, 'S'], [13, 'S'], [12, 'C'], [11, 'C']],
         [10, 10, 10, 10, 9, 8], ['S', 'S', 'S', 'C', 'C', 'S'], (False, True, False, True)),
        # AKQJ10 nut straight in my hand with 4 of those cards on the turn
    ])
    def test_did_i_turn_any_straight(self, turn1, turn2, num_list, suit_list, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.num_list = num_list
        amhot.suit_list = suit_list

        actual = amhot.did_i_turn_any_straight()
        assert actual == expected

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        ([14, 13, 12, 12, 8, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']],
         (True, True, True, True)),  # I have any two pair and with A or K as top pair
        ([14, 13, 12, 12, 8, 6], [[12, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[12, 'S'], [8, 'S'], [6, 'C'], [5, 'H']],
         (True, True, False, False)),  # I have any two pair but no A or K as top pair
        ([6, 6, 6, 5, 5, 5], [[12, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[12, 'S'], [8, 'S'], [6, 'C'], [5, 'H']],
         (True, True, False, False)),  # I have any two pair but no A or K as top pair
    ])
    def test_any_two_pair_on_turn(self, num_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.any_two_pair_on_turn()
        assert actual == expected

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        ([14, 13, 12, 12, 8, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']],
         (True, True, False, False)),  # I have top two pair
        ([14, 13, 12, 12, 7, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']],
         (False, False, True, True)),  # I have two pair with another pair
        ([13, 13, 12, 12, 7, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']],
         (False, False, False, False)),  # I have no pair
        ([14, 13, 12, 12, 8, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [6, 'H']],
         (False, False, False, False)),  # I have top two pair but board paired
    ])
    def test_top_two_pair_or_two_pair_with_top_pair(self, num_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.top_two_pair_or_two_pair_with_top_pair()
        assert actual == expected

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        ([14, 13, 11, 10, 8, 6], [[14, 'S'], [13, 'C'], [12, 'S'], [5, 'C']],
         [[14, 'S'], [13, 'C'], [12, 'S'], [5, 'C']], (True, True)),  # I have AKQJ10 straight in my hand
        ([14, 14, 14, 10, 8, 6], [[14, 'S'], [13, 'C'], [12, 'S'], [11, 'C']],
         [[14, 'S'], [13, 'C'], [12, 'S'], [11, 'C']], (True, True)),  # I have AKQJ10 straight in my hand
        ([10, 10, 10, 10, 8, 6], [[14, 'S'], [13, 'C'], [12, 'S'], [11, 'C']],
         [[14, 'S'], [13, 'C'], [12, 'S'], [11, 'C']], (False, False)),  # I do not have AKQJ10 straight in my hand
        ([14, 13, 11, 10, 8, 6], [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']], (False, False)),
        # I have AKQJ10 straight in my hand but flush completed
        ([14, 13, 11, 10, 8, 6], [[14, 'S'], [13, 'S'], [12, 'S'], [12, 'C']],
         [[14, 'S'], [13, 'S'], [12, 'S'], [12, 'C']], (False, False)),
        # I have AKQJ10 straight in my hand but board paired
    ])
    def test_AKQJ10_nut_straight_in_my_hand_turn(self, num_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.AKQJ10_nut_straight_in_my_hand_turn()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,turn1,turn2,expected', [
        ([12, 11, 10, 9, 8, 6], ['S', 'S', 'S', 'C', 'C', 'C'], [[14, 'S'], [13, 'S'], [9, 'C'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [9, 'C'], [5, 'C']], (True, True, True, True)),  # I have nut flush draw
        ([14, 11, 10, 9, 8, 6], ['H', 'S', 'S', 'C', 'C', 'C'], [[14, 'S'], [13, 'S'], [9, 'C'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [9, 'C'], [5, 'C']], (False, False, True, True)),  # I have some flush draw
        ([12, 11, 10, 9, 8, 6], ['S', 'C', 'D', 'D', 'D', 'D'], [[14, 'S'], [13, 'S'], [9, 'C'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [9, 'C'], [5, 'C']], (False, False, False, False)),
        # I have nut flush draw num but not flush draw
    ])
    def test_is_flush_draw_on_turn(self, num_list, suit_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.is_flush_draw_on_turn()
        assert actual == expected

    @pytest.mark.parametrize('turned_top_set_turn,turned_some_set_turn,did_flush_completed_on_turn,'
                             'did_straight_complete_on_turn,did_board_pair_on_turn1,expected_res', [
        (
            True, True, False, False, False,
            (True, True, True, True)),  # I have top set, and hence some set, nothing completed
        (
            False, True, False, False, False,
            (False, True, False, True)),  # I turned some set, but not top set, nothing completed
        (
            True, True, True, False, False,
            (False, False, False, False)),  # I turned top set, but flush completed
        (
            True, True, False, True, False,
            (False, False, False, False)),  # I turned top set, but straight completed
        (
            True, True, False, False, True,
            (False, False, False, False)),  # I turned top set, but board paired
    ])
    def test_top_set_no_made_straight_or_flush_turn(self, turned_top_set_turn,turned_some_set_turn,did_flush_completed_on_turn,
                                                    did_straight_complete_on_turn,did_board_pair_on_turn1,expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_top_set_turn1 = turned_top_set_turn
        amhot.turned_top_set_turn2 = turned_top_set_turn
        amhot.turned_some_set_turn1 = turned_some_set_turn
        amhot.turned_some_set_turn2 = turned_some_set_turn
        amhot.did_flush_completed_on_turn1 = did_flush_completed_on_turn
        amhot.did_flush_completed_on_turn2 = did_flush_completed_on_turn
        amhot.did_straight_complete_on_turn1 = did_straight_complete_on_turn
        amhot.did_straight_complete_on_turn2 = did_straight_complete_on_turn
        amhot.did_board_pair_on_turn1 = did_board_pair_on_turn1
        amhot.did_board_pair_on_turn2 = did_board_pair_on_turn1
        actual = amhot.top_set_no_made_straight_or_flush_turn()
        assert actual == expected_res

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        (
                [14, 13, 12, 11, 10, 6], [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
                [[14, 'S'], [13, 'C'], [9, 'S'], [5, 'C']],
                (True, True, False, False)),  # I have the nut wrap
        ([12, 12, 11, 10, 10, 6], [[9, 'S'], [8, 'C'], [3, 'S'], [2, 'C']], [[9, 'S'], [8, 'C'], [3, 'S'], [2, 'C']],
         (True, True, False, False)),  # I have the nut wrap
        ([10, 7, 6, 6, 5, 4], [[9, 'S'], [8, 'C'], [3, 'S'], [2, 'C']], [[9, 'S'], [8, 'C'], [3, 'S'], [2, 'C']],
         (False, False, True, True)),  # I have some wrap
        ([7, 7, 6, 6, 5, 4], [[9, 'S'], [8, 'C'], [3, 'S'], [2, 'C']], [[9, 'S'], [8, 'C'], [3, 'S'], [2, 'C']],
         (False, False, True, True)),  # I have some wrap
        ([11, 11, 10, 10, 8, 6], [[9, 'S'], [7, 'C'], [3, 'S'], [2, 'C']], [[9, 'S'], [7, 'C'], [3, 'S'], [2, 'C']],
         (True, True, False, False)),  # I have the nut wrap
        ([11, 11, 11, 8, 6, 5], [[9, 'S'], [7, 'C'], [3, 'S'], [2, 'C']], [[9, 'S'], [7, 'C'], [3, 'S'], [2, 'C']],
         (False, False, True, True)),  # I have some wrap
        ([11, 11, 11, 8, 6, 6], [[9, 'S'], [7, 'C'], [3, 'S'], [2, 'C']], [[9, 'S'], [7, 'C'], [3, 'S'], [2, 'C']],
         (False, False, False, False)),  # I have no wrap
    ])
    def test_nut_wrap_or_any_wrap_in_my_hand_turn(self, num_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.nut_wrap_or_any_wrap_in_my_hand_turn()
        assert actual == expected

    @pytest.mark.parametrize('did_flush_completed_on_turn,did_straight_complete_on_turn,'
                             'turned_top_set_turn,turned_some_set_turn,expected_res', [
        (True, False, True, True, (True, True, True, True)),  # I have top set hence some set too with flush complete
        (False, True, True, True, (True, True, True, True)),  # I have top set hence some set too with straight complete
        (False, False, True, True, (False, False, False, False)),  # I have top set hence some set but nothing complete
        (True, False, False, True, (False, True, False, True)),  # I have some set with flush complete
        (False, False, False, True, (False, False, False, False)),  # I have some set but nothing
    ])
    def test_turned_set_with_something_completed(self, did_flush_completed_on_turn,did_straight_complete_on_turn,
                                                 turned_top_set_turn,turned_some_set_turn,expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.did_flush_completed_on_turn1 = did_flush_completed_on_turn
        amhot.did_flush_completed_on_turn2 = did_flush_completed_on_turn
        amhot.did_straight_complete_on_turn1 = did_straight_complete_on_turn
        amhot.did_straight_complete_on_turn2 = did_straight_complete_on_turn
        amhot.turned_top_set_turn1 = turned_top_set_turn
        amhot.turned_top_set_turn2 = turned_top_set_turn
        amhot.turned_some_set_turn1 = turned_some_set_turn
        amhot.turned_some_set_turn2 = turned_some_set_turn
        actual = amhot.turned_set_with_something_completed()
        assert actual == expected_res

    @pytest.mark.parametrize('turned_nut_flush_draw_on_turn,turned_some_set_turn,did_straight_complete_on_turn,'
                             'turned_top_two_pair_turn,turned_top_pair_with_another_pair_turn,turned_nut_wrap_draw_turn,expected_res', [
        (True, True, False, False, False, False,
         (True, False, False, False, True, False, False, False, False, False, False, False)),
        (True, False, False, True, True, False,
         (False, True, False, False, False, True, False, False, False, False, False, False)),
        (False, True, False, False, False, True,
         (False, False, True, False, False, False, True, False, False, False, False, False)),
        (False, False, False, True, False, True,
         (False, False, False, True, False, False, False, True, False, False, False, False)),
        (True, True, True, False, False, False,
         (False, False, False, False, False, False, False, False, True, False, True, False)),
        (True, False, True, True, True, False,
         (False, False, False, False, False, False, False, False, False, True, False, True)),
    ])
    def test_nut_flush_or_wrap_draw_with_set_or_two_pair(self, turned_nut_flush_draw_on_turn,turned_some_set_turn,did_straight_complete_on_turn,
                                                         turned_top_two_pair_turn,turned_top_pair_with_another_pair_turn,turned_nut_wrap_draw_turn,expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_nut_flush_draw_on_turn1 = turned_nut_flush_draw_on_turn
        amhot.turned_nut_flush_draw_on_turn2 = turned_nut_flush_draw_on_turn
        amhot.turned_some_set_turn1 = turned_some_set_turn
        amhot.turned_some_set_turn2 = turned_some_set_turn
        amhot.did_straight_complete_on_turn1 = did_straight_complete_on_turn
        amhot.did_straight_complete_on_turn2 = did_straight_complete_on_turn
        amhot.turned_top_two_pair_turn1 = turned_top_two_pair_turn
        amhot.turned_top_two_pair_turn2 = turned_top_two_pair_turn
        amhot.turned_top_pair_with_another_pair_turn1 = turned_top_pair_with_another_pair_turn
        amhot.turned_top_pair_with_another_pair_turn2 = turned_top_pair_with_another_pair_turn
        amhot.turned_nut_wrap_draw_turn1 = turned_nut_wrap_draw_turn
        amhot.turned_nut_wrap_draw_turn2 = turned_nut_wrap_draw_turn
        actual = amhot.nut_flush_or_wrap_draw_with_set_or_two_pair()
        assert actual == expected_res

    @pytest.mark.parametrize('turned_nut_flush_draw_on_turn,turned_some_wrap_draw_turn,expected', [
        (True, True, (True, True)),  # I have nut flush draw nut wrap
        (False, True, (False, False)),  # I have one but not the other
        (True, False, (False, False)),
        (False, False, (False, False)),  # I have neither
    ])
    def test_turned_nut_flush_draw_any_wrap(self, turned_nut_flush_draw_on_turn,turned_some_wrap_draw_turn,expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_nut_flush_draw_on_turn1 = turned_nut_flush_draw_on_turn
        amhot.turned_nut_flush_draw_on_turn2 = turned_nut_flush_draw_on_turn
        amhot.turned_some_wrap_draw_turn1 = turned_some_wrap_draw_turn
        amhot.turned_some_wrap_draw_turn2 = turned_some_wrap_draw_turn
        actual = amhot.turned_nut_flush_draw_any_wrap()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,turn1,turn2,expected', [
        ([14, 13, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'C'], [6, 'D'], [5, 'C']],
         [[14, 'D'], [13, 'C'], [6, 'D'], [5, 'C']], (True, True)),  # I have two nut flush draws
        ([13, 13, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'C'], [6, 'D'], [5, 'C']],
         [[14, 'D'], [13, 'C'], [6, 'D'], [5, 'C']], (False, False)),  # I have two flush draw only one nut flush draw
        ([14, 13, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'H'], [6, 'D'], [5, 'C']],
         [[14, 'D'], [13, 'H'], [6, 'D'], [5, 'C']], (False, False)),  # Only one flush draw on turn
        ([14, 13, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'C'], [6, 'D'], [5, 'C']],
         [[14, 'D'], [13, 'C'], [6, 'D'], [6, 'C']], (True, False)),
        # I have two nut flush draws but board paired on second turn
    ])
    def test_nut_flush_draw_both_turns_different_suit(self, num_list, suit_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.nut_flush_draw_both_turns_different_suit()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,turn1,turn2,expected', [
        ([14, 14, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'C'], [12, 'H'], [5, 'C']],
         [[14, 'D'], [13, 'C'], [12, 'H'], [5, 'C']], (True, True)),
        # I have top set nut flush draw with straight completed
        ([14, 14, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'C'], [12, 'H'], [5, 'C']],
         [[14, 'D'], [13, 'C'], [12, 'C'], [5, 'C']], (True, False)),
        # I have top set nut flush draw with straight completed only on one board, other board flush completed
        ([13, 13, 13, 10, 9, 6], ['C', 'D', 'C', 'C', 'D', 'C'], [[14, 'D'], [13, 'C'], [12, 'D'], [5, 'C']],
         [[14, 'D'], [13, 'C'], [12, 'D'], [5, 'C']], (False, False)),
        # I have some set not top set nut flush draw with straight completed
    ])
    def test_nut_flush_draw_top_set_straight_completed(self, num_list, suit_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.nut_flush_draw_top_set_straight_completed()
        assert actual == expected

    @pytest.mark.parametrize('turned_some_wrap_draw_turn,turned_some_flush_draw_on_turn,expected', [
        (True, True, (True, True)),  # I have nut wrap and some flush draw
        (False, True, (False, False)),  # I have one but not the other
        (True, False, (False, False)),  # I have one but not the other
        (False, False, (False, False)),  # I have neither
    ])
    def test_turned_any_wrap_any_flush(self, turned_some_wrap_draw_turn,turned_some_flush_draw_on_turn,expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_some_wrap_draw_turn1 = turned_some_wrap_draw_turn
        amhot.turned_some_wrap_draw_turn2 = turned_some_wrap_draw_turn
        amhot.turned_some_flush_draw_on_turn1 = turned_some_flush_draw_on_turn
        amhot.turned_some_flush_draw_on_turn2 = turned_some_flush_draw_on_turn
        actual = amhot.turned_any_wrap_any_flush()
        assert actual == expected

    @pytest.mark.parametrize('board_pair_top_card_turn,turns,num_list,expected', [

        # expected
        # turned_quads_turn1, turned_nut_house_turn1, turned_overhouse_turn1, turned_nut_house_with_overhouse_avail_turn1, \
        # turned_second_nut_house_turn1, turned_weak_house_turn1, turned_trips_turn1, turned_underhouse_turn1, \
        # turned_quads_turn2, turned_nut_house_turn2, turned_overhouse_turn2, turned_nut_house_with_overhouse_avail_turn2, \
        # turned_second_nut_house_turn2, turned_weak_house_turn2, turned_trips_turn2, turned_underhouse_turn2),

        # TOP CARD PAIRED 10 10 7 2
        # quads
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']]), [10, 10, 3, 3, 3, 3],
         (
                 True, False, False, False, False, False, False, False, True, False, False, False, False, False, False,
                 False)),
        # nut house
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']]), [10, 7, 3, 3, 3, 3],
         (
                 False, True, False, False, False, False, False, False, False, True, False, False, False, False, False,
                 False)),
        # turned_second_nut_house_turn1
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']]), [10, 9, 3, 3, 3, 2],
         (
                 False, False, False, False, True, False, False, False, False, False, False, False, True, False, False,
                 False)),
        # both cards paired 10 10 7 7
        # nut house
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']]), [10, 7, 3, 3, 3, 2],
         (
                 False, True, False, False, False, False, False, False, False, True, False, False, False, False, False,
                 False)),
        # quads
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']]), [10, 10, 3, 3, 3, 2],
         (
                 True, False, False, False, False, False, False, False, True, False, False, False, False, False, False,
                 False)),
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']]), [7, 7, 3, 3, 3, 2],
         (
                 True, False, False, False, False, False, False, False, True, False, False, False, False, False, False,
                 False)),
        # trips
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']]), [10, 5, 3, 3, 3, 2],
         (
                 False, False, False, False, False, False, True, False, False, False, False, False, False, False, True,
                 False)),
        # underhouse
        (True, ([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']]), [7, 7, 3, 3, 3, 3],
         (
                 False, False, False, False, False, False, False, True, False, False, False, False, False, False, False,
                 True)),
        # MIDDLE CARD PAIRED  10 7 7 2
        # overhouse
        (False, ([[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']]), [10, 10, 3, 3, 3, 3],
         (
                 False, False, True, False, False, False, False, False, False, False, True, False, False, False, False,
                 False)),
        # quads
        (False, ([[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']]), [7, 7, 3, 3, 3, 3],
         (
                 True, False, False, False, False, False, False, False, True, False, False, False, False, False, False,
                 False)),
        # nut house with overhouse avail
        (False, ([[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']]), [10, 7, 3, 3, 3, 2],
         (
                 False, True, False, True, False, False, False, False, False, True, False, True, False, False, False,
                 False)),
        # lower house 7 2 in my hand
        (False, ([[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']], [[9, 'S'], [7, 'C'], [7, 'C'], [2, 'S']]), [11, 7, 3, 3, 3, 2],
         (
                 False, False, False, False, False, True, False, False, False, False, False, False, False, True, False,
                 False)),
        # trips
        (False, ([[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']]), [11, 7, 3, 3, 3, 3],
         (
                 False, False, False, False, False, False, True, False, False, False, False, False, False, False, True,
                 False)),
        # underhouse
        (False, ([[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [2, 'S']]), [2, 2, 2, 2, 2, 2],
         (
                 False, False, False, False, False, False, False, True, False, False, False, False, False, False, False,
                 True)),
        # BOTTOM CARD PAIRED  10 7 2 2
        # quads
        (False, ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']]), [2, 2, 2, 2, 2, 2],
         (
                 True, False, False, False, False, False, False, False, True, False, False, False, False, False, False,
                 False)),
        # overhouse with 7's
        (False, ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']]), [7, 7, 3, 3, 3, 3],
         (
                 False, False, True, False, False, False, False, False, False, False, True, False, False, False, False,
                 False)),
        # overhouse with 10's
        (False, ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']]), [10, 10, 3, 3, 3, 3],
         (
                 False, False, True, False, False, False, False, False, False, False, True, False, False, False, False,
                 False)),
        # nut house with overhouse avail
        (False, ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']]), [10, 7, 3, 3, 3, 2],
         (
                 False, False, False, True, False, False, False, False, False, False, False, True, False, False, False,
                 False)),
        # lower house
        (False, ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']]), [14, 7, 3, 3, 3, 2],
         (
                 False, False, False, False, False, True, False, False, False, False, False, False, False, True, False,
                 False)),
        # trips
        (False, ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], [[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']]), [14, 8, 3, 3, 3, 2],
         (
                 False, False, False, False, False, False, True, False, False, False, False, False, False, False, True,
                 False)),
    ])
    def test_turned_any_houses(self, board_pair_top_card_turn,turns,num_list,expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turns[0], turns[1])
        amhot.num_list = num_list
        amhot.board_pair_top_card_turn1 = board_pair_top_card_turn
        amhot.board_pair_top_card_turn2 = board_pair_top_card_turn
        actual = amhot.turned_any_houses()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,turn1,turn2,expected', [
        ([11, 10, 10, 9, 8, 6], ['S', 'S', 'S', 'C', 'C', 'C'], [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']], (True, True)),  # I have straight flush
        ([11, 9, 9, 9, 8, 6], ['S', 'S', 'S', 'C', 'C', 'C'], [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']], (False, False)),  # I do not have straight flush
        ([11, 10, 10, 9, 8, 6], ['S', 'C', 'C', 'C', 'C', 'C'], [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']],
         [[14, 'S'], [13, 'S'], [12, 'S'], [5, 'C']], (False, False)),  # I do not have straight flush
        ([11, 10, 10, 9, 8, 7], ['S', 'S', 'S', 'S', 'C', 'S'], [[10, 'S'], [8, 'S'], [6, 'S'], [5, 'C']],
         [[10, 'S'], [8, 'S'], [6, 'S'], [5, 'C']], (True, True)),  # I have straight flush
        ([11, 10, 10, 9, 7, 6], ['C', 'C', 'C', 'C', 'S', 'S'], [[10, 'S'], [9, 'S'], [8, 'S'], [5, 'C']],
         [[10, 'S'], [9, 'S'], [8, 'S'], [5, 'C']], (True, True)),  # I have straight flush
    ])
    def test_is_straight_flush_on_turn(self, num_list, suit_list, turn1, turn2, expected):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.is_straight_flush_on_turn()
        assert actual == expected

    @pytest.mark.parametrize('turned_nut_flush_draw_some_set_no_straight_compl_turn1,turned_nut_wrap_draw_turn1,'
                             'turned_quads_turn1,turned_nut_straight_turn1,turned_some_set_nothing_completed_turn1,'
                             'turned_underhouse_turn1,'
                             'expected_res', [
                                 (True, True, True, True, True, True, (True, True, True, True, True, True)), # setting one from each group to True

                                 (False, True, True, True, True, True,
                                  (False, True, True, True, True, True)),  # setting made_hand_wont_change in weak_draw to False
                                 
                                 (False, False, False, False, False, False,
                                  (False, False, False, False, False, False)),  # setting all to False
                             ])
    def test_my_hand_ratings_on_both_turns_summary(self, turned_nut_flush_draw_some_set_no_straight_compl_turn1,turned_nut_wrap_draw_turn1,
                                                   turned_quads_turn1,turned_nut_straight_turn1,turned_some_set_nothing_completed_turn1,
                                                   turned_underhouse_turn1, expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_nut_flush_draw_some_set_no_straight_compl_turn1 = turned_nut_flush_draw_some_set_no_straight_compl_turn1
        amhot.turned_nut_wrap_draw_turn1 = turned_nut_wrap_draw_turn1
        amhot.turned_quads_turn1 = turned_quads_turn1
        amhot.turned_nut_straight_turn1 = turned_nut_straight_turn1
        amhot.turned_some_set_nothing_completed_turn1 = turned_some_set_nothing_completed_turn1
        amhot.turned_underhouse_turn1 = turned_underhouse_turn1
        
        actual_res = amhot.my_hand_ratings_on_both_turns()
        hand_ratings_turn1_summary = actual_res[4]

        # N.B. don't change order of the below it matters.
        assert hand_ratings_turn1_summary.get('stronger_draw') == expected_res[0]
        assert hand_ratings_turn1_summary.get('weaker_draw') == expected_res[1]
        assert hand_ratings_turn1_summary.get('absolute_nuts') == expected_res[2]
        assert hand_ratings_turn1_summary.get('shared_nuts') == expected_res[3]
        assert hand_ratings_turn1_summary.get('strong_backup_hand') == expected_res[4]
        assert hand_ratings_turn1_summary.get('made_hand_but_pot_dominated') == expected_res[5]

    @pytest.mark.parametrize('turned_quads_turn1, turned_overhouse_turn1, turned_nut_flush_turn1,'
                             'turned_straight_flush_on_turn1, turned_nut_straight_turn1,'
                             'turned_some_set_nothing_completed_turn1,'
                             'turned_top_two_pair_turn1,'
                             'turned_top_pair_with_another_pair_turn1,'
                             'turned_trips_turn1, turned_nut_house_with_overhouse_avail_turn1,'
                             'turned_underhouse_turn1, turned_second_nut_house_turn1,'
                             'turned_weak_house_turn1, expected_res', [
                                 (True, True, True, True, True, True, True, True,
                                  True, True, True, True, True, True),  # setting everything to True
                                 (False, False, False, False, False, False, False, False,
                                  False, False, False, False, False, False),  # setting everything to False
                             ])
    def test_hand_ratings_turn1_made(self, turned_quads_turn1, turned_overhouse_turn1, turned_nut_flush_turn1,
                                     turned_straight_flush_on_turn1, turned_nut_straight_turn1,
                                     turned_some_set_nothing_completed_turn1,
                                     turned_top_two_pair_turn1,
                                     turned_top_pair_with_another_pair_turn1,
                                     turned_trips_turn1, turned_nut_house_with_overhouse_avail_turn1,
                                     turned_underhouse_turn1, turned_second_nut_house_turn1,
                                     turned_weak_house_turn1, expected_res
                                     ):
            amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
            amhot.turned_quads_turn1 = turned_quads_turn1
            amhot.turned_overhouse_turn1 = turned_overhouse_turn1
            amhot.turned_nut_flush_turn1 = turned_nut_flush_turn1
            amhot.turned_straight_flush_on_turn1 = turned_straight_flush_on_turn1
            amhot.turned_nut_straight_turn1 = turned_nut_straight_turn1
            amhot.turned_some_set_nothing_completed_turn1 = turned_some_set_nothing_completed_turn1
            amhot.turned_top_two_pair_turn1 = turned_top_two_pair_turn1
            amhot.turned_top_pair_with_another_pair_turn1 = turned_top_pair_with_another_pair_turn1
            amhot.turned_trips_turn1 = turned_trips_turn1
            amhot.turned_nut_house_with_overhouse_avail_turn1 = turned_nut_house_with_overhouse_avail_turn1
            amhot.turned_underhouse_turn1 = turned_underhouse_turn1
            amhot.turned_second_nut_house_turn1 = turned_second_nut_house_turn1
            amhot.turned_weak_house_turn1 = turned_weak_house_turn1

            actual_res = amhot.my_hand_ratings_on_both_turns()
            hand_ratings_turn1_made = actual_res[0]
            all_made_hand_ratings = ['absolute_nuts', 'shared_nuts',
                                     'strong_backup_hand',
                                     'made_hand_but_pot_dominated']
            for made_rating in all_made_hand_ratings:
                for hand_type in hand_ratings_turn1_made[made_rating]:
                    assert hand_ratings_turn1_made[made_rating][hand_type] == expected_res

    @pytest.mark.parametrize('turned_quads_turn2, turned_overhouse_turn2, turned_nut_flush_turn2,'
                             'turned_straight_flush_on_turn2, turned_nut_straight_turn2,'
                             'turned_some_set_nothing_completed_turn2,'
                             'turned_top_two_pair_turn2,'
                             'turned_top_pair_with_another_pair_turn2,'
                             'turned_trips_turn2, turned_nut_house_with_overhouse_avail_turn2,'
                             'turned_underhouse_turn2, turned_second_nut_house_turn2,'
                             'turned_weak_house_turn2, expected_res', [
                                 (True, True, True, True, True, True, True, True,
                                  True, True, True, True, True, True),  # setting everything to True
                                 (False, False, False, False, False, False, False, False,
                                  False, False, False, False, False, False),  # setting everything to False
                             ])
    def test_hand_ratings_turn2_made(self, turned_quads_turn2, turned_overhouse_turn2, turned_nut_flush_turn2,
                                     turned_straight_flush_on_turn2, turned_nut_straight_turn2,
                                     turned_some_set_nothing_completed_turn2,
                                     turned_top_two_pair_turn2,
                                     turned_top_pair_with_another_pair_turn2,
                                     turned_trips_turn2, turned_nut_house_with_overhouse_avail_turn2,
                                     turned_underhouse_turn2, turned_second_nut_house_turn2,
                                     turned_weak_house_turn2, expected_res
                                     ):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_quads_turn2 = turned_quads_turn2
        amhot.turned_overhouse_turn2 = turned_overhouse_turn2
        amhot.turned_nut_flush_turn2 = turned_nut_flush_turn2
        amhot.turned_straight_flush_on_turn2 = turned_straight_flush_on_turn2
        amhot.turned_nut_straight_turn2 = turned_nut_straight_turn2
        amhot.turned_some_set_nothing_completed_turn2 = turned_some_set_nothing_completed_turn2
        amhot.turned_top_two_pair_turn2 = turned_top_two_pair_turn2
        amhot.turned_top_pair_with_another_pair_turn2 = turned_top_pair_with_another_pair_turn2
        amhot.turned_trips_turn2 = turned_trips_turn2
        amhot.turned_nut_house_with_overhouse_avail_turn2 = turned_nut_house_with_overhouse_avail_turn2
        amhot.turned_underhouse_turn2 = turned_underhouse_turn2
        amhot.turned_second_nut_house_turn2 = turned_second_nut_house_turn2
        amhot.turned_weak_house_turn2 = turned_weak_house_turn2

        actual_res = amhot.my_hand_ratings_on_both_turns()
        hand_ratings_turn2_made = actual_res[1]
        all_made_hand_ratings = ['absolute_nuts', 'shared_nuts',
                                 'strong_backup_hand',
                                 'made_hand_but_pot_dominated']
        for made_rating in all_made_hand_ratings:
            for hand_type in hand_ratings_turn2_made[made_rating]:
                assert hand_ratings_turn2_made[made_rating][hand_type] == expected_res

    @pytest.mark.parametrize('turned_nut_flush_draw_some_set_no_straight_compl_turn1,'
                             'turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1,'
                             'turned_nut_wrap_draw_some_set_turn1,'
                             'turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1,'
                             'turned_nut_flush_draw_any_wrap_turn1,'
                             'turned_nut_flush_draw_some_set_with_straight_compl_turn1,'
                             'turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1,'
                             'turned_nut_flush_draw_both_turns_different_suit_turn1,'
                             'turned_nut_flush_draw_top_set_straight_completed_turn1,'
                             'turned_any_wrap_any_flush_turn1,'
                             'turned_nut_wrap_draw_turn1, turned_some_wrap_draw_turn1,'
                             'turned_top_set_with_something_completed_turn1,'
                             'turned_some_set_with_something_completed_turn1,'
                             'expected_res', [
                                 (True, True, True, True, True, True, True, True,
                                  True, True, True, True, True, True,
                                  True),  # setting everything to True
                                 (False, False, False, False, False, False, False, False,
                                  False, False, False, False, False, False,
                                  False),  # setting everything to False
                             ])
    def test_hand_ratings_turn1_draw(self, turned_nut_flush_draw_some_set_no_straight_compl_turn1,
                                     turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1,
                                     turned_nut_wrap_draw_some_set_turn1,
                                     turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1,
                                     turned_nut_flush_draw_any_wrap_turn1,
                                     turned_nut_flush_draw_some_set_with_straight_compl_turn1,
                                     turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1,
                                     turned_nut_flush_draw_both_turns_different_suit_turn1,
                                     turned_nut_flush_draw_top_set_straight_completed_turn1,
                                     turned_any_wrap_any_flush_turn1,
                                     turned_nut_wrap_draw_turn1,turned_some_wrap_draw_turn1,
                                     turned_top_set_with_something_completed_turn1,
                                     turned_some_set_with_something_completed_turn1,
                                     expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_nut_flush_draw_some_set_no_straight_compl_turn1 = turned_nut_flush_draw_some_set_no_straight_compl_turn1
        amhot.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1
        amhot.turned_nut_wrap_draw_some_set_turn1 = turned_nut_wrap_draw_some_set_turn1
        amhot.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1
        amhot.turned_nut_flush_draw_any_wrap_turn1 = turned_nut_flush_draw_any_wrap_turn1
        amhot.turned_nut_flush_draw_some_set_with_straight_compl_turn1 = turned_nut_flush_draw_some_set_with_straight_compl_turn1
        amhot.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1
        amhot.turned_nut_flush_draw_both_turns_different_suit_turn1 = turned_nut_flush_draw_both_turns_different_suit_turn1
        amhot.turned_nut_flush_draw_top_set_straight_completed_turn1 = turned_nut_flush_draw_top_set_straight_completed_turn1
        amhot.turned_any_wrap_any_flush_turn1 = turned_any_wrap_any_flush_turn1

        amhot.turned_nut_wrap_draw_turn1 = turned_nut_wrap_draw_turn1
        amhot.turned_some_wrap_draw_turn1 = turned_some_wrap_draw_turn1
        amhot.turned_top_set_with_something_completed_turn1 = turned_top_set_with_something_completed_turn1
        amhot.turned_some_set_with_something_completed_turn1 = turned_some_set_with_something_completed_turn1

        actual_res = amhot.my_hand_ratings_on_both_turns()
        hand_ratings_turn1_draw = actual_res[2]
        all_draw_hand_ratings = ['weaker_draw', 'stronger_draw']

        for draw_rating in all_draw_hand_ratings:
            for hand_type in hand_ratings_turn1_draw[draw_rating]:
                assert hand_ratings_turn1_draw[draw_rating][hand_type] == expected_res

    @pytest.mark.parametrize('turned_nut_flush_draw_some_set_no_straight_compl_turn2,'
                             'turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2,'
                             'turned_nut_wrap_draw_some_set_turn2,'
                             'turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2,'
                             'turned_nut_flush_draw_any_wrap_turn2,'
                             'turned_nut_flush_draw_some_set_with_straight_compl_turn2,'
                             'turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2,'
                             'turned_nut_flush_draw_both_turns_different_suit_turn2,'
                             'turned_nut_flush_draw_top_set_straight_completed_turn2,'
                             'turned_any_wrap_any_flush_turn2,'
                             'turned_nut_wrap_draw_turn2, turned_some_wrap_draw_turn2,'
                             'turned_top_set_with_something_completed_turn2,'
                             'turned_some_set_with_something_completed_turn2,'
                             'expected_res', [
                                 (True, True, True, True, True, True, True, True,
                                  True, True, True, True, True, True,
                                  True),  # setting everything to True
                                 (False, False, False, False, False, False, False, False,
                                  False, False, False, False, False, False,
                                  False),  # setting everything to False
                             ])
    def test_hand_ratings_turn2_draw(self, turned_nut_flush_draw_some_set_no_straight_compl_turn2,
                                     turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2,
                                     turned_nut_wrap_draw_some_set_turn2,
                                     turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2,
                                     turned_nut_flush_draw_any_wrap_turn2,
                                     turned_nut_flush_draw_some_set_with_straight_compl_turn2,
                                     turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2,
                                     turned_nut_flush_draw_both_turns_different_suit_turn2,
                                     turned_nut_flush_draw_top_set_straight_completed_turn2,
                                     turned_any_wrap_any_flush_turn2,
                                     turned_nut_wrap_draw_turn2,turned_some_wrap_draw_turn2,
                                     turned_top_set_with_something_completed_turn2,
                                     turned_some_set_with_something_completed_turn2,
                                     expected_res):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.turned_nut_flush_draw_some_set_no_straight_compl_turn2 = turned_nut_flush_draw_some_set_no_straight_compl_turn2
        amhot.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2
        amhot.turned_nut_wrap_draw_some_set_turn2 = turned_nut_wrap_draw_some_set_turn2
        amhot.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2
        amhot.turned_nut_flush_draw_any_wrap_turn2 = turned_nut_flush_draw_any_wrap_turn2
        amhot.turned_nut_flush_draw_some_set_with_straight_compl_turn2 = turned_nut_flush_draw_some_set_with_straight_compl_turn2
        amhot.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2
        amhot.turned_nut_flush_draw_both_turns_different_suit_turn2 = turned_nut_flush_draw_both_turns_different_suit_turn2
        amhot.turned_nut_flush_draw_top_set_straight_completed_turn2 = turned_nut_flush_draw_top_set_straight_completed_turn2
        amhot.turned_any_wrap_any_flush_turn2 = turned_any_wrap_any_flush_turn2

        amhot.turned_nut_wrap_draw_turn2= turned_nut_wrap_draw_turn2
        amhot.turned_some_wrap_draw_turn2 = turned_some_wrap_draw_turn2
        amhot.turned_top_set_with_something_completed_turn2 = turned_top_set_with_something_completed_turn2
        amhot.turned_some_set_with_something_completed_turn2 = turned_some_set_with_something_completed_turn2

        actual_res = amhot.my_hand_ratings_on_both_turns()
        hand_ratings_turn2_draw = actual_res[3]
        all_draw_hand_ratings = ['weaker_draw', 'stronger_draw']

        for draw_rating in all_draw_hand_ratings:
            for hand_type in hand_ratings_turn2_draw[draw_rating]:
                assert hand_ratings_turn2_draw[draw_rating][hand_type] == expected_res

    def test_flow_of_class_FillMyHandOnTurn(self):
        amhot = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.did_board_pair_on_turn()
        amhot.flush_completed_on_turn()
        
        amhot.any_straight_completed_on_turn(turn1)
        amhot.any_straight_completed_on_turn(turn2)
        amhot.two_cards_completing_AKQJ10_straight_turn()
        amhot.any_flush_draw_on_turn()
        amhot.any_wrap_draw_on_turn(turn1)
        amhot.any_wrap_draw_on_turn(turn2)
        amhot.two_card_straight_flush_combis_on_turn_generator()
        amhot.set_on_turn()
        amhot.is_any_set_my_hand_turn()
        amhot.did_i_turn_any_flush()
        amhot.did_i_turn_any_straight()
        amhot.any_two_pair_on_turn()
        amhot.top_two_pair_or_two_pair_with_top_pair()
        amhot.AKQJ10_nut_straight_in_my_hand_turn()
        amhot.is_flush_draw_on_turn()
        amhot.top_set_no_made_straight_or_flush_turn()
        amhot.nothing_completed_turn1
        amhot.nothing_completed_turn2
        amhot.nut_wrap_or_any_wrap_in_my_hand_turn()
        amhot.turned_set_with_something_completed()

        amhot.nut_flush_or_wrap_draw_with_set_or_two_pair()
        amhot.turned_nut_flush_draw_any_wrap()
        amhot.nut_flush_draw_both_turns_different_suit()
        amhot.nut_flush_draw_top_set_straight_completed()
        amhot.turned_any_wrap_any_flush()
        amhot.turned_any_houses()
        amhot.is_straight_flush_on_turn()
        amhot.nut_wrap_or_any_wrap_in_my_hand_turn()
        amhot.turned_set_with_something_completed()















    # I DON'T SEE USING COMBO DRAW OR ITS ATTRIBUTES ANYWHERE IN MY CODE, LEAVE IT HERE FOR NOW IN
    # CASE THAT i DO IN LIKE AMHOT OT AMHOR, BUT I CAN'T SEE IT FOR NOW
    # @pytest.mark.parametrize(
    #     'is_wrap_draw_on_turn_res,is_flush_draw_on_turn_res,is_top_set_in_my_hand_turn,is_any_set_in_my_hand_turn,did_board_pair_on_turn,hand_rating',
    #     [
    #         (['nut', 'nut'], ['nut', 'nut'], False, False, False, 6.5),  # nut wrap nut flush
    #         (['some', 'some'], ['some', 'some'], False, False, False, 5),  # some wrap some flush
    #         ([None, None], ['nut', 'nut'], True, True, False, 6.5),  # top set nut flush
    #         ([None, None], ['some', 'some'], True, True, False, 6.5),  # top set some flush
    #         ([None, None], ['some', 'some'], False, True, False, 5),  # some set some flush
    #         (['nut', 'nut'], ['nut', 'nut'], False, True, False, 6.5),  # nut wrap nut flush some set
    #         ([None, None], ['some', 'some'], False, True, False, 5),  # some set some flush
    #     ])
    # def test_combo_draw(self, is_wrap_draw_on_turn_res, is_flush_draw_on_turn_res, did_board_pair_on_turn,
    #                     is_top_set_in_my_hand_turn, is_any_set_in_my_hand_turn, hand_rating):
    #     # to be added maybe
    #     return









