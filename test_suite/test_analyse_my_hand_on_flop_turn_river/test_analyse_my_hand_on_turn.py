import pytest
import mock
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseMyHandOnTurn, AnalyseTurnDecision


class TestAnalyseTurnDecision:
    @pytest.mark.parametrize('hand_rating_turn1,hand_rating_turn2,guy_to_right_bet_size,pos_players_ahead_of_me,expected_action', [
        (7, 0, 0, [], 'BET'),  # 7 7 rating
        (6.75, 6.75, 0, [], 'BET'),  # 6.75 5.5 rating
        (6.5, 6, 0, [], 'BET'),  # 6.5 6 rating
        (6.5, 5.5, 0, [], 'BET'),  # 6.5 >6 rating, no one has bet
        (6.5, 5.5, 10, [], 'CALL'),  # 6.5 >6 rating, someone has bet
        (5.5, 5.5, 0, [], 'CALL'),  # hand not strong enough, no one bet
        (5.5, 5.5, 10, [], 'FOLD'),  # hand not strong enough, someone bet
    ])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.combo_draw')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_straight_completed_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_flush_completed_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.top_two_pair')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_board_paired_on_turn')
    def test_analyse_action_on_turn(self, mock_board_paired_on_turn, mock_top_two_pair,
                                          mock_is_flush_completed_on_turn, mock_is_straight_completed_on_turn, mock_combo_draw, hand_rating_turn1,
                                          hand_rating_turn2, guy_to_right_bet_size, pos_players_ahead_of_me, expected_action):
        atd = AnalyseTurnDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
                                 positions_of_players_to_act_ahead_of_me, pot_size,
                                 my_position, num_list, suit_list, big_blind)
        actual = atd.analyse_action_on_turn(hand_rating_turn1, hand_rating_turn2, {}, AMHOT)
        assert actual == expected_action


stack_tracker = {1:500, 2:600, 3:100, 4:100, 5:300, 6:200}
SPR_tracker = {1:5, 2:6, 3:1, 4:1, 5:3, 6:2}
guy_to_right_bet_size = 100
positions_of_players_to_act_ahead_of_me = []
pot_size = 100
my_position = 5
num_list = [10, 7, 3, 3, 2, 2]
suit_list = ['S', 'S', 'S', 'S', 'S', 'S']
big_blind = 0.4


class TestAnalyseMyHandOnTurn:

    @pytest.mark.parametrize('turn,did_board_pair,did_board_pair_highest_card', [
        ([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], True, True),  # board paired, paired highest card
        ([[10, 'S'], [7, 'C'], [2, 'C'], [2, 'S']], True, False),  # board paired, paired not highest card
        ([[10, 'S'], [9, 'C'], [7, 'C'], [2, 'S']], False, False),  # board did not pair
        ([[11, 'S'], [11, 'C'], [10, 'C'], [7, 'S']], True, True),  #
    ])
    def test_did_board_pair_on_turn(self, turn, did_board_pair, did_board_pair_highest_card):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn, turn)
        expected_did_board_pair = did_board_pair
        expected_did_board_pair_highest_card = did_board_pair_highest_card

        actual = amhot.did_board_pair_on_turn(turn)
        assert actual == (expected_did_board_pair, expected_did_board_pair_highest_card)

    @pytest.mark.parametrize('turn1,turn2,did_flush_completed_on_turn, expected', [
        ([[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], True, []),  # no straight flush available
        ([[10, 'S'], [9, 'S'], [7, 'S'], [2, 'C']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], True, [[[11, 'S'], [8, 'S']], [[8, 'S'], [6, 'S']]]),  # straight flush available
        ([[10, 'S'], [9, 'S'], [7, 'S'], [2, 'C']], [[6, 'C'], [5, 'C'], [4, 'C'], [2, 'S']], True, [[[11, 'S'], [8, 'S']], [[8, 'S'], [6, 'S']], [[8, 'C'], [7, 'C']], [[7, 'C'], [3, 'C']], [[3, 'C'], [2, 'C']]]),  # straight flush available
        ([[10, 'S'], [10, 'C'], [9, 'S'], [8, 'S']], [[10, 'S'], [10, 'C'], [7, 'S'], [2, 'C']], True, [[[12, 'S'], [11, 'S']], [[11, 'S'], [7, 'S']], [[7, 'S'], [6, 'S']]]),  # straight flush available but with paired card
        ])
    def test_two_card_straight_flush_combis_on_turn_generator(self, turn1, turn2, did_flush_completed_on_turn, expected):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.did_flush_completed_on_turn1 = did_flush_completed_on_turn
        amhot.did_flush_completed_on_turn2 = did_flush_completed_on_turn
        actual = amhot.two_card_straight_flush_combis_on_turn_generator()

        assert actual == expected

    @pytest.mark.parametrize('turn1,turn2,did_board_pair_on_turn,expected', [
        ([[10, 'S'], [10, 'S'], [7, 'S'], [2, 'C']], [[10, 'S'], [10, 'S'], [7, 'S'], [2, 'C']], False, (True, 14, 'S', True, 14, 'S')),
        ([[14, 'C'], [13, 'S'], [2, 'C'], [2, 'C']], [[14, 'C'], [13, 'S'], [2, 'C'], [2, 'C']], False, (True, 13, 'C', True, 13, 'C')),
        ([[10, 'S'], [9, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [9, 'C'], [7, 'C'], [2, 'S']], False, (False, None, None, False, None, None)),
        # Test if the other board contains the nut flush nums
        ([[14, 'S'], [13, 'S'], [12, 'S'], [2, 'C']], [[11, 'S'], [10, 'C'], [3, 'S'], [2, 'S']], False, (True, 10, 'S', True, 10, 'S')),
        # Test if flush completed but board pair
        ([[14, 'S'], [13, 'S'], [12, 'S'], [12, 'C']], [[11, 'S'], [10, 'C'], [10, 'S'], [3, 'S']], True, (False, None, None, False, None, None)),
        ])
    def test_flush_completed_on_turn(self, turn1, turn2, did_board_pair_on_turn, expected):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.did_board_pair_on_turn1 = did_board_pair_on_turn
        amhot.did_board_pair_on_turn2 = did_board_pair_on_turn
        actual = amhot.flush_completed_on_turn()

        assert actual == expected

    @pytest.mark.parametrize('turn,straight_completed,list_of_two_card_straight_completing_combi', [
        # checking for straight btw first 3 cards
        # ([[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], True, [[9, 8]]),
        # ([[10, 'S'], [9, 'S'], [6, 'S'], [2, 'C']], True, [[8, 7]]),
        # ([[10, 'S'], [8, 'S'], [6, 'S'], [2, 'C']], True, [[9, 7]]),
        # ([[10, 'S'], [9, 'S'], [8, 'S'], [2, 'C']], True, [[12, 11], [11, 7], [7, 6]]),
        # ([[14, 'S'], [13, 'S'], [12, 'S'], [2, 'C']], True, [[11, 10]]),
        # ([[14, 'S'], [12, 'C'], [11, 'C'], [2, 'C']], True, [[13, 10]]),
        # ([[14, 'S'], [11, 'C'], [10, 'C'], [6, 'C']], True, [[13, 12]]),
        # ([[13, 'S'], [12, 'C'], [10, 'C'], [6, 'C']], True, [[14, 11], [11, 9]]),
        # ([[13, 'S'], [12, 'C'], [11, 'C'], [6, 'C']], True, [[14, 10], [10, 9]]),
        # ([[12, 'S'], [11, 'C'], [9, 'C'], [6, 'C']], True, [[13, 10], [10, 8]]),
        # ([[10, 'S'], [9, 'C'], [3, 'C'], [2, 'S']], False, []),
        # # checking for straight btw 2nd 3rd and 4th cards
        # ([[14, 'S'], [7, 'S'], [4, 'S'], [3, 'C']], True, [[6, 5]]),
        # ([[14, 'S'], [7, 'S'], [6, 'S'], [3, 'C']], True, [[5, 4]]),
        # ([[14, 'S'], [7, 'S'], [5, 'S'], [3, 'C']], True, [[6, 4]]),
        # ([[14, 'S'], [7, 'S'], [6, 'S'], [5, 'C']], True, [[9, 8], [8, 4], [4, 3]]),
        # ([[11, 'S'], [11, 'S'], [10, 'S'], [7, 'C']], True, [[9, 8]]),
        # # # From running bot - AQJ on the flop
        # ([[14, 'S'], [12, 'C'], [11, 'D'], [6, 'C']], True, [[13, 10]]),
        # # bot - 14 11 5 4 (2 3 for the made straight) - i.e. test 14 is considered 1 as well
        # ([[14, 'S'], [11, 'C'], [5, 'D'], [4, 'C']], False, [[3, 2]]),
        # ([[14, 'S'], [11, 'C'], [3, 'D'], [2, 'C']], False, [[5, 4]]),
        # ([[14, 'S'], [11, 'C'], [5, 'D'], [3, 'C']], False, [[4, 2]]),
        # ([[13, 'S'], [4, 'C'], [3, 'D'], [2, 'C']], False, [[6, 5], [5, 1]]),
        ([[10, 'S'], [5, 'C'], [4, 'D'], [3, 'C']], False, [[7, 6], [6, 2], [2,1]]),  # from bot
        ])
    def test_any_straight_completed_on_turn(self, turn, straight_completed, list_of_two_card_straight_completing_combi):
        # N.B. If you look at the last test, the [5, 1], in the other made_straight function where I check
        # if I have a made straight, I will do the 'change' there, i.e. if I have 14 in my hand I will consider it a 1 as well.
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn, turn)
        expected_straight_completed = straight_completed
        expected_list_of_two_card_straight_completing_combi = list_of_two_card_straight_completing_combi
        actual = amhot.any_straight_completed_on_turn(turn)

        for two_card_combi in list_of_two_card_straight_completing_combi:
            assert two_card_combi in actual[1]


    @pytest.mark.parametrize('turn1,turn2,board_pair_top_card_turn,expected', [
        ([[10, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], False, (True, [[14, 'S']], True, [[14, 'S']])),
        ([[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], [[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], False, (True, [[12, 'S'], [14, 'H']], True, [[12, 'S'], [14, 'H']])),
        ([[14, 'S'], [13, 'C'], [8, 'H'], [2, 'D']], [[14, 'S'], [13, 'C'], [8, 'H'], [2, 'D']], False, (False, [], False, [])),
        # Test board paired
        ([[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], [[14, 'S'], [13, 'S'], [8, 'H'], [2, 'H']], True, (False, [], False, [])),
        # Testing if nut flush nums is on other board
        ([[14, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], [[13, 'S'], [7, 'S'], [6, 'H'], [2, 'C']], False, (True, [[12, 'S']], True, [[12, 'S']])),
        # from bot; flush draw on flop so also on turn
        ([[13, 'H'], [12, 'H'], [7, 'H'], [2, 'D']], [[10, 'S'], [5, 'D'], [4, 'C'], [3, 'S']], False, (False, [], True, [[14, 'S']])),
        ])
    def test_any_flush_draw_on_turn(self, turn1, turn2, board_pair_top_card_turn, expected):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.board_pair_top_card_turn1 = board_pair_top_card_turn
        amhot.board_pair_top_card_turn2 = board_pair_top_card_turn
        actual = amhot.any_flush_draw_on_turn()

        assert actual == expected

    @pytest.mark.parametrize('num_list,turn1,turn2,expected', [
        ([14, 14, 13, 13, 10, 10], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], (True, True, True, True)),  # I have top set
        ([14, 14, 13, 13, 7, 7], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], (False, False, True, True)),  # I have middle set
        ([14, 14, 13, 13, 2, 2], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], (False, False, True, True)),  # I have bottom set
        ([14, 14, 13, 13, 3, 3], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], [[10, 'S'], [7, 'S'], [6, 'S'], [2, 'C']], (False, False, False, False)),  # I have no set
        ])
    def test_is_any_set_my_hand_turn(self, num_list, turn1, turn2, expected):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
        actual = amhot.is_any_set_my_hand_turn()
        assert actual == expected

    @pytest.mark.parametrize('num_list,suit_list,list_of_nut_flush_draw_num_suit_on_turn,expected', [
        ([14, 14, 13, 13, 12, 12], ['S', 'S', 'S', 'C', 'S', 'S'], [[14, 'S'], [13, 'C']], (True, True, True, True)),  # nut flush draw in my hand
        ([12, 12, 12, 12, 11, 11], ['S', 'S', 'S', 'C', 'S', 'S'], [[14, 'S'], [13, 'C']], (True, True, False, False)),  # non-nut flush draw in my hand
        ([14, 14, 9, 9, 9, 6], ['D', 'S', 'C', 'D', 'H', 'S'], [[14, 'S']], (True, True, True, True)),  # nut flush draw in my hand
        ([13, 13, 12, 7, 6, 6], ['S', 'C', 'S', 'C', 'C', 'D'], [[14, 'S']], (True, True, False, False)),  # from bot, I have flush draw
        ])
    def test_is_flush_draw_in_my_hand(self, num_list, suit_list, list_of_nut_flush_draw_num_suit_on_turn, expected):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C']])
        amhot.list_of_nut_flush_draw_num_suit_on_turn1 = list_of_nut_flush_draw_num_suit_on_turn
        amhot.list_of_nut_flush_draw_num_suit_on_turn2 = list_of_nut_flush_draw_num_suit_on_turn
        actual = amhot.is_flush_draw_in_my_hand()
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
        ])
    def test_any_wrap_draw_on_turn(self, turn, is_wrap_on_board, list_of_wraps):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn, turn)
        expected_is_wrap_on_board = is_wrap_on_board
        expected_list_of_wraps = list_of_wraps
        actual_wrap_generator = amhot.any_wrap_draw_on_turn(turn)
        actual_wrap_on_board = actual_wrap_generator[0]
        actual_list_of_wraps = actual_wrap_generator[1]

        assert actual_wrap_on_board == expected_is_wrap_on_board
        assert all(wraps in expected_list_of_wraps for wraps in actual_list_of_wraps)

    # ---------------------------------- below tests whether my_hand_ratings are filled correctly

    @pytest.mark.parametrize('turns,num_list,did_board_pair_on_turn,board_pair_top_card_turn,my_hand_rating', [
        # top card paired
        # (([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']]), [10, 7, 3, 3, 2, 2], True, True, 7),
        # (([[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [2, 'S']]), [10, 2, 3, 3, 2, 2], True, True, 5),
        # (([[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']], [[10, 'S'], [10, 'C'], [7, 'C'], [7, 'S']]), [10, 7, 3, 3, 2, 2], True, True, 7),
        # # middle card paired
        # (([[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']]), [10, 10, 3, 3, 2, 2], True, False, 7),
        # (([[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']]), [7, 7, 3, 3, 2, 2], True, False, 7),
        # (([[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']]), [10, 7, 3, 3, 2, 2], True, False, 6.5),
        # (([[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [7, 'C'], [5, 'S']]), [9, 7, 5, 3, 2, 2], True, False, 5),
        # # bottom card paired
        # (([[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']]), [9, 5, 5, 3, 2, 2], True, False, 7),
        # (([[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']]), [10, 10, 5, 3, 2, 2], True, False, 7),
        # (([[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']]), [7, 7, 5, 3, 2, 2], True, False, 7),
        # (([[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']]), [10, 7, 5, 3, 2, 2], True, False, 6.5),
        # (([[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']], [[10, 'S'], [7, 'C'], [5, 'C'], [5, 'S']]), [8, 7, 5, 3, 2, 2], True, False, 5),
        # (([[7, 'S'], [7, 'C'], [4, 'C'], [4, 'S']], [[7, 'S'], [7, 'C'], [4, 'C'], [4, 'S']]), [14, 4, 4, 3, 3, 2], True, True, 7), # bot
        # (([[13, 'S'], [9, 'C'], [8, 'C'], [8, 'S']], [[13, 'S'], [9, 'C'], [8, 'C'], [8, 'S']]), [14, 10, 9, 7, 3, 2], True, False, 0), # bot, rated my hand a 5 when I didn't have any of the board pairing in my hand
        # (([[14, 'S'], [14, 'C'], [8, 'C'], [6, 'S']], [[14, 'S'], [14, 'C'], [8, 'C'], [6, 'S']]), [11, 10, 8, 8, 5, 3], True, True, 6), # bot, did not detect when I had underhouse
        # (([[13, 'S'], [10, 'C'], [5, 'C'], [5, 'S']], [[13, 'S'], [10, 'C'], [5, 'C'], [5, 'S']]), [11, 11, 10, 4, 3, 3], True, False, 0),  # bot, detected house when I did not have one
        # (([[11, 'S'], [11, 'C'], [10, 'C'], [7, 'S']], [[11, 'S'], [11, 'C'], [10, 'C'], [7, 'S']]), [12, 10, 10, 7, 5, 3], True, True, 6),  # bot did not detect underhouse on turn while runnign bot
        (([[14, 'S'], [9, 'C'], [9, 'C'], [6, 'S']], [[14, 'S'], [9, 'C'], [9, 'C'], [6, 'S']]), [14, 11, 10, 10, 7, 7], True, False, 0),  #

    ],)
    def test_is_board_paired_on_turn(self, turns, num_list, did_board_pair_on_turn,board_pair_top_card_turn, my_hand_rating):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turns[0], turns[1])
        amhot.did_board_pair_on_turn1 = did_board_pair_on_turn
        amhot.did_board_pair_on_turn2 = did_board_pair_on_turn
        amhot.board_pair_top_card_turn1 = board_pair_top_card_turn
        amhot.board_pair_top_card_turn2 = board_pair_top_card_turn
        amhot.num_list = num_list
        amhot.is_board_paired_on_turn()
        assert amhot.hand_ratings_turn1.get('board_paired') == my_hand_rating
        assert amhot.hand_ratings_turn2.get('board_paired') == my_hand_rating

    @pytest.mark.parametrize('num_list,suit_list,did_flush_complete_on_turn,did_board_pair,nut_flush_nums,nut_flush_suit,my_hand_rating', [
        ([14, 13, 12, 12, 10, 9], ['S', 'S', 'S', 'C', 'C', 'S'], True, False, 14, 'S', 7),  # nut flush in my hand
        ([13, 13, 12, 12, 10, 9], ['S', 'S', 'S', 'C', 'C', 'S'], True, False, 14, 'S', 5),  # non nut flush in my hand
        ([13, 13, 12, 12, 10, 9], ['C', 'C', 'C', 'C', 'C', 'C'], True, False, 14, 'S', 0),  # no flush in my hand
        ([14, 13, 12, 12, 10, 9], ['S', 'S', 'S', 'C', 'C', 'S'], True, True, 14, 'S', 0),  # board paired
        ([14, 13, 12, 12, 10, 9], ['S', 'S', 'S', 'C', 'C', 'S'], False, False, 14, 'S', 0),  # no flush on board
        ([14, 14, 13, 13, 4, 2], ['S', 'C', 'H', 'D', 'H', 'S'], True, False, 14, 'C', 0),  # from bot; I only had ace high of the suit, but not flush but it rated it a 7, thinking I had the nut flush.
    ])
    def test_is_flush_completed_on_turn(self, num_list, suit_list,
                                        did_flush_complete_on_turn, did_board_pair, nut_flush_nums, nut_flush_suit, my_hand_rating):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'S']])
        amhot.num_list = num_list
        amhot.suit_list = suit_list
        amhot.did_board_pair_on_turn1 = did_board_pair
        amhot.did_flush_completed_on_turn1 = did_flush_complete_on_turn
        amhot.nut_flush_nums_turn1 = nut_flush_nums
        amhot.nut_flush_suit_turn1 = nut_flush_suit
        amhot.is_flush_completed_on_turn()
        assert amhot.hand_ratings_turn1.get('made_flush') == my_hand_rating

    @pytest.mark.parametrize('num_list,suit_list,did_straight_complete_on_turn1,two_card_combi_completing_straight_on_turn1,'
                             'is_flush_draw_on_turn,is_flush_draw_in_my_hand_turn,is_did_board_paired,did_flush_complete,my_hand_rating', [
        ([14, 13, 12, 12, 8, 6], ['S', 'S', 'S', 'C', 'C', 'S'], True, [[8, 6]], False, False, False, False, 6.5),  # nut straight in my hand
        ([14, 13, 12, 12, 6, 4], ['S', 'S', 'S', 'C', 'C', 'S'], True, [[8, 6], [6, 4]], False, False, False, False, 5),  # non nut straight in my hand
        ([14, 13, 12, 12, 8, 6], ['S', 'S', 'S', 'C', 'C', 'S'], True, [[8, 6], [6, 4]], False, False, True, False, 0),  # I have straight but flush completed
        ([14, 13, 12, 12, 8, 6], ['S', 'S', 'S', 'C', 'C', 'S'], True, [[8, 6], [6, 4]], False, False, False, True, 0),  # I have straight but board paired
        ([14, 13, 12, 11, 10, 6], ['S', 'S', 'S', 'C', 'C', 'S'], True, [[13, 10]], False, False, False, True, 0),  # running bot - AKQJ10 nut straight rainbow board should be rated 6.5 is rated 6
        ([14, 13, 12, 12, 8, 5], ['S', 'S', 'S', 'C', 'C', 'S'], True, [[6, 5], [5, 1]], False, False, False, False, 5),  # straight in my hand with '1' or '14'
        ([13, 13, 12, 7, 6, 6], ['S', 'C', 'S', 'C', 'C', 'D'], True, [[7, 6], [6, 2], [2, 1]], True, True, False, False, 6.5),  # from bot; I have nut straight with flush redraw
    ])
    def test_is_straight_completed_on_turn(self, num_list, suit_list, did_straight_complete_on_turn1, two_card_combi_completing_straight_on_turn1,
                                           is_flush_draw_on_turn, is_flush_draw_in_my_hand_turn, is_did_board_paired, did_flush_complete, my_hand_rating):

        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'S']])
        amhot.num_list = num_list
        amhot.suit_list = suit_list
        amhot.did_board_pair_on_turn1 = is_did_board_paired
        amhot.did_straight_complete_on_turn1 = did_straight_complete_on_turn1
        amhot.two_card_combi_completing_straight_on_turn1 = two_card_combi_completing_straight_on_turn1
        amhot.is_flush_draw_on_turn1 = is_flush_draw_on_turn
        amhot.is_flush_draw_on_turn2 = is_flush_draw_on_turn
        amhot.is_flush_draw_in_my_hand_turn1 = is_flush_draw_in_my_hand_turn
        amhot.is_flush_draw_in_my_hand_turn2 = is_flush_draw_in_my_hand_turn
        amhot.did_flush_completed_on_turn1 = did_flush_complete
        amhot.is_straight_completed_on_turn()
        assert amhot.hand_ratings_turn1.get('made_straight') == my_hand_rating
        assert 1 not in amhot.num_list

    @pytest.mark.parametrize('num_list,turn1,turn2,did_board_pair_on_turn,expected', [
        ([14, 13, 12, 12, 8, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']], False, (True, True)),  # I have top two pair
        ([14, 13, 12, 12, 7, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']], False, (False, False)),  # I have two pair but not top two
        ([13, 13, 12, 12, 7, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']], False, (False, False)),  # I have no pair
        ([14, 13, 12, 12, 8, 6], [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [6, 'H']], True, (False, False)),  # I have top two pair but board paired
    ])
    def test_top_two_pair(self, num_list, turn1, turn2, did_board_pair_on_turn, expected):

        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
        amhot.num_list = num_list
        amhot.did_board_pair_on_turn1 = did_board_pair_on_turn
        amhot.did_board_pair_on_turn2 = did_board_pair_on_turn
        actual = amhot.top_two_pair()
        assert actual == expected

    @pytest.mark.parametrize('is_top_set_in_my_hand_turn,is_any_set_in_my_hand_turn,did_straight_complete_on_turn,did_flush_completed_on_turn,'
                             'did_board_pair_on_turn,my_hand_rating_set_with_nothing_completed,my_hand_rating_set_with_something_completed', [
        (True, True, False, False, False, 6.75, 0),  # top set no flush or straight completed and board is not paired
        (False, True, False, False, False, 6, 0),  # mid set
        (False, True, False, False, False, 6, 0),  # bottom set
        (True, True, True, False, False, 0, 5),  # top set with straight completed
        (True, True, False, False, True, 0, 0),  # top set nothing completed, but board paired
    ])
    def test_set_on_turn(self, is_top_set_in_my_hand_turn,is_any_set_in_my_hand_turn,did_straight_complete_on_turn,
                         did_flush_completed_on_turn,did_board_pair_on_turn,my_hand_rating_set_with_nothing_completed,
                         my_hand_rating_set_with_something_completed):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [5, 'C']], [[14, 'S'], [8, 'S'], [6, 'C'], [5, 'H']])
        amhot.num_list = num_list
        amhot.suit_list = suit_list
        amhot.did_board_pair_on_turn1 = did_board_pair_on_turn
        amhot.did_straight_complete_on_turn1 = did_straight_complete_on_turn
        amhot.did_flush_completed_on_turn1 = did_flush_completed_on_turn
        amhot.is_top_set_in_my_hand_turn1 = is_top_set_in_my_hand_turn
        amhot.is_top_set_in_my_hand_turn2 = is_top_set_in_my_hand_turn
        amhot.is_any_set_in_my_hand_turn1 = is_any_set_in_my_hand_turn
        amhot.is_any_set_in_my_hand_turn2 = is_any_set_in_my_hand_turn
        amhot.set_on_turn()
        assert amhot.hand_ratings_turn1.get('set_with_nothing_completed') == my_hand_rating_set_with_nothing_completed
        assert amhot.hand_ratings_turn1.get('set_with_something_completed') == my_hand_rating_set_with_something_completed

    @pytest.mark.parametrize('num_list,suit_list,did_board_pair_turn,flush_completed_turn,expected_res', [
        ([14, 13, 12, 12, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], False, False, ('nut', 'nut')),  # nut flush draw
        ([13, 12, 11, 12, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], False, False, ('some', 'some')),  # some flush draw
        ([13, 12, 11, 12, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], True, False, (None, None)),  # some flush draw but board paired
        ([13, 12, 11, 12, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], False, True, (None, None)),  # some flush draw but flush completed
    ])
    def test_is_flush_draw_on_turn(self, num_list, suit_list,
                                        did_board_pair_turn, flush_completed_turn, expected_res):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C']])
        amhot.num_list = num_list
        amhot.suit_list = suit_list
        amhot.did_board_pair_on_turn1 = did_board_pair_turn
        amhot.did_board_pair_on_turn2 = did_board_pair_turn
        amhot.did_flush_completed_on_turn1 = flush_completed_turn
        amhot.did_flush_completed_on_turn2 = flush_completed_turn
        actual_res = amhot.is_flush_draw_on_turn()
        assert actual_res == expected_res

    @pytest.mark.parametrize('num_list,suit_list,turns,is_wrap_draw_on_turn,board_paired_turn,flush_completed_turn,straight_completed_turn,list_of_wrap_combi_turn,expected_res', [
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], ([[14, 'S'], [13, 'C'], [8, 'C'], [2, 'S']], [[14, 'S'], [13, 'C'], [8, 'C'], [2, 'S']]), True, False, False, False, [[11, 10, 9]], ('nut', 'nut')),  # nut wrap draw
        ([13, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], ([[14, 'S'], [13, 'C'], [8, 'C'], [7, 'S']], [[14, 'S'], [13, 'C'], [7, 'C'], [6, 'S']]), True, False, False, False, [[11, 10, 9], [10, 9, 8], [9, 8, 5], [8, 5, 4], [5, 4, 3]], ('some', 'some')),  # some wrap
        ([13, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], ([[14, 'S'], [13, 'C'], [8, 'C'], [7, 'S']], [[14, 'S'], [13, 'C'], [7, 'C'], [6, 'S']]), True, True, False, False, [[11, 10, 9], [10, 9, 8], [9, 8, 5], [8, 5, 4], [5, 4, 3]], (None, None)),  # some wrap but board pair
        ([13, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], ([[14, 'S'], [13, 'C'], [8, 'C'], [7, 'S']], [[14, 'S'], [13, 'C'], [7, 'C'], [6, 'S']]), True, False, True, False, [[11, 10, 9], [10, 9, 8], [9, 8, 5], [8, 5, 4], [5, 4, 3]], (None, None)),  # some wrap but flush complete
        ([13, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], ([[14, 'S'], [13, 'C'], [8, 'C'], [7, 'S']], [[14, 'S'], [13, 'C'], [7, 'C'], [6, 'S']]), True, False, False, True, [[11, 10, 9], [10, 9, 8], [9, 8, 5], [8, 5, 4], [5, 4, 3]], (None, None)),  # some wrap but straight complete
    ])
    def test_is_wrap_draw_on_turn(self, num_list, suit_list,
                                        turns, is_wrap_draw_on_turn, board_paired_turn, flush_completed_turn, straight_completed_turn, list_of_wrap_combi_turn, expected_res):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, turns[0], turns[1])
        amhot.num_list = num_list
        amhot.suit_list = suit_list
        amhot.is_wrap_draw_on_turn1 = is_wrap_draw_on_turn
        amhot.is_wrap_draw_on_turn2 = is_wrap_draw_on_turn
        amhot.did_flush_completed_on_turn1 = flush_completed_turn
        amhot.did_flush_completed_on_turn2 = flush_completed_turn
        amhot.did_straight_complete_on_turn1 = straight_completed_turn
        amhot.did_straight_complete_on_turn2 = straight_completed_turn
        amhot.list_of_all_three_card_wrap_combi_turn1 = list_of_wrap_combi_turn
        amhot.list_of_all_three_card_wrap_combi_turn2 = list_of_wrap_combi_turn
        amhot.did_board_pair_on_turn1 = board_paired_turn
        amhot.did_board_pair_on_turn2 = board_paired_turn
        actual_res = amhot.is_wrap_draw_on_turn()
        assert actual_res == expected_res

    @pytest.mark.parametrize('is_wrap_draw_on_turn_res,is_flush_draw_on_turn_res,is_top_set_in_my_hand_turn,is_any_set_in_my_hand_turn,did_board_pair_on_turn,hand_rating', [
        (['nut', 'nut'], ['nut', 'nut'], False, False, False, 6.5),  # nut wrap nut flush
        (['some', 'some'], ['some', 'some'], False, False, False, 5),  # some wrap some flush
        ([None, None], ['nut', 'nut'], True, True, False, 6.5),  # top set nut flush
        ([None, None], ['some', 'some'], True, True, False, 6.5),  # top set some flush
        ([None, None], ['some', 'some'], False, True, False, 5),  # some set some flush
        (['nut', 'nut'], ['nut', 'nut'], False, True, False, 6.5),  # nut wrap nut flush some set
        ([None, None], ['some', 'some'], False, True, False, 5),  # some set some flush
    ])
    def test_combo_draw(self, is_wrap_draw_on_turn_res, is_flush_draw_on_turn_res, did_board_pair_on_turn, is_top_set_in_my_hand_turn, is_any_set_in_my_hand_turn, hand_rating):
        with mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_wrap_draw_on_turn', return_value=is_wrap_draw_on_turn_res):
            with mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_flush_draw_on_turn', return_value=is_flush_draw_on_turn_res):
                amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C']])
                amhot.did_board_pair_on_turn1 = did_board_pair_on_turn
                amhot.did_board_pair_on_turn2 = did_board_pair_on_turn
                amhot.is_top_set_in_my_hand_turn1 = is_top_set_in_my_hand_turn
                amhot.is_any_set_in_my_hand_turn1 = is_any_set_in_my_hand_turn
                amhot.combo_draw()
                assert amhot.hand_ratings_turn1.get('combo_draw') == hand_rating

    @pytest.mark.parametrize('num_list,suit_list,two_card_straight_flush_on_turn_combis,expected_res', [
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'S', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]], 7),  # I have straight flush
        ([11, 10, 10, 9, 8, 5], ['C', 'C', 'C', 'C', 'S', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]], 7),  # I have straight flush
        ([11, 10, 10, 9, 8, 6], ['C', 'S', 'S', 'C', 'C', 'S'], [[[10, 'S'], [8, 'S']], [[8, 'S'], [5, 'S']]], 0),  # I DO NOT have straight flush
    ])
    def test_is_straight_flush_on_turn(self, num_list, suit_list, two_card_straight_flush_on_turn_combis, expected_res):
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C']])
        amhot.num_list = num_list
        amhot.suit_list = suit_list
        amhot.two_card_straight_flush_on_turn_combis = two_card_straight_flush_on_turn_combis
        amhot.is_straight_flush_on_turn()
        assert amhot.hand_ratings_turn1.get('straight_flush') == expected_res

    @pytest.mark.parametrize('hand_rating_for_one,hand_rating_for_rest,expected', [
        (7, 5, 7),
        (5, 5, 5),
        (5, None, 5),
        (None, None, 0),
    ])
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_board_paired_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.top_two_pair')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_flush_completed_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.is_straight_completed_on_turn')
    @mock.patch('analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn.AnalyseMyHandOnTurn.combo_draw')
    def test_my_hand_ratings_on_both_turns(self, mock_is_board_paired_on_turn, mock_top_two_pair, mock_is_flush_completed_on_turn,
                                           mock_is_straight_completed_on_turn, mock_combo_draw, hand_rating_for_one, hand_rating_for_rest, expected):
        """This test is just to test that the function returns the max value of a hand rating from the hand rating dictionary."""
        amhot = AnalyseMyHandOnTurn(num_list, suit_list, [[14, 'S'], [8, 'C'], [6, 'S'], [6, 'C']], [[14, 'S'], [6, 'S'], [6, 'C'], [2, 'C']])
        amhot.hand_ratings_turn1 = {'made_flush': hand_rating_for_one, 'made_straight': hand_rating_for_rest, 'combo_draw': hand_rating_for_rest}
        amhot.hand_ratings_turn2 = {'made_flush': hand_rating_for_one, 'made_straight': hand_rating_for_rest, 'combo_draw': hand_rating_for_rest}
        actual = amhot.my_hand_ratings_on_both_turns()[0]
        assert actual == expected
